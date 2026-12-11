"""Pre-Inflection Intelligence: evidence-gated growth discovery for MarketIntel.

This module scores supplied, sourced company evidence. It does not scrape or fetch
market/company data. Automated source adapters and historical backtesting are
separate integrations; missing evidence always blocks recommendations.
"""
from datetime import datetime, timezone
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, Field, HttpUrl, model_validator

router = APIRouter(prefix="/api/pre-inflection", tags=["Pre-Inflection Intelligence"])

WEIGHTS = {
    "financial_inflection": 20, "capex_execution": 15,
    "distribution_expansion": 12, "product_pipeline": 12,
    "orders_customer_wins": 12, "management_intent": 8,
    "industry_tailwind": 6, "hiring_execution": 5,
    "governance_quality": 5, "valuation_asymmetry": 5,
}
MATURITY = {
    "rumour": 0.0, "management_comment": 0.35, "announced": 0.45,
    "approved": 0.60, "funded": 0.70, "under_execution": 0.80,
    "commissioned": 0.90, "financially_confirmed": 1.0,
}
RISK_PENALTIES = {
    "promoter_pledge_increase": 15, "auditor_resignation_unexplained": 20,
    "related_party_concern": 15, "regulatory_adverse_action": 15,
    "debt_stress": 12, "working_capital_deterioration": 10,
    "customer_concentration": 6, "commodity_input_risk": 5,
    "dilution_risk": 5, "capex_delay": 8,
}
SEVERE_FLAGS = {
    "promoter_pledge_increase", "auditor_resignation_unexplained",
    "related_party_concern", "regulatory_adverse_action", "debt_stress",
}

def parse_dt(value: str):
    try:
        result = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return result.replace(tzinfo=timezone.utc) if result.tzinfo is None else result.astimezone(timezone.utc)
    except (TypeError, ValueError):
        return None

def freshness(published_at: str, now: datetime) -> float:
    dt = parse_dt(published_at)
    if dt is None:
        return 0.0
    age = max(0, (now - dt).total_seconds() / 86400)
    if age <= 45: return 1.0
    if age <= 90: return 0.85
    if age <= 180: return 0.65
    if age <= 365: return 0.40
    return 0.15

class Evidence(BaseModel):
    category: Literal[
        "financial_inflection", "capex_execution", "distribution_expansion",
        "product_pipeline", "orders_customer_wins", "management_intent",
        "industry_tailwind", "hiring_execution", "governance_quality",
        "valuation_asymmetry"
    ]
    description: str = Field(min_length=10, max_length=1200)
    source_name: str = Field(min_length=2, max_length=160)
    source_url: HttpUrl
    source_group: str = Field(min_length=2, max_length=160)
    published_at: str
    observed_at: str
    status: Literal[
        "rumour", "management_comment", "announced", "approved", "funded",
        "under_execution", "commissioned", "financially_confirmed"
    ]
    primary_source: bool = False
    confidence: float = Field(ge=0, le=1)
    fact_or_inference: Literal["FACT", "INFERENCE", "UNVERIFIED"]
    metric_name: str | None = None
    metric_before: float | None = None
    metric_after: float | None = None
    unit: str | None = None

class MarketContext(BaseModel):
    stock_return_3m_pct: float | None = None
    stock_return_6m_pct: float | None = None
    sector_return_6m_pct: float | None = None
    stock_return_12m_pct: float | None = None
    sector_return_12m_pct: float | None = None
    drawdown_from_52w_high_pct: float | None = None
    pe_ttm: float | None = Field(default=None, gt=0)
    sector_pe: float | None = Field(default=None, gt=0)
    price_data_as_of: str | None = None

class CompanyRequest(BaseModel):
    symbol: str = Field(min_length=1, max_length=32)
    company_name: str = Field(min_length=2, max_length=160)
    exchange: Literal["NSE", "BSE", "BOTH"]
    evidence: list[Evidence] = Field(default_factory=list, max_length=100)
    market: MarketContext = Field(default_factory=MarketContext)
    risk_flags: list[str] = Field(default_factory=list)
    as_of: str | None = None

class BatchRequest(BaseModel):
    companies: list[CompanyRequest] = Field(min_length=1, max_length=100)

