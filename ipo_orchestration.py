"""IPO discovery-to-underwriting orchestration and IPO market-sensing API.

This layer closes the discovery hand-off: exchange feed records become normalized
candidate dossiers, evidence tasks and explicit readiness states. It deliberately
does not manufacture financial scores or convert unofficial GMP into demand evidence.
"""
from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field, model_validator

from ipo_feed import fetch_exchange_feed

router = APIRouter(prefix="/api/ipo/intelligence", tags=["IPO orchestration and market sensing"])

FACTOR_REQUIREMENTS = {
    "business_quality": ["business model", "industry position", "customer concentration", "growth drivers"],
    "financial_quality": ["3-year audited P&L", "3-year balance sheet", "cash-flow statement", "working-capital analysis"],
    "valuation": ["post-issue market capitalisation", "P/E", "EV/EBITDA", "peer valuation", "fresh issue vs OFS"],
    "governance": ["promoter background", "litigation", "related-party transactions", "auditor qualifications"],
    "issue_structure": ["issue size", "fresh issue/OFS split", "use of proceeds", "anchor allocation"],
    "demand_and_positioning": ["official QIB demand", "official NII demand", "official retail demand", "anchor investor quality"],
    "listing_gain_setup": ["issue pricing context", "market regime", "peer listing outcomes", "downside scenarios"],
}

class MarketSnapshot(BaseModel):
    observed_at: str
    source_url: str
    source_class: str = Field(description="EXCHANGE, INDEX_PROVIDER, REGULATOR, or OTHER")
    nifty_1d_pct: float | None = None
    nifty_5d_pct: float | None = None
    nifty_20d_pct: float | None = None
    india_vix: float | None = Field(default=None, ge=0)
    advance_decline_ratio: float | None = Field(default=None, ge=0)
    recent_ipo_listing_median_pct: float | None = None
    recent_ipo_positive_listing_share_pct: float | None = Field(default=None, ge=0, le=100)
    subscription_qib_median: float | None = Field(default=None, ge=0)
    subscription_retail_median: float | None = Field(default=None, ge=0)
    gmp_pct: float | None = Field(default=None, description="Unofficial context only; never included in demand score.")

    @model_validator(mode="after")
    def validate_snapshot(self):
        stamp = datetime.fromisoformat(self.observed_at.replace("Z", "+00:00"))
        if stamp.tzinfo is None or stamp > datetime.now(timezone.utc):
            raise ValueError("observed_at must be timezone-aware and not future-dated")
        if not self.source_url.startswith("https://"):
            raise ValueError("source_url must be HTTPS")
        return self


def _market_regime(s: MarketSnapshot) -> dict[str, Any]:
    signals = []
    risk_points = 0
    usable = 0
    if s.nifty_20d_pct is not None:
        usable += 1
        if s.nifty_20d_pct < -3:
            risk_points += 2; signals.append("NIFTY 20-day return below -3%: risk-off")
        elif s.nifty_20d_pct > 2:
            signals.append("NIFTY 20-day return above +2%: supportive trend")
        else:
            signals.append("NIFTY 20-day return neutral")
    if s.india_vix is not None:
        usable += 1
        if s.india_vix >= 20:
            risk_points += 2; signals.append("India VIX at/above 20: elevated volatility")
        elif s.india_vix >= 15:
            risk_points += 1; signals.append("India VIX 15-20: caution")
        else:
            signals.append("India VIX below 15: comparatively calmer volatility")
    if s.advance_decline_ratio is not None:
        usable += 1
        if s.advance_decline_ratio < 0.7:
            risk_points += 1; signals.append("Breadth weak: advance/decline below 0.7")
        elif s.advance_decline_ratio > 1.3:
            signals.append("Breadth positive: advance/decline above 1.3")
        else:
            signals.append("Market breadth neutral")
    if s.recent_ipo_positive_listing_share_pct is not None:
        usable += 1
        if s.recent_ipo_positive_listing_share_pct < 45:
            risk_points += 1; signals.append("Recent IPO listing breadth weak")
        elif s.recent_ipo_positive_listing_share_pct >= 65:
            signals.append("Recent IPO listing breadth supportive")
        else:
            signals.append("Recent IPO listing breadth mixed")
    if s.recent_ipo_listing_median_pct is not None:
        usable += 1
        if s.recent_ipo_listing_median_pct < 0:
            risk_points += 1; signals.append("Recent IPO median listing return negative")
        else:
            signals.append("Recent IPO median listing return non-negative")
    if usable < 2:
        regime = "UNRATED_INSUFFICIENT_MARKET_INPUTS"
    elif risk_points >= 4:
        regime = "RISK_OFF"
    elif risk_points >= 2:
        regime = "CAUTIOUS"
    else:
        regime = "SUPPORTIVE_OR_NEUTRAL"
    return {
        "regime": regime, "risk_points": risk_points, "usable_independent_dimensions": usable,
        "signals": signals, "gmp_treatment": "EXCLUDED_FROM_REGIME_AND_DEMAND_SCORING",
        "source_class": s.source_class, "source_url": s.source_url, "observed_at": s.observed_at,
    }


