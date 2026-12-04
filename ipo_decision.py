"""Evidence-gated IPO underwriting and Apply-vs-Wait comparison logic."""
from __future__ import annotations
from datetime import datetime, timezone
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator
from ipo_feed import fetch_exchange_feed, get_feed_health, router as ipo_feed_router

router = APIRouter(prefix="/api/ipo", tags=["IPO Intelligence"])
DIMENSIONS = ("business_quality", "financial_quality", "valuation", "governance", "issue_quality", "liquidity", "risk_adjusted_upside")
WEIGHTS = {"business_quality":25, "financial_quality":20, "valuation":20, "governance":15, "issue_quality":10, "liquidity":5, "risk_adjusted_upside":5}
class IpoCandidate(BaseModel):
    name: str = Field(min_length=2, max_length=180)
    bucket: Literal["CURRENT_OPEN","UPCOMING"]
    exchange_segment: Literal["MAINBOARD","SME","UNKNOWN"] = "UNKNOWN"
    min_lot_inr: float | None = Field(default=None, ge=0)
    price_band_low: float | None = Field(default=None, ge=0)
    price_band_high: float | None = Field(default=None, ge=0)
    filing_verified: bool = False
    evidence_verified: bool = False
    evidence_as_of: str = ""
    source_references: list[str] = Field(default_factory=list)
    critical_gaps: list[str] = Field(default_factory=list)
    scores: dict[str, float] = Field(default_factory=dict, description="Analyst-supported 0–5 score per dimension; omit unknown dimensions.")
    thesis: str = ""
    contrary_evidence: list[str] = Field(default_factory=list)
    expected_gain_pct: float | None = Field(default=None, description="Optional sourced scenario, not a promise; never used as standalone buy evidence.")
    @model_validator(mode="after")
    def score_range(self):
        for k,v in self.scores.items():
            if k not in DIMENSIONS or not 0 <= v <= 5: raise ValueError(f"scores must use known dimensions and 0–5 values; invalid {k}")
        return self
class ApplyWaitRequest(BaseModel):
    candidates: list[IpoCandidate] = Field(min_length=1, max_length=100)
    capital_inr: float = Field(default=50000, gt=0)
    min_score_to_consider: float = Field(default=70, ge=0, le=100)
    comparison_margin: float = Field(default=5, ge=0, le=30)
    as_of: str = ""
def score(c):
    present={k:v for k,v in c.scores.items() if k in WEIGHTS}
    weight=sum(WEIGHTS[k] for k in present)
    raw=sum((v/5)*WEIGHTS[k] for k,v in present.items())
    coverage=weight
    total=raw/(weight or 1)*100
    # Evidence is fail-closed: every weighted dimension must be scored, references must be real HTTPS URLs,
    # and the as-of value must parse as an ISO date/time. This validates structure, not the truth of sources.
    from urllib.parse import urlparse
    from datetime import date
    valid_refs = bool(c.source_references) and all(
        urlparse(ref).scheme == "https" and bool(urlparse(ref).netloc) for ref in c.source_references
    )
    try:
        date.fromisoformat(c.evidence_as_of[:10])
        valid_as_of = len(c.evidence_as_of) >= 10
    except (ValueError, TypeError):
        valid_as_of = False
    verified=bool(c.evidence_verified and c.filing_verified and valid_refs and valid_as_of and not c.critical_gaps and coverage==100)
    return {"score":round(total,1),"coverage_pct":coverage,"evidence_complete":verified,"score_dimensions":present}
def rank_candidates(candidates, capital):
    rows=[]
    for c in candidates:
        s=score(c);s["capital_eligible"]=c.min_lot_inr is not None and c.min_lot_inr<=capital
        s["quality_rank_score"]=s["score"] if s["evidence_complete"] else None
        rows.append({"candidate":c,"assessment":s})
    return sorted(rows,key=lambda x:(x["assessment"]["quality_rank_score"] is not None,x["assessment"]["quality_rank_score"] or -1),reverse=True)
