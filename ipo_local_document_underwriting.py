"""Local-document-first IPO underwriting. No network calls or online market-data dependency.

Evidence is supplied from public issuer/exchange/regulatory documents already held locally.
This module checks provenance/completeness and produces a transparent research classification;
it does not claim calibrated listing probabilities or execute an application.
"""
from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator

router = APIRouter(prefix="/api/ipo/local-underwriting", tags=["IPO local document underwriting"])

FACTOR_WEIGHTS = {
    "business_quality": 15,
    "financial_quality": 20,
    "valuation": 20,
    "governance": 15,
    "issue_structure": 10,
    "demand_and_positioning": 10,
    "listing_setup": 10,
}
ALLOWED_DOCUMENT_TYPES = {
    "DRHP", "RHP", "ADDENDUM", "ANNUAL_REPORT", "AUDITED_FINANCIALS",
    "CREDIT_RATING", "EXCHANGE_DISCLOSURE", "REGULATORY_ORDER", "OTHER_PUBLIC_FILING",
}

class IssueStage(str, Enum):
    PRE_OPEN = "PRE_OPEN"
    OPEN = "OPEN"
    CLOSED_AWAITING_LISTING = "CLOSED_AWAITING_LISTING"
    LISTED = "LISTED"

class Evidence(BaseModel):
    factor: Literal[
        "business_quality", "financial_quality", "valuation", "governance",
        "issue_structure", "demand_and_positioning", "listing_setup"
    ]
    document_type: str
    document_name: str = Field(min_length=2, max_length=240)
    document_date: str
    page: int = Field(gt=0)
    excerpt: str = Field(min_length=12, max_length=2000)
    finding: str = Field(min_length=3, max_length=1000)
    rating_0_to_5: float = Field(ge=0, le=5)
    verification_status: Literal["VERIFIED", "UNVERIFIED", "CONFLICTED"]
    verification_method: Literal[
        "PAGE_CROSS_CHECK", "AUDITOR_STATEMENT_CHECK", "MULTI_DOCUMENT_RECONCILIATION",
        "CALCULATION_REPERFORMED", "LEGAL_DISCLOSURE_REVIEW", "NOT_VERIFIED"
    ]
    reviewer: str = Field(min_length=2, max_length=120)
    material_adverse_flag: bool = False

    @model_validator(mode="after")
    def validate_document(self):
        if self.document_type not in ALLOWED_DOCUMENT_TYPES:
            raise ValueError("Document type is not an accepted public filing category.")
        dt = datetime.fromisoformat(self.document_date.replace("Z", "+00:00"))
        if dt.tzinfo is None or dt > datetime.now(timezone.utc):
            raise ValueError("Document date must be timezone-aware and not future-dated.")
        if self.verification_status == "VERIFIED" and self.verification_method == "NOT_VERIFIED":
            raise ValueError("Verified evidence requires an actual verification method.")
        if self.verification_status != "VERIFIED" and self.verification_method != "NOT_VERIFIED":
            raise ValueError("Unverified/conflicted evidence cannot claim a completed verification method.")
        return self

class LocalUnderwritingRequest(BaseModel):
    issuer: str = Field(min_length=2, max_length=180)
    issue_stage: IssueStage
    evidence: list[Evidence] = Field(min_length=1, max_length=500)
    known_material_risks: list[str] = Field(default_factory=list, max_length=100)
    demand_data_available: bool = False
    analyst_notes: str = Field(default="", max_length=5000)

    @model_validator(mode="after")
    def stage_demand_consistency(self):
        if self.issue_stage == IssueStage.PRE_OPEN and self.demand_data_available:
            raise ValueError("Live subscription demand cannot be marked available before the issue opens.")
        return self

