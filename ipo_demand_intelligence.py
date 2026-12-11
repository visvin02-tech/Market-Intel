"""IPO demand, business-pull and institutional-conviction assessment.

Scores are analyst inputs supported by cited evidence; this module never fabricates
consumer demand, QIB intent, subscription or valuation data.
"""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Literal
from urllib.parse import urlparse
from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator

router = APIRouter(prefix="/api/ipo", tags=["IPO Demand & QIB Intelligence"])

# Business pull is deliberately the largest component. Institutional signals
# confirm or challenge the thesis; they do not replace customer economics.
WEIGHTS = {
    "end_customer_demand": 10,
    "category_growth": 6,
    "penetration_headroom": 5,
    "repeat_retention": 4,
    "pricing_power": 4,
    "distribution_advantage": 7,
    "competitive_defensibility": 4,
    "ecosystem_comparative_strength": 5,
    "customer_experience_and_trust": 6,
    "unit_economics": 7,
    "cash_conversion": 5,
    "profitability_quality": 5,
    "valuation_vs_peers": 7,
    "anchor_quality": 4,
    "qib_demand_quality": 6,
    "institutional_diversity": 2,
    "fresh_issue_usefulness": 3,
    "ofs_pressure": 2,
    "governance_and_promoter_alignment": 6,
    "market_liquidity": 2,
}
TOTAL_WEIGHT = sum(WEIGHTS.values())

class Evidence(BaseModel):
    claim: str = Field(min_length=5, max_length=500)
    source_url: str = Field(min_length=12, max_length=2048)
    source_class: Literal["ISSUER_RHP", "EXCHANGE", "REGULATOR", "AUDITED_FINANCIALS", "INDEPENDENT_RESEARCH", "CREDIT_RATING", "MEDIA", "OTHER"]
    published_at: str = Field(min_length=10, max_length=64)
    observed_at: str = Field(min_length=10, max_length=64)
    primary_source: bool = False
    supports: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_source(self):
        u = urlparse(self.source_url)
        if u.scheme != "https" or not u.netloc:
            raise ValueError("Evidence URLs must be HTTPS and include a host.")
        p = datetime.fromisoformat(self.published_at.replace("Z", "+00:00"))
        o = datetime.fromisoformat(self.observed_at.replace("Z", "+00:00"))
        if p.tzinfo is None or o.tzinfo is None:
            raise ValueError("Evidence timestamps must include a timezone.")
        if p > o or o > datetime.now(timezone.utc):
            raise ValueError("Evidence timestamps are future-dated or observed before publication.")
        unknown = set(self.supports) - set(WEIGHTS)
        if unknown:
            raise ValueError("Evidence supports unknown factors: " + ", ".join(sorted(unknown)))
        return self

class QibSignals(BaseModel):
    stage: Literal["PRE_OPEN_ANCHOR", "DAY1", "DAY2", "DAY3", "POST_CLOSE", "NOT_AVAILABLE"] = "NOT_AVAILABLE"
    qib_subscription_x: float | None = Field(default=None, ge=0)
    qib_bid_value_inr: float | None = Field(default=None, ge=0)
    qib_allocation_value_inr: float | None = Field(default=None, gt=0)
    anchor_allocation_inr: float | None = Field(default=None, ge=0)
    anchor_investor_count: int | None = Field(default=None, ge=0)
    anchor_top5_allocation_pct: float | None = Field(default=None, ge=0, le=100)
    anchor_price_at_upper_band: bool | None = None
    anchor_lock_in_days: list[int] = Field(default_factory=list)
    non_anchor_qib_demand_verified: bool = False
    source_as_of: str = ""
    source_url: str = ""

    @model_validator(mode="after")
    def validate_qib_timestamp(self):
        if self.source_as_of:
            stamp = datetime.fromisoformat(self.source_as_of.replace("Z", "+00:00"))
            if stamp.tzinfo is None or stamp > datetime.now(timezone.utc):
                raise ValueError("QIB source_as_of must be a timezone-aware, non-future timestamp.")
        if self.source_url:
            u = urlparse(self.source_url)
            if u.scheme != "https" or (u.hostname or "").lower() not in {"nseindia.com", "www.nseindia.com", "bseindia.com", "www.bseindia.com"}:
                raise ValueError("Live QIB source must be an official NSE or BSE HTTPS URL.")
        return self

