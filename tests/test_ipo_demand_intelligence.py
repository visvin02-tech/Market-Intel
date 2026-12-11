from datetime import datetime, timezone
from ipo_demand_intelligence import IpoDemandRequest, assess, WEIGHTS

def evidence():
    now = datetime.now(timezone.utc).isoformat()
    return [
        {"claim": "Audited annual report", "source_url": "https://issuer.example/rhp.pdf",
         "source_class": "ISSUER_RHP", "published_at": now, "observed_at": now, "primary_source": True, "supports": list(WEIGHTS)},
        {"claim": "Independent industry demand report", "source_url": "https://research.example/report",
         "source_class": "INDEPENDENT_RESEARCH", "published_at": now, "observed_at": now, "supports": list(WEIGHTS)}
    ]

def all_scores():
    return {k: 4.0 for k in WEIGHTS}

def test_missing_factors_fail_closed():
    req = IpoDemandRequest(company="Example Ltd", ipo_stage="OPEN",
        scores={"end_customer_demand": 4.5}, evidence=evidence())
    result = assess(req)
    assert result["evidence_complete"] is False
    assert result["decision"] == "PROVISIONAL — INCOMPLETE EVIDENCE"

def test_anchor_allocation_is_not_live_qib_confirmation():
    req = IpoDemandRequest(company="Example Ltd", ipo_stage="OPEN",
        scores=all_scores(), evidence=evidence(),
        qib={"stage": "PRE_OPEN_ANCHOR", "anchor_allocation_inr": 500000000,
             "anchor_investor_count": 20, "source_as_of": datetime.now(timezone.utc).isoformat()})
    result = assess(req)
    assert result["qib_analysis"]["positive_qib_confirmation"] is False
    assert "ANCHOR SIGNAL ONLY" in result["qib_analysis"]["interpretation"]

def test_live_qib_requires_non_anchor_verification_and_timestamp():
    now = datetime.now(timezone.utc).isoformat()
    req = IpoDemandRequest(company="Example Ltd", ipo_stage="OPEN",
        scores=all_scores(), evidence=evidence(),
        qib={"stage": "DAY1", "qib_subscription_x": 2.1,
             "qib_bid_value_inr": 1000000000, "qib_allocation_value_inr": 500000000,
             "non_anchor_qib_demand_verified": True, "source_as_of": now, "source_url": "https://www.nseindia.com/ipo-subscription"})
    result = assess(req)
    assert result["qib_analysis"]["positive_qib_confirmation"] is True
    assert result["evidence_complete"] is True

def test_gmp_not_a_scoring_dimension():
    assert "gmp" not in WEIGHTS

def test_zero_live_qib_subscription_is_not_positive_confirmation():
    now = datetime.now(timezone.utc).isoformat()
    req = IpoDemandRequest(company="Example Ltd", ipo_stage="OPEN",
        scores=all_scores(), evidence=evidence(),
        qib={"stage": "DAY1", "qib_subscription_x": 0.0, "qib_bid_value_inr": 0.0,
             "qib_allocation_value_inr": 500000000,
             "non_anchor_qib_demand_verified": True, "source_as_of": now,
             "source_url": "https://www.nseindia.com/ipo-subscription"})
    result = assess(req)
    assert result["qib_analysis"]["verified_live_qib_data"] is True
    assert result["qib_analysis"]["positive_qib_confirmation"] is False
    assert "BELOW 1.0x" in result["qib_analysis"]["interpretation"]

def test_weighting_totals_one_hundred_and_evidence_is_linked():
    assert sum(WEIGHTS.values()) == 100
    req = IpoDemandRequest(company="Example Ltd", ipo_stage="OPEN",
        scores=all_scores(), evidence=evidence())
    result = assess(req)
    assert result["evidence_linkage_pct"] == 100
    assert result["evidence_complete"] is True

def test_demand_routes_are_mounted_in_fastapi():
    from main import app
    paths = set(app.openapi()["paths"])
    assert "/api/ipo/demand-health" in paths
    assert "/api/ipo/demand-assessment" in paths