def price_penalty(market: MarketContext):
    penalty, notes = 0.0, []
    if market.stock_return_6m_pct is None or market.sector_return_6m_pct is None:
        penalty += 8
        notes.append("six_month_relative_price_history_missing")
    else:
        excess = market.stock_return_6m_pct - market.sector_return_6m_pct
        if excess >= 50:
            penalty += 18; notes.append("six_month_outperformance_extreme")
        elif excess >= 30:
            penalty += 12; notes.append("six_month_outperformance_high")
        elif excess >= 15:
            penalty += 6; notes.append("six_month_outperformance_elevated")
    if market.stock_return_12m_pct is None or market.sector_return_12m_pct is None:
        penalty += 4
        notes.append("twelve_month_relative_price_history_missing")
    else:
        excess12 = market.stock_return_12m_pct - market.sector_return_12m_pct
        if excess12 >= 80:
            penalty += 12; notes.append("twelve_month_outperformance_extreme")
        elif excess12 >= 50:
            penalty += 7; notes.append("twelve_month_outperformance_high")
    if market.drawdown_from_52w_high_pct is not None and market.drawdown_from_52w_high_pct > -5:
        penalty += 5
        notes.append("near_52_week_high_price_discovery_possible")
    if market.pe_ttm is None or market.sector_pe is None:
        notes.append("valuation_comparison_missing")
    elif market.pe_ttm > market.sector_pe * 1.5:
        penalty += 5
        notes.append("premium_to_sector_requires_growth_justification")
    return min(30.0, penalty), notes

