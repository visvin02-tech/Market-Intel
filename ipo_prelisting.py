"""Pre-listing IPO application decision engine.

This engine evaluates an IPO before listing. It does not require live share-price,
intraday OHLCV, or broker connectivity. It requires dated IPO/issuer evidence and
explicit analyst-supported factor scores. It never submits an application.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Literal
from urllib.parse import urlparse

from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator
from ipo_demand_intelligence import IpoDemandRequest, assess as assess_demand
from ipo_gmp_sentiment import GMPObservation, assess_gmp

router = APIRouter(prefix="/api/ipo", tags=["IPO Pre-Listing Recommendation"])

WEIGHTS = {
    "business_quality": 15,
    "financial_quality": 15,
    "valuation": 20,
    "governance": 15,
    "issue_structure": 10,
    "demand_and_positioning": 10,
    "listing_gain_setup": 15,
}
TOTAL_WEIGHT = sum(WEIGHTS.values())
PRIMARY_CLASSES = {"ISSUER_RHP", "EXCHANGE", "REGULATOR", "AUDITED_FINANCIALS"}
INDEPENDENT_CLASSES = {"INDEPENDENT_RESEARCH", "CREDIT_RATING"}
class PreListingEvidence(BaseModel):
    claim: str = Field(min_length=8, max_length=500)
    source_url: str = Field(min_length=12, max_length=2048)
    source_class: Literal[
        "ISSUER_RHP", "EXCHANGE", "REGULATOR", "AUDITED_FINANCIALS",
        "INDEPENDENT_RESEARCH", "CREDIT_RATING", "OTHER"
    ]
    published_at: str = Field(min_length=10, max_length=64)
    observed_at: str = Field(min_length=10, max_length=64)
    supports: list[str] = Field(min_length=1)

    @model_validator(mode="after")
    def validate_evidence(self):
        parsed = urlparse(self.source_url)
        if parsed.scheme != "https" or not parsed.hostname:
            raise ValueError("Evidence URL must use HTTPS and include a host.")
        published = datetime.fromisoformat(self.published_at.replace("Z", "+00:00"))
        observed = datetime.fromisoformat(self.observed_at.replace("Z", "+00:00"))
        if published.tzinfo is None or observed.tzinfo is None:
            raise ValueError("Evidence timestamps must include a timezone.")
        if published > observed or observed > datetime.now(timezone.utc):
            raise ValueError("Evidence timestamps are future-dated or out of order.")
        unknown = set(self.supports) - set(WEIGHTS)
        if unknown:
            raise ValueError("Unknown evidence factors: " + ", ".join(sorted(unknown)))
        return self

class SubscriptionSnapshot(BaseModel):
    stage: Literal["DAY1", "DAY2", "FINAL"] 
    qib_x: float | None = Field(default=None, ge=0)
    nii_x: float | None = Field(default=None, ge=0)
    retail_x: float | None = Field(default=None, ge=0)
    observed_at: str
    source_url: str

    @model_validator(mode="after")
    def validate_snapshot(self):
        stamp = datetime.fromisoformat(self.observed_at.replace("Z", "+00:00"))
        if stamp.tzinfo is None or stamp > datetime.now(timezone.utc):
            raise ValueError("Subscription timestamp must be timezone-aware and not future-dated.")
        parsed = urlparse(self.source_url)
        if parsed.scheme != "https" or (parsed.hostname or "").lower() not in {"nseindia.com", "www.nseindia.com", "bseindia.com", "www.bseindia.com"}:
            raise ValueError("Subscription source must be an official NSE or BSE HTTPS URL.")
        return self

class PreListingRequest(BaseModel):
    company: str = Field(min_length=2, max_length=180)
    stage: Literal["UPCOMING", "OPEN_PRE_SUBSCRIPTION", "OPEN_DAY1", "OPEN_DAY2", "OPEN_FINAL", "CLOSED_PRELISTING"]
    issue_price_low: float = Field(gt=0)
    issue_price_high: float = Field(gt=0)
    lot_size: int = Field(gt=0)
    capital_inr: float = Field(gt=0)
    scores: dict[str, float]
    evidence: list[PreListingEvidence] = Field(min_length=2, max_length=100)
    subscription: SubscriptionSnapshot | None = None
    gmp_observations: list[GMPObservation] = Field(default_factory=list, max_length=50)
    demand_assessment: IpoDemandRequest | None = None
    critical_gaps: list[str] = Field(default_factory=list)
    contrary_evidence: list[str] = Field(default_factory=list)
    unresolved_contrary_evidence: list[str] = Field(default_factory=list)
    listing_scenarios_pct: dict[str, float] = Field(default_factory=dict)
    as_of: str = ""

    @model_validator(mode="after")
    def validate_request(self):
        if self.issue_price_high < self.issue_price_low:
            raise ValueError("Issue price high must be >= low.")
        unknown = set(self.scores) - set(WEIGHTS)
        if unknown:
            raise ValueError("Unknown score dimensions: " + ", ".join(sorted(unknown)))
        for key, value in self.scores.items():
            if not 0 <= value <= 5:
                raise ValueError(f"{key} must be scored from 0 to 5.")
        if self.listing_scenarios_pct and set(self.listing_scenarios_pct) != {"bear", "base", "bull"}:
            raise ValueError("Listing scenarios must contain bear, base and bull, or be omitted.")
        expected_subscription_stage = {"OPEN_DAY1": "DAY1", "OPEN_DAY2": "DAY2", "OPEN_FINAL": "FINAL"}.get(self.stage)
        if self.subscription and expected_subscription_stage and self.subscription.stage != expected_subscription_stage:
            raise ValueError("Subscription snapshot stage must match the IPO evaluation stage.")
        return self

def assess_prelisting(req: PreListingRequest) -> dict:
    present = {k: v for k, v in req.scores.items() if k in WEIGHTS}
    demand_report = assess_demand(req.demand_assessment) if req.demand_assessment else None
    if demand_report and demand_report["evidence_complete"]:
        present["demand_and_positioning"] = round(demand_report["business_pull_score"] / 20.0, 2)
    covered = sum(WEIGHTS[k] for k in present)
    weighted = sum((v / 5.0) * WEIGHTS[k] for k, v in present.items())
    score = round(weighted / (covered or 1) * 100, 1)
    coverage = round(covered / TOTAL_WEIGHT * 100, 1)

    all_evidence = list(req.evidence) + (list(req.demand_assessment.evidence) if req.demand_assessment else [])
    primary = sum(e.source_class in PRIMARY_CLASSES for e in all_evidence)
    independent = sum(e.source_class in INDEPENDENT_CLASSES for e in all_evidence)
    supported = {factor for e in all_evidence for factor in e.supports}
    linked_weight = sum(WEIGHTS[k] for k in present if k in supported)
    linkage = round(linked_weight / TOTAL_WEIGHT * 100, 1)
    evidence_complete = bool(
        coverage == 100 and linkage == 100 and primary >= 1 and independent >= 1
        and (not demand_report or demand_report["evidence_complete"])
        and not req.critical_gaps
    )

    lot_cost = req.issue_price_high * req.lot_size
    capital_eligible = lot_cost <= req.capital_inr
    hard_weaknesses = [
        factor for factor in ("financial_quality", "valuation", "governance")
        if present.get(factor, 5) < 2.0
    ]
    if present.get("listing_gain_setup", 5) < 2.0:
        hard_weaknesses.append("listing_gain_setup")

    gmp_report = assess_gmp(req.gmp_observations)
    qib = req.subscription.qib_x if req.subscription else None
    qib_fresh = False
    qib_age_hours = None
    if req.subscription:
        stamp = datetime.fromisoformat(req.subscription.observed_at.replace("Z", "+00:00"))
        qib_age_hours = max(0.0, (datetime.now(timezone.utc) - stamp).total_seconds() / 3600)
        qib_fresh = qib_age_hours <= 24

    if not evidence_complete:
        recommendation = "INSUFFICIENT EVIDENCE"
        reason = "Complete all weighted factors, link evidence to every factor, and include primary plus independent sources; resolve critical gaps."
        if demand_report and not demand_report["evidence_complete"]:
            reason += " The linked business-demand assessment is incomplete."
    elif not capital_eligible:
        recommendation = "AVOID — LOT EXCEEDS CAPITAL"
        reason = f"One lot costs ₹{lot_cost:,.0f}, above the declared capital of ₹{req.capital_inr:,.0f}."
    elif hard_weaknesses:
        recommendation = "AVOID"
        reason = "A critical underwriting dimension is materially weak: " + ", ".join(hard_weaknesses) + "."
    elif score >= 78:
        recommendation = "APPLY"
        reason = "Underwriting score, factor coverage, evidence linkage, source diversity and capital checks pass."
    elif score >= 68:
        recommendation = "APPLY SPECULATIVELY"
        reason = "The case clears the speculative threshold but does not meet the stronger APPLY score threshold."
    elif score >= 55:
        recommendation = "WAIT / REASSESS"
        reason = "The risk-adjusted underwriting score is not strong enough for an application recommendation."
    else:
        recommendation = "AVOID"
        reason = "The composite underwriting score is below the minimum acceptable threshold."

    # Subscription is an IPO-application demand signal, not live share-price data.
    # Missing QIB data before subscription begins never blocks a fundamentals-based decision.
    # Apply demand and unresolved-risk overlays to BOTH positive recommendation tiers.
    # A weak QIB snapshot must never leave an already-speculative case unchanged.
    positive_tiers = {"APPLY", "APPLY SPECULATIVELY"}
    if recommendation in positive_tiers and req.stage in {"OPEN_DAY1", "OPEN_DAY2", "OPEN_FINAL"}:
        if not qib_fresh or qib is None:
            if recommendation == "APPLY":
                recommendation = "APPLY SPECULATIVELY"
            reason += " Subscription/QIB snapshot is unavailable or stale; confidence is capped at speculative."
        elif qib < 0.5:
            recommendation = "AVOID"
            reason += " Verified QIB demand is below 0.5x at the supplied stage."
        elif qib < 1.0:
            recommendation = "APPLY SPECULATIVELY"
            reason += " QIB demand is below 1.0x; institutional confirmation is weak."
    elif recommendation in positive_tiers and req.stage in {"UPCOMING", "OPEN_PRE_SUBSCRIPTION", "CLOSED_PRELISTING"}:
        reason += " QIB subscription is not required at this stage; reassess when the official subscription window data becomes available."
    # GMP is deliberately a separate sentiment overlay, not an underwriting score.
    # A positive GMP cannot create an APPLY; negative/conflicting/stale sentiment
    # cannot be presented as reliable listing upside.
    if recommendation in positive_tiers and gmp_report.get("status") == "NEGATIVE_CONSENSUS":
        if recommendation == "APPLY":
            recommendation = "APPLY SPECULATIVELY"
        reason += " Independent fresh GMP observations show a negative median sentiment; speculative cap applied."
    if recommendation == "APPLY" and gmp_report.get("status") == "SOURCE_DISAGREEMENT":
        recommendation = "APPLY SPECULATIVELY"
        reason += " GMP sources materially disagree; listing-sentiment confidence is capped."
    if recommendation in positive_tiers and req.unresolved_contrary_evidence:
        if recommendation == "APPLY":
            recommendation = "APPLY SPECULATIVELY"
        reason += " Unresolved contrary evidence remains; the stronger APPLY verdict is withheld until these points are reconciled."

    scenario_returns = {}
    for label, pct in req.listing_scenarios_pct.items():
        scenario_returns[label] = {
            "return_pct": pct,
            "gross_gain_or_loss_inr": round(lot_cost * pct / 100, 2),
            "note": "User/analyst-supplied scenario, not a forecast or probability."
        }

    return {
        "engine": "MarketIntel IPO Pre-Listing Recommendation V1",
        "company": req.company,
        "stage": req.stage,
        "evaluated_at": datetime.now(timezone.utc).isoformat(),
        "as_of": req.as_of or None,
        "recommendation": recommendation,
        "score": score,
        "score_coverage_pct": coverage,
        "evidence_linkage_pct": linkage,
        "evidence_complete": evidence_complete,
        "primary_source_count": primary,
        "independent_source_count": independent,
        "linked_business_demand_assessment": demand_report,
        "gmp_sentiment": gmp_report,
        "capital": {
            "capital_inr": req.capital_inr,
            "one_lot_cost_inr": round(lot_cost, 2),
            "capital_eligible": capital_eligible
        },
        "subscription": {
            "provided": req.subscription is not None,
            "qib_x": qib,
            "fresh_within_24h": qib_fresh,
            "age_hours": round(qib_age_hours, 2) if qib_age_hours is not None else None,
            "note": "Subscription demand is distinct from live exchange share-price data."
        },
        "listing_scenarios": scenario_returns,
        "reason": reason,
        "critical_gaps": req.critical_gaps,
        "contrary_evidence": req.contrary_evidence,
        "unresolved_contrary_evidence": req.unresolved_contrary_evidence,
        "factor_scores": present,
        "policy": {
            "live_market_price_required": False,
            "intraday_ohlcv_required": False,
            "broker_connection_required": False,
            "ipo_subscription_data": "Optional before subscription opens; used as a confidence/risk modifier once available.",
            "gmp": "Separate unofficial sentiment module; cannot upgrade APPLY, and source disagreement/negative consensus can cap confidence.",
            "probability": "No listing-gain probability is claimed until a calibrated, leakage-free historical IPO outcome dataset is validated.",
            "execution": "Research recommendation only. No IPO application or broker action is submitted."
        }
    }

@router.get("/prelisting-health")
def prelisting_health():
    return {
        "status": "ready",
        "engine": "MarketIntel IPO Pre-Listing Recommendation V1",
        "live_market_price_required": False,
        "subscription_required_before_open": False,
        "recommendations": ["APPLY", "APPLY SPECULATIVELY", "WAIT / REASSESS", "AVOID", "INSUFFICIENT EVIDENCE"]
    }

@router.post("/prelisting-recommendation")
def prelisting_recommendation(req: PreListingRequest):
    return assess_prelisting(req)