def analyse_local_documents(req: LocalUnderwritingRequest) -> dict:
    verified = [e for e in req.evidence if e.verification_status == "VERIFIED"]
    conflicted = [e for e in req.evidence if e.verification_status == "CONFLICTED"]
    unverified = [e for e in req.evidence if e.verification_status == "UNVERIFIED"]
    factor_scores = {}
    factor_status = {}
    for factor, weight in FACTOR_WEIGHTS.items():
        rows = [e for e in verified if e.factor == factor]
        factor_scores[factor] = round(sum(e.rating_0_to_5 for e in rows) / len(rows), 2) if rows else None
        factor_status[factor] = "VERIFIED" if rows else (
            "CONFLICTED" if any(e.factor == factor for e in conflicted) else
            "UNVERIFIED" if any(e.factor == factor for e in unverified) else
            "NOT_PROVIDED"
        )

    # Demand is stage-dependent. Before opening, its absence is expected and must not
    # be treated as a negative issuer-quality finding; it does prevent listing-demand clearance.
    required_for_issuer_quality = [x for x in FACTOR_WEIGHTS if x != "demand_and_positioning"]
    missing_core = [x for x in required_for_issuer_quality if factor_scores[x] is None]
    conflict_factors = sorted({e.factor for e in conflicted})
    adverse = [e for e in verified if e.material_adverse_flag]
    weighted = sum(
        (factor_scores[f] / 5.0) * FACTOR_WEIGHTS[f]
        for f in required_for_issuer_quality if factor_scores[f] is not None
    )
    denominator = sum(FACTOR_WEIGHTS[f] for f in required_for_issuer_quality if factor_scores[f] is not None)
    quality_score = round(weighted / denominator * 100, 1) if denominator else None

    if conflict_factors or missing_core or unverified:
        classification = "RESEARCH_REQUIRED"
        reason = "Evidence is incomplete, unverified or contradictory; no opportunity clearance."
    elif adverse:
        classification = "AVOID_OR_ESCALATE"
        reason = "At least one verified material adverse finding requires escalation."
    elif quality_score is not None and quality_score < 45:
        classification = "NOT_ATTRACTIVE"
        reason = "Verified issuer-quality assessment is weak under the transparent rubric."
    elif req.issue_stage == IssueStage.PRE_OPEN:
        classification = "PRE_OPEN_CANDIDATE"
        reason = "Issuer-quality screen is complete; listing-demand evidence is not yet available."
    elif factor_scores["demand_and_positioning"] is None:
        classification = "WAIT_FOR_DEMAND"
        reason = "Issuer-quality screen is complete, but verified demand evidence is missing."
    elif quality_score is not None and quality_score >= 70 and factor_scores["demand_and_positioning"] >= 3.5:
        classification = "OPPORTUNITY_CANDIDATE_FOR_SHADOW_REVIEW"
        reason = "Transparent document-based screen passed; this is not a calibrated listing prediction."
    else:
        classification = "WAIT_OR_AVOID"
        reason = "The documented issuer-quality and demand evidence does not clear the research thresholds."

    return {
        "issuer": req.issuer,
        "classification": classification,
        "reason": reason,
        "document_quality_score_0_to_100": quality_score,
        "score_status": "HEURISTIC_RESEARCH_SCORE_NOT_STATISTICALLY_CALIBRATED",
        "factor_weights_pct": FACTOR_WEIGHTS,
        "factor_scores_0_to_5": factor_scores,
        "factor_status": factor_status,
        "verified_evidence_count": len(verified),
        "unverified_evidence_count": len(unverified),
        "conflicted_evidence_count": len(conflicted),
        "material_adverse_findings": [
            {"factor": e.factor, "document": e.document_name, "page": e.page, "finding": e.finding}
            for e in adverse
        ],
        "known_material_risks": req.known_material_risks,
        "demand_treatment": (
            "NOT_YET_AVAILABLE_PRE_OPEN" if req.issue_stage == IssueStage.PRE_OPEN
            else "REQUIRES_VERIFIED_PUBLIC_SUBSCRIPTION_RECORD" if not req.demand_data_available
            else "DEMAND_EVIDENCE_SUBMITTED_FOR_REVIEW"
        ),
        "execution": "RESEARCH_ONLY_NO_APPLICATION_OR_ORDER",
    }

@router.get("/health")
def health():
    return {
        "status": "ready",
        "mode": "LOCAL_PUBLIC_DOCUMENTS_ONLY",
        "network_calls": False,
        "required_inputs": list(FACTOR_WEIGHTS),
        "score_status": "HEURISTIC_NOT_CALIBRATED",
    }

@router.post("/analyse")
def analyse(req: LocalUnderwritingRequest):
    return analyse_local_documents(req)