def score_company(company: CompanyRequest):
    now = parse_dt(company.as_of) if company.as_of else datetime.now(timezone.utc)
    if now is None:
        now = datetime.now(timezone.utc)
    category_scores = {}
    accepted, rejected = [], []
    for item in company.evidence:
        pub = parse_dt(item.published_at)
        obs = parse_dt(item.observed_at)
        if pub is None or obs is None or pub > now or obs > now:
            rejected.append({"description": item.description, "reason": "invalid_or_future_timestamp"})
            continue
        if item.confidence < 0.5:
            rejected.append({"description": item.description, "reason": "confidence_below_0.5"})
            continue
        if item.fact_or_inference == "UNVERIFIED":
            rejected.append({"description": item.description, "reason": "unverified_claim_not_scored"})
            continue
        age_factor = freshness(item.published_at, now)
        primary_factor = 1.0 if item.primary_source else 0.70
        maturity_factor = MATURITY[item.status]
        classification_factor = 1.0 if item.fact_or_inference == "FACT" else 0.75\n        quality = age_factor * primary_factor * maturity_factor * item.confidence * classification_factor
        accepted.append((item, quality))
    raw = 0.0
    for category, weight in WEIGHTS.items():
        items = [(e, q) for e, q in accepted if e.category == category]
        items.sort(key=lambda pair: pair[1], reverse=True)
        combined = 0.0
        if items:
            combined = items[0][1]
            if len(items) > 1:
                combined += min(0.25, sum(q for _, q in items[1:]) * 0.10)
        combined = min(1.0, combined)
        points = weight * combined
        raw += points
        category_scores[category] = {
            "weight": weight, "evidence_count": len(items),
            "quality": round(combined, 3), "points": round(points, 2),
            "evidence": [
                {"description": e.description, "source": e.source_name,
                 "source_url": str(e.source_url), "published_at": e.published_at,
                 "status": e.status, "classification": e.fact_or_inference}
                for e, _ in items
            ],
        }
    penalty, price_notes = price_penalty(company.market)
    flags = sorted(set(company.risk_flags))
    risk_penalty = -sum(RISK_PENALTIES.get(flag, 0) for flag in flags)
    final = max(0.0, min(100.0, raw - penalty + risk_penalty))
    groups = {e.source_group.strip().lower() for e, _ in accepted}
    has_primary = any(e.primary_source for e, _ in accepted)
    has_financial = any(e.category == "financial_inflection" and e.status == "financially_confirmed" for e, _ in accepted)
    has_business_action = any(
        e.category in {"capex_execution", "distribution_expansion", "product_pipeline", "orders_customer_wins"}
        and e.status in {"approved", "funded", "under_execution", "commissioned"}
        for e, _ in accepted
    )
    severe = bool(SEVERE_FLAGS.intersection(flags))
    if rejected or len(groups) < 2 or not has_primary:
        decision = "NO_RECOMMENDATION"
        reason = "Evidence gate failed: rejected evidence, fewer than two independent source groups, or no primary source."
    elif severe:
        decision = "REJECT_OR_ESCALATE"
        reason = "Material governance, regulatory or balance-sheet risk requires escalation."
    elif not (has_financial and has_business_action):
        decision = "EARLY_WATCH_ONLY"
        reason = "Verified business action and financial confirmation are not both present."
    elif final >= 72:
        decision = "PRIORITY_RESEARCH"
        reason = "Strong pre-inflection evidence; valuation, downside and historical validation remain mandatory."
    elif final >= 55:
        decision = "WATCHLIST"
        reason = "Promising signals, but evidence strength or price asymmetry is insufficient."
    else:
        decision = "NO_ACTION"
        reason = "Signal strength is insufficient after price-maturity and risk adjustments."
    return {
        "symbol": company.symbol.upper(), "company_name": company.company_name,
        "exchange": company.exchange, "as_of": now.isoformat(),
        "score": round(final, 2), "raw_business_score": round(raw, 2),
        "price_maturity_penalty": round(penalty, 2), "risk_penalty": risk_penalty,
        "price_notes": price_notes, "risk_flags": flags,
        "independent_source_groups": len(groups), "primary_source_present": has_primary,
        "financial_confirmation": has_financial, "business_action_execution": has_business_action,
        "decision": decision, "decision_reason": reason,
        "category_breakdown": category_scores, "rejected_evidence": rejected,
        "next_actions": [
            {"owner": "Equity Research", "priority": "HIGH", "timeframe": "2 business days",
             "action": "Verify material claims against exchange filings, annual reports, regulator records and independent sources.",
             "success_metric": "Every material thesis claim has a primary source and independent corroboration."},
            {"owner": "Financial Research", "priority": "HIGH", "timeframe": "Before investment review",
             "action": "Build an eight-quarter revenue, margin, EBITDA, PAT, cash-flow, debt and working-capital bridge with bear/base/bull cases.",
             "success_metric": "Model reconciles to reported financials and separates guidance from assumptions."},
            {"owner": "Valuation Research", "priority": "HIGH", "timeframe": "Before entry consideration",
             "action": "Compare own-history and peer valuation, price recognition, liquidity, drawdown and downside.",
             "success_metric": "Documented valuation range and explicit downside case."},
            {"owner": "Research Governance", "priority": "CRITICAL" if decision == "NO_RECOMMENDATION" else "HIGH",
             "timeframe": "Immediate",
             "action": "Keep NO_RECOMMENDATION/NO_ACTION until all evidence and risk gates pass.",
             "success_metric": "No buy/sell call emitted from incomplete, stale or conflicting evidence."},
        ],
        "limitations": [
            "This endpoint scores supplied evidence; it does not discover companies or fetch live filings/prices.",
            "A source_group is a supplied independence label and requires a maintained source registry.",
            "A high score is research prioritisation, not a buy recommendation or expected return.",
        ],
    }

@router.get("/health")
def pre_inflection_health():
    return {
        "status": "implemented",
        "module": "Pre-Inflection Intelligence",
        "version": "1.0.0",
        "endpoints": ["/api/pre-inflection/score", "/api/pre-inflection/score-batch"],
        "data_ingestion": "NOT_CONNECTED",
        "historical_backtest": "NOT_IMPLEMENTED",
        "broker_execution": False,
        "fail_closed": True,
    }

@router.post("/score")
def score_endpoint(company: CompanyRequest):
    return score_company(company)

@router.post("/score-batch")
def score_batch_endpoint(batch: BatchRequest):
    results = [score_company(c) for c in batch.companies]
    results.sort(key=lambda item: item["score"], reverse=True)
    return {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "universe_count": len(results),
        "decision_counts": {
            key: sum(1 for r in results if r["decision"] == key)
            for key in sorted({r["decision"] for r in results})
        },
        "results": results,
        "note": "Ranking is only as complete as submitted evidence. No automated market-wide discovery is implied.",
    }