def make_report(req):
    ranked=rank_candidates(req.candidates,req.capital_inr)
    current=[x for x in ranked if x["candidate"].bucket=="CURRENT_OPEN"]
    upcoming=[x for x in ranked if x["candidate"].bucket=="UPCOMING"]
    eligible_upcoming=[x for x in upcoming if x["assessment"]["evidence_complete"] and x["assessment"]["capital_eligible"]]
    best_up=eligible_upcoming[0] if eligible_upcoming else None
    decisions=[]
    for x in current:
        c=x["candidate"];a=x["assessment"]
        if not a["evidence_complete"]:
            action="WAIT — NOT VERIFIED"
            reason="Complete source-backed filing and all seven scoring dimensions before an application verdict."
        elif not a["capital_eligible"]:
            action="SKIP — CAPITAL INELIGIBLE"
            reason=f"Minimum lot exceeds declared capital of ₹{req.capital_inr:,.0f}."
        elif a["score"]<req.min_score_to_consider:
            action="SKIP"
            reason=f"Verified composite score {a['score']:.1f} is below the minimum {req.min_score_to_consider:.1f}."
        elif best_up and best_up["assessment"]["score"]>=a["score"]+req.comparison_margin:
            action="WAIT FOR UPCOMING"
            reason=f"Verified upcoming candidate {best_up['candidate'].name} scores {best_up['assessment']['score']:.1f}, at least {req.comparison_margin:.1f} points stronger; preserve capital pending its issue window and final valuation."
        else:
            action="APPLY — CONDITIONAL"
            reason="Score and evidence gates pass; confirm final price band, dates, subscription context and portfolio/capital allocation before applying."
        decisions.append({"ipo":c.name,"action":action,"score":a["score"],"score_coverage_pct":a["coverage_pct"],"capital_eligible":a["capital_eligible"],"reason":reason,"risks":c.contrary_evidence,"gaps":c.critical_gaps,"source_references":c.source_references,"as_of":c.evidence_as_of})
    best_current=next((x for x in current if x["assessment"]["evidence_complete"] and x["assessment"]["capital_eligible"]),None)
    if best_up and (not best_current or best_up["assessment"]["score"]>=best_current["assessment"]["score"]+req.comparison_margin):
        portfolio="WAIT / RESERVE CAPITAL for the stronger verified upcoming candidate; do not apply to a weaker current issue solely to stay invested."
    elif best_current and best_current["assessment"]["score"]>=req.min_score_to_consider:
        portfolio="CURRENT IPO MAY QUALIFY; upcoming candidates do not yet clear the configured comparative advantage. Apply only conditionally and within the user's capital/risk plan."
    else:
        portfolio="PRESERVE CAPITAL / NO APPLY until a candidate clears evidence, quality, valuation and risk gates."
    return {"engine":"MarketIntel IPO Apply-vs-Wait V1","evaluated_at":datetime.now(timezone.utc).isoformat(),"user_as_of":req.as_of or None,"capital_inr":req.capital_inr,"portfolio_decision":portfolio,"current_ipo_decisions":decisions,"ranked_pipeline":[{"name":x["candidate"].name,"bucket":x["candidate"].bucket,"score":x["assessment"]["score"],"verified_comparable":x["assessment"]["evidence_complete"],"capital_eligible":x["assessment"]["capital_eligible"],"coverage_pct":x["assessment"]["coverage_pct"],"source_references":x["candidate"].source_references} for x in ranked],"policy":{"gmp":"not accepted as an evidence score or decision driver","gain":"risk-adjusted upside score is analyst input, not a promised return","unverified":"fail closed; no APPLY verdict","listing_trade":"separate process requiring verified live listing price, timestamp, volume/liquidity and pre-defined entry/invalidation; this endpoint does not issue live listing orders","upcoming":"do not infer superiority from calendar status; require verified filings and comparable score coverage"}}
@router.get("/health")
def ipo_health():
    return {"status":"ready","live_ipo_feed":"PUBLIC NSE/BSE SOURCE ADAPTER ENABLED; availability dynamically checked at /api/ipo/feed","purpose":"evidence-gated current IPO vs upcoming IPO comparison; user-provided or ingested source-verified candidates required","gmp":"excluded from decision score"}
@router.post("/apply-vs-wait")
def apply_vs_wait(req: ApplyWaitRequest):
    return make_report(req)
@router.post("/rank")
def rank(req: ApplyWaitRequest):
    return make_report(req)["ranked_pipeline"]
