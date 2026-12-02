import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from marketintel_direction import build_direction

def test_fail_closed_when_evidence_not_verified():
    r=build_direction(domain="EQUITY",subject="example",verified=False,source_references=["url"],direction="BUY")
    assert r["direction"]=="NO RECOMMENDATION"
    assert r["internal_status"].startswith("BLOCKED")
    assert r["client_validation_request"] is None

def test_fail_closed_when_gaps_remain():
    r=build_direction(domain="IPO",subject="example",verified=True,critical_gaps=["missing filing"],source_references=["url"],direction="APPLY")
    assert r["direction"]=="NO RECOMMENDATION"
    assert r["internal_research_tasks"][0]["status"]=="OPEN"

def test_verified_direction_can_close():
    r=build_direction(domain="EQUITY",subject="example",verified=True,source_references=["exchange filing"],direction="WATCH",action_now="Monitor")
    assert r["direction"]=="WATCH"
    assert r["internal_status"]=="CLOSED — DIRECTION ISSUED"