class CompetitorBenchmark(BaseModel):
    competitor: str = Field(min_length=2, max_length=180)
    competitor_type: Literal["PARTNER_NETWORK", "OTA_MARKETPLACE", "OWNED_OR_MANAGED_CHAIN", "HOME_SHARING", "B2B_TRAVEL_PLATFORM", "OTHER"]
    metric: Literal["HOTEL_STOREFRONTS", "HOME_STOREFRONTS", "TOTAL_STOREFRONTS", "OWNED_OR_MANAGED_HOTELS", "ROOM_KEYS", "OTA_LISTINGS", "LOYALTY_MEMBERS", "APP_DOWNLOADS", "COUNTRIES", "OTHER"]
    value: float = Field(ge=0)
    as_of: str = Field(min_length=10, max_length=64)
    source_url: str = Field(min_length=12, max_length=2048)
    source_class: Literal["ISSUER_RHP", "EXCHANGE", "REGULATOR", "AUDITED_FINANCIALS", "INDEPENDENT_RESEARCH", "CREDIT_RATING", "MEDIA", "OTHER"]
    metric_definition: str = Field(min_length=5, max_length=500)
    ownership_or_control: Literal["OWNED", "LEASED", "MANAGED", "FRANCHISED", "PARTNER_LISTING", "MARKETPLACE_LISTING", "MIXED", "NOT_DISCLOSED"]
    country_or_region: str = ""
    loyalty_program: str = ""
    loyalty_members: float | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def validate_benchmark(self):
        u = urlparse(self.source_url)
        if u.scheme != "https" or not u.netloc:
            raise ValueError("Competitor benchmark source must be HTTPS.")
        stamp = datetime.fromisoformat(self.as_of.replace("Z", "+00:00"))
        if stamp.tzinfo is None or stamp > datetime.now(timezone.utc):
            raise ValueError("Competitor benchmark as_of must be timezone-aware and not future-dated.")
        return self

class ConsumerTestimony(BaseModel):
    platform: Literal["CONSUMER_COMMISSION", "TRUSTPILOT", "APP_STORE", "GOOGLE_PLAY", "REDDIT", "SOCIAL_MEDIA", "NEWS_INTERVIEW", "OTHER"]
    source_url: str = Field(min_length=12, max_length=2048)
    published_at: str = Field(min_length=10, max_length=64)
    country_or_region: str = ""
    issue_tags: list[Literal["DENIED_CHECKIN", "ROOM_NOT_AS_DESCRIBED", "CLEANLINESS", "SAFETY", "EXTRA_CHARGES", "CANCELLATION", "REFUND_DELAY", "CUSTOMER_SUPPORT", "MAINTENANCE", "OVERBOOKING", "PARTNER_DISPUTE", "OTHER"]] = Field(default_factory=list)
    sentiment: Literal["POSITIVE", "MIXED", "NEGATIVE"]
    verification: Literal["CONSUMER_COMMISSION_FINDING", "VERIFIED_REVIEW", "PLATFORM_REVIEW", "UNVERIFIED_PUBLIC_POST", "JOURNALISTIC_INTERVIEW"]
    excerpt: str = Field(default="", max_length=400)

    @model_validator(mode="after")
    def validate_testimony(self):
        u = urlparse(self.source_url)
        if u.scheme != "https" or not u.netloc:
            raise ValueError("Consumer testimony source must be HTTPS.")
        stamp = datetime.fromisoformat(self.published_at.replace("Z", "+00:00"))
        if stamp.tzinfo is None or stamp > datetime.now(timezone.utc):
            raise ValueError("Consumer testimony date must be timezone-aware and not future-dated.")
        return self

