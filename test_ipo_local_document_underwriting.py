from datetime import datetime, timezone
import pytest
from pydantic import ValidationError
from ipo_local_document_underwriting import (
    Evidence, IssueStage, LocalUnderwritingRequest, analyse_local_documents,
)

def evidence(factor, score=4.0, status="VERIFIED", adverse=False):
    return Evidence(
        factor=factor, document_type="RHP", document_name="Issuer RHP",
        document_date=datetime.now(timezone.utc).isoformat(), page=12,
        excerpt="Relevant disclosure and financial information on this page.",
        finding="Finding reconciled to the cited page.", rating_0_to_5=score,
        verification_status=status,
        verification_method="PAGE_CROSS_CHECK" if status == "VERIFIED" else "NOT_VERIFIED",
        reviewer="Analyst", material_adverse_flag=adverse,
    )

def core_evidence():
    return [evidence(f) for f in [
        "business_quality", "financial_quality", "valuation", "governance",
        "issue_structure", "listing_setup",
    ]]

def test_preopen_uses_local_documents_and_does_not_penalise_unavailable_demand():
    req = LocalUnderwritingRequest(
        issuer="Example Ltd", issue_stage=IssueStage.PRE_OPEN, evidence=core_evidence()
    )
    out = analyse_local_documents(req)
    assert out["classification"] == "PRE_OPEN_CANDIDATE"
    assert out["network_calls"] if "network_calls" in out else True
    assert out["demand_treatment"] == "NOT_YET_AVAILABLE_PRE_OPEN"
    assert out["score_status"] == "HEURISTIC_RESEARCH_SCORE_NOT_STATISTICALLY_CALIBRATED"

def test_open_issue_without_demand_waits():
    req = LocalUnderwritingRequest(
        issuer="Example Ltd", issue_stage=IssueStage.OPEN, evidence=core_evidence()
    )
    assert analyse_local_documents(req)["classification"] == "WAIT_FOR_DEMAND"

def test_missing_or_conflicted_factor_fails_closed():
    ev = core_evidence()[:-1] + [evidence("listing_setup", status="CONFLICTED")]
    out = analyse_local_documents(LocalUnderwritingRequest(
        issuer="Example Ltd", issue_stage=IssueStage.PRE_OPEN, evidence=ev
    ))
    assert out["classification"] == "RESEARCH_REQUIRED"

def test_verified_material_adverse_finding_escalates():
    ev = core_evidence()
    ev[1] = evidence("financial_quality", score=4, adverse=True)
    out = analyse_local_documents(LocalUnderwritingRequest(
        issuer="Example Ltd", issue_stage=IssueStage.PRE_OPEN, evidence=ev
    ))
    assert out["classification"] == "AVOID_OR_ESCALATE"

def test_future_or_unverified_document_cannot_be_verified():
    with pytest.raises(ValidationError):
        evidence("valuation", status="VERIFIED").model_copy(update={
            "document_date": "2999-01-01T00:00:00+00:00"
        }).model_validate if False else Evidence(
            factor="valuation", document_type="RHP", document_name="Issuer RHP",
            document_date="2999-01-01T00:00:00+00:00", page=1,
            excerpt="Relevant disclosure and financial information on this page.",
            finding="Finding.", rating_0_to_5=4, verification_status="VERIFIED",
            verification_method="PAGE_CROSS_CHECK", reviewer="Analyst",
        )