def _candidate(row: dict[str, Any]) -> dict[str, Any]:
    name = row.get("name") or "Unknown issuer"
    confirmed = {
        "issuer_name": name,
        "open_date": row.get("open_date"),
        "close_date": row.get("close_date"),
        "price_band_low": row.get("price_band_low"),
        "price_band_high": row.get("price_band_high"),
        "lot_size": row.get("lot_size"),
        "issue_size": row.get("issue_size"),
        "offer_document_url": row.get("offer_document_url"),
        "exchange_symbol": row.get("symbol"),
        "discovery_source": row.get("official_source_url"),
        "discovered_at": row.get("retrieved_at"),
    }
    tasks = []
    factor_status = {}
    for factor, requirements in FACTOR_REQUIREMENTS.items():
        factor_status[factor] = {"status": "NOT_ASSESSED", "required_evidence": requirements}
        tasks.append({"factor": factor, "task": "collect_and_verify", "required_evidence": requirements})
    if not confirmed["offer_document_url"]:
        tasks.insert(0, {"factor": "filing", "task": "locate_official_RHP_DRHP", "status": "BLOCKED_NO_DOCUMENT_URL"})
    else:
        tasks.insert(0, {"factor": "filing", "task": "retrieve_parse_and_review_RHP", "status": "PENDING"})
    return {
        "issuer": name,
        "stage": "CURRENT_OR_UPCOMING",
        "exchange_record": confirmed,
        "factor_status": factor_status,
        "evidence_tasks": tasks,
        "underwriting_score": None,
        "recommendation": "RESEARCH_REQUIRED",
        "decision_reason": "Discovery record is not an underwriting dossier. No factor score is fabricated.",
        "critical_gaps": ["official filing extraction", "audited financial analysis", "valuation and peer comparison",
                          "governance review", "verified demand snapshots", "listing downside scenarios"],
    }


@router.get("/scan")
def scan_ipo_universe(force_refresh: bool = Query(default=False)):
    """Pull official exchange IPO feed and turn every record into a research dossier."""
    feed = fetch_exchange_feed(force=force_refresh)
    records = feed.get("records") or []
    dossiers = [_candidate(row) for row in records]
    source_health = feed.get("source_health") or {}
    return {
        "engine": "MarketIntel IPO Discovery-to-Underwriting Orchestrator V1",
        "as_of": datetime.now(timezone.utc).isoformat(),
        "feed_status": feed.get("status"),
        "discovered_count": len(dossiers),
        "dossier_count": len(dossiers),
        "automatically_rankable_count": 0,
        "research_required_count": len(dossiers),
        "candidates": dossiers,
        "source_health": source_health,
        "next_action": "Run official filing ingestion, parse audited statements, calculate factor metrics, attach source lineage, then call the pre-listing decision engine.",
        "limitations": ["NSE/BSE feed availability is dynamic", "BSE table parser may require schema review",
                        "GMP is not sourced from official exchanges and is excluded", "no APPLY verdict until verified underwriting evidence exists"],
    }


@router.post("/market-sensing")
def market_sensing(snapshot: MarketSnapshot):
    """Transparent market-regime assessment; no investment decision from GMP."""
    return {
        "engine": "MarketIntel IPO Market Sensing V1",
        "as_of": datetime.now(timezone.utc).isoformat(),
        "assessment": _market_regime(snapshot),
        "ipo_demand": {
            "qib_median": snapshot.subscription_qib_median,
            "retail_median": snapshot.subscription_retail_median,
            "status": "OBSERVED_INPUT" if snapshot.subscription_qib_median is not None or snapshot.subscription_retail_median is not None else "MISSING",
            "interpretation": "Official exchange-sourced category-wise subscription is required; no inference from GMP.",
        },
        "gmp": {
            "reported_pct": snapshot.gmp_pct,
            "status": "UNOFFICIAL_CONTEXT_ONLY" if snapshot.gmp_pct is not None else "NOT_PROVIDED",
            "score_contribution": 0,
        },
        "decision_policy": "Market regime adjusts listing-risk context; it cannot override issuer fundamentals, valuation, governance or source-verification gates.",
    }


@router.get("/readiness")
def readiness():
    feed = fetch_exchange_feed(force=False)
    return {
        "orchestrator": "READY",
        "feed_status": feed.get("status"),
        "feed_records": feed.get("record_count", 0),
        "filing_extraction": "NOT_IMPLEMENTED_IN_THIS_RELEASE",
        "audited_financial_auto_scoring": "NOT_IMPLEMENTED_IN_THIS_RELEASE",
        "subscription_auto_polling": "NOT_IMPLEMENTED_IN_THIS_RELEASE",
        "market_regime_assessment": "AVAILABLE_VIA_POST_market-sensing",
        "gmp_policy": "UNOFFICIAL_ONLY_ZERO_SCORE_WEIGHT",
        "final_recommendation": "REQUIRES_COMPLETE_VERIFIED_DOSSIER",
    }