class HotelPartnerTestimony(BaseModel):
    source_url: str = Field(min_length=12, max_length=2048)
    published_at: str = Field(min_length=10, max_length=64)
    source_type: Literal["HOTEL_ASSOCIATION", "COURT_OR_REGULATOR", "NEWS_INTERVIEW", "UNVERIFIED_PUBLIC_POST", "OTHER"]
    issue_tags: list[Literal["UNSETTLED_DUES", "COMMISSION_DISPUTE", "BOOKING_ACCOUNTING_DISPUTE", "WALLET_OR_DEPOSIT_DISPUTE", "CONTRACT_DISPUTE", "PLATFORM_ACCESS_DISPUTE", "PARTNER_EXIT", "OTHER"]] = Field(default_factory=list)
    status: Literal["ALLEGATION", "ADJUDICATED_FINDING", "SETTLED", "UNVERIFIED"]
    excerpt: str = Field(default="", max_length=400)

    @model_validator(mode="after")
    def validate_partner_source(self):
        u = urlparse(self.source_url)
        if u.scheme != "https" or not u.netloc:
            raise ValueError("Hotel-partner testimony source must be HTTPS.")
        stamp = datetime.fromisoformat(self.published_at.replace("Z", "+00:00"))
        if stamp.tzinfo is None or stamp > datetime.now(timezone.utc):
            raise ValueError("Hotel-partner testimony date must be timezone-aware and not future-dated.")
        return self

class CustomerExperience(BaseModel):
    complaint_counts: dict[str, int] = Field(default_factory=dict)
    complaint_denominators: dict[str, float] = Field(default_factory=dict, description="Bookings or occupied room nights for matching complaint periods.")
    complaints_per_1000_bookings: float | None = Field(default=None, ge=0)
    bookings_or_room_nights_denominator: float | None = Field(default=None, ge=0)
    resolution_rate_pct: float | None = Field(default=None, ge=0, le=100)
    average_complaint_resolution_hours: float | None = Field(default=None, ge=0)
    average_refund_turnaround_hours: float | None = Field(default=None, ge=0)
    refunds_as_pct_revenue: float | None = Field(default=None, ge=0, le=100)
    consumer_testimonies: list[ConsumerTestimony] = Field(default_factory=list, max_length=100)
    hotel_partner_testimonies: list[HotelPartnerTestimony] = Field(default_factory=list, max_length=100)
    limitations: list[str] = Field(default_factory=list)

    @model_validator(mode="after")
    def validate_complaints(self):
        if any(v < 0 for v in self.complaint_counts.values()):
            raise ValueError("Complaint counts cannot be negative.")
        return self

class IpoDemandRequest(BaseModel):
    company: str = Field(min_length=2, max_length=180)
    ipo_stage: Literal["UPCOMING", "OPEN", "CLOSED", "LISTED"]
    price_band_low: float | None = Field(default=None, ge=0)
    price_band_high: float | None = Field(default=None, ge=0)
    post_issue_market_cap_inr: float | None = Field(default=None, ge=0)
    scores: dict[str, float] = Field(default_factory=dict, description="Analyst-supported 0-5 scores for all weighted factors.")
    qib: QibSignals = Field(default_factory=QibSignals)
    evidence: list[Evidence] = Field(default_factory=list, min_length=1, max_length=100)
    competitor_benchmarks: list[CompetitorBenchmark] = Field(default_factory=list, max_length=100)
    customer_experience: CustomerExperience = Field(default_factory=CustomerExperience)
    critical_gaps: list[str] = Field(default_factory=list)
    contrary_evidence: list[str] = Field(default_factory=list)
    business_thesis: str = ""
    valuation_basis: str = ""
    as_of: str = ""

    @model_validator(mode="after")
    def validate_scores(self):
        unknown = set(self.scores) - set(WEIGHTS)
        if unknown:
            raise ValueError("Unknown score dimensions: " + ", ".join(sorted(unknown)))
        for key, value in self.scores.items():
            if not 0 <= value <= 5:
                raise ValueError(f"{key} must be scored from 0 to 5.")
        return self

def assess(req: IpoDemandRequest) -> dict:
    present = {k: v for k, v in req.scores.items() if k in WEIGHTS}
    covered_weight = sum(WEIGHTS[k] for k in present)
    score = (sum((v / 5) * WEIGHTS[k] for k, v in present.items()) / (covered_weight or 1)) * 100
    coverage = round(covered_weight / TOTAL_WEIGHT * 100, 1)
    primary = sum(1 for e in req.evidence if e.primary_source)
    independent = sum(1 for e in req.evidence if e.source_class in {"INDEPENDENT_RESEARCH", "CREDIT_RATING", "REGULATOR"})
    all_factors = covered_weight == TOTAL_WEIGHT
    evidence_supported_factors = {factor for item in req.evidence for factor in item.supports}
    linkage_weight = sum(WEIGHTS[k] for k in present if k in evidence_supported_factors)
    linkage_pct = round(linkage_weight / TOTAL_WEIGHT * 100, 1)
    ecosystem_evidence_complete = len(req.competitor_benchmarks) >= 2
    customer_evidence_complete = bool(
        req.customer_experience.complaint_counts
        or req.customer_experience.consumer_testimonies
        or req.customer_experience.resolution_rate_pct is not None
        or req.customer_experience.average_refund_turnaround_hours is not None
    )
    assessment_gaps = list(req.critical_gaps)
    if "ecosystem_comparative_strength" in present and not ecosystem_evidence_complete:
        assessment_gaps.append("At least two dated competitor ecosystem benchmarks are required.")
    if "customer_experience_and_trust" in present and not customer_evidence_complete:
        assessment_gaps.append("Issuer customer-experience metrics or dated consumer testimonies are required.")
    complete = bool(all_factors and linkage_weight == TOTAL_WEIGHT and primary >= 1 and independent >= 1 and ecosystem_evidence_complete and customer_evidence_complete and not assessment_gaps)
    benchmark_groups: dict[str, list[dict]] = {}
    for b in req.competitor_benchmarks:
        benchmark_groups.setdefault(b.metric, []).append(b.model_dump())
    comparability = {}
    for metric, rows in benchmark_groups.items():
        control_models = sorted({row["ownership_or_control"] for row in rows})
        definitions = sorted({row["metric_definition"] for row in rows})
        regions = sorted({row["country_or_region"] for row in rows})
        periods = sorted({row["as_of"] for row in rows})
        comparable = len(control_models) == 1 and len(definitions) == 1 and len(regions) == 1 and len(periods) == 1
        comparability[metric] = {
            "rows": rows,
            "control_models": control_models,
            "metric_definitions": definitions,
            "regions": regions,
            "as_of_dates": periods,
            "strictly_comparable": comparable,
            "warning": None if comparable else "Different ownership/control, metric definition, geography or reporting date: normalise before ranking."
        }
    cx = req.customer_experience.model_dump()
    complaint_trend = {}
    complaint_rates = {}
    for period, count in cx["complaint_counts"].items():
        denominator = cx["complaint_denominators"].get(period)
        complaint_rates[period] = round(count / denominator * 1000, 4) if denominator and denominator > 0 else None
    ordered_periods = list(cx["complaint_counts"].items())
    for i in range(1, len(ordered_periods)):
        prev_label, prev_count = ordered_periods[i-1]
        label, count = ordered_periods[i]
        complaint_trend[f"{prev_label}_to_{label}_pct"] = round((count / prev_count - 1) * 100, 2) if prev_count else None
    testimony_tags: dict[str, int] = {}
    for testimony in req.customer_experience.consumer_testimonies:
        for tag in testimony.issue_tags:
            testimony_tags[tag] = testimony_tags.get(tag, 0) + 1
    partner_tags: dict[str, int] = {}
    for testimony in req.customer_experience.hotel_partner_testimonies:
        for tag in testimony.issue_tags:
            partner_tags[tag] = partner_tags.get(tag, 0) + 1
    testimony_counts = {
        "total": len(req.customer_experience.consumer_testimonies),
        "negative": sum(1 for t in req.customer_experience.consumer_testimonies if t.sentiment == "NEGATIVE"),
        "mixed": sum(1 for t in req.customer_experience.consumer_testimonies if t.sentiment == "MIXED"),
        "positive": sum(1 for t in req.customer_experience.consumer_testimonies if t.sentiment == "POSITIVE"),
        "issue_tag_counts": testimony_tags,
        "representative_sample_warning": "Public reviews and individual cases are self-selected, not statistically representative; use them to identify failure modes, not population incidence.",
        "hotel_partner_testimony_count": len(req.customer_experience.hotel_partner_testimonies),
        "hotel_partner_issue_tag_counts": partner_tags,
        "partner_allegation_warning": "Association complaints and partner allegations must be distinguished from independently adjudicated findings."
    }
    q = req.qib.model_dump()
    qib_age_hours = None
    if q["source_as_of"]:
        qib_stamp = datetime.fromisoformat(q["source_as_of"].replace("Z", "+00:00"))
        qib_age_hours = max(0.0, (datetime.now(timezone.utc) - qib_stamp).total_seconds() / 3600)
    qib_ratio_calculated = None
    if q["qib_bid_value_inr"] is not None and q["qib_allocation_value_inr"]:
        qib_ratio_calculated = q["qib_bid_value_inr"] / q["qib_allocation_value_inr"]
    qib_ratio_consistent = bool(
        qib_ratio_calculated is not None and q["qib_subscription_x"] is not None
        and abs(qib_ratio_calculated - q["qib_subscription_x"]) <= max(0.15, 0.10 * qib_ratio_calculated)
    )
    qib_data_verified = bool(
        q["stage"] in {"DAY1", "DAY2", "DAY3", "POST_CLOSE"}
        and qib_age_hours is not None and qib_age_hours <= 6
        and q["qib_subscription_x"] is not None
        and q["qib_bid_value_inr"] is not None and q["qib_allocation_value_inr"] is not None
        and q["source_url"] and qib_ratio_consistent and q["non_anchor_qib_demand_verified"]
    )
    qib_positive = bool(qib_data_verified and q["qib_subscription_x"] >= 1.0)
    if q["stage"] == "PRE_OPEN_ANCHOR":
        qib_interpretation = "ANCHOR SIGNAL ONLY — pre-open allocation is not the same as live QIB subscription or aftermarket demand."
    elif qib_data_verified and not qib_positive:
        qib_interpretation = "LIVE QIB DATA VERIFIED BUT BELOW 1.0x — institutional demand has not yet covered its reserved allocation."
    elif qib_positive:
        qib_interpretation = "LIVE QIB DEMAND HAS COVERED ITS ALLOCATION — still test absolute bid value, trajectory, concentration and price sensitivity."
    else:
        qib_interpretation = "QIB CONVICTION NOT VERIFIED — require a fresh timestamp (within six hours), non-anchor bid value, QIB allocation value, matching subscription multiple and an authorized source."
    demand = {k: round(v, 2) for k, v in present.items()}
    decision = "PROVISIONAL — INCOMPLETE EVIDENCE"
    if complete:
        if score >= 75 and qib_positive and not req.contrary_evidence:
            decision = "STRONG BUSINESS CASE + INSTITUTIONAL CONFIRMATION — valuation and risk gates still apply"
        elif score >= 75:
            decision = "STRONG BUSINESS PULL — WAIT FOR INSTITUTIONAL / PRICE-DISCOVERY CONFIRMATION"
        elif score >= 60:
            decision = "SELECTIVE / WAIT — demand or economics need stronger confirmation"
        else:
            decision = "AVOID / NO APPLY — insufficient business-demand quality on supplied evidence"
    return {
        "engine": "MarketIntel IPO Business-Pull, Ecosystem & Customer Trust Intelligence V2",
        "company": req.company,
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "as_of": req.as_of or None,
        "business_pull_score": round(score, 1),
        "score_coverage_pct": coverage,
        "evidence_linkage_pct": linkage_pct,
        "evidence_complete": complete,
        "decision": decision,
        "factor_scores": demand,
        "factor_weights": WEIGHTS,
        "evidence_audit": {
            "evidence_count": len(req.evidence),
            "primary_source_count": primary,
            "independent_or_regulatory_source_count": independent,
            "factor_evidence_linkage_pct": linkage_pct,
            "ecosystem_evidence_complete": ecosystem_evidence_complete,
            "customer_evidence_complete": customer_evidence_complete,
            "limitations": ["HTTPS URL and timestamps are structurally validated; source truth and document contents require independent verification."]
        },
        "competitive_ecosystem": {
            "benchmarks_by_metric": comparability,
            "policy": "Compare partner storefronts with partner storefronts, owned/managed hotels with owned/managed hotels, and OTA listings with OTA listings. Do not equate marketplace inventory with owned assets. Compare active loyalty members and repeat-booking rates, not registrations alone."
        },
        "customer_experience": {
            **cx,
            "complaint_trends_pct": complaint_trend,
            "complaints_per_1000_bookings_or_room_nights": complaint_rates,
            "testimony_summary": testimony_counts,
            "policy": "Normalise complaints by bookings or occupied room nights for each matching period. Complaint closure is not customer satisfaction; check refund speed, chargebacks, repeat complaints and independent consumer cases. Separate hotel-partner allegations from adjudicated findings."
        },
        "qib_analysis": {
            **q,
            "verified_live_qib_data": qib_data_verified,
            "source_age_hours": round(qib_age_hours, 2) if qib_age_hours is not None else None,
            "calculated_subscription_x": round(qib_ratio_calculated, 3) if qib_ratio_calculated is not None else None,
            "subscription_multiple_consistent": qib_ratio_consistent,
            "positive_qib_confirmation": qib_positive,
            "interpretation": qib_interpretation,
            "policy": "Never substitute anchor allocation or GMP for live QIB bids. Require source freshness <=6 hours, compare bid value divided by net QIB allocation with the published subscription multiple, and check investor concentration, price band and non-anchor demand."
        },
        "business_thesis": req.business_thesis,
        "valuation_basis": req.valuation_basis,
        "contrary_evidence": req.contrary_evidence,
        "critical_gaps": assessment_gaps,
        "next_checks": [
            "Validate customer demand using category volumes, penetration, replacement/booking frequency and customer retention.",
            "Benchmark distribution using the same unit, period, geography and ownership/control model; distinguish partner storefronts, owned/managed hotels, OTA listings, rooms/keys and homes.",
            "Compare ecosystem depth: active loyalty members, repeat bookings, direct-channel mix, app engagement, partner churn, property-level economics, PMS/CRM integration and service-control rights.",
            "Track complaints per 1,000 bookings/room nights, resolution rate, refund initiation time, refunds as a share of revenue, chargebacks and repeat complaints.",
            "Code dated consumer and hotel-partner testimonies by recurring failure mode; weight consumer-commission findings and verified reviews above anonymous social posts, and never treat anecdotes as population incidence.",
            "Test pricing power, customer acquisition cost, gross contribution, service/return rates and channel economics.",
            "Reconcile audited profit with operating cash flow, working capital, debt, leases and exceptional/tax items.",
            "Benchmark issue valuation against listed peers using growth-adjusted sales, EBITDA, earnings and cash-flow multiples.",
            "Separate anchor allocations from post-open non-anchor QIB bids; track QIB subscription trajectory and absolute bid value.",
            "Review fresh issue versus OFS, use of proceeds, promoter sell-down, lock-ins, dilution and post-listing supply."
        ],
        "policy": {
            "gmp": "Unofficial sentiment only; excluded from business-pull score and never treated as expected listing return.",
            "qib": "QIB demand is a confirmation variable, not a substitute for independent business underwriting.",
            "missing": "Fail closed. Missing demand, financial, valuation or QIB evidence cannot be silently scored as neutral.",
            "action": "This endpoint is analytical only; no application or broker order is submitted."
        }
    }

@router.get("/demand-health")
def demand_health():
    return {"status": "ready", "engine": "IPO Business-Pull, Ecosystem & Customer Trust Intelligence V2", "dimensions": list(WEIGHTS), "total_weight": TOTAL_WEIGHT, "live_data": "not implied; assessment requires dated evidence and analyst-supported inputs"}

@router.post("/demand-assessment")
def demand_assessment(req: IpoDemandRequest):
    return assess(req)
