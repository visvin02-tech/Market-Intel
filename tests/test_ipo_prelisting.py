from datetime import datetime, timezone
from ipo_prelisting import PreListingRequest, assess_prelisting
from main import app

NOW = datetime.now(timezone.utc).isoformat()
FACTORS = [
    "business_quality", "financial_quality", "valuation",
    "governance", "issue_structure", "demand_and_positioning", "listing_gain_setup"
]

def evidence():
    return [
        {"claim": "Issuer RHP and audited financial statements", "source_url": "https://www.nseindia.com/ipo", "source_class": "ISSUER_RHP", "published_at": NOW, "observed_at": NOW, "supports": ["business_quality", "financial_quality", "valuation", "issue_structure"]},
        {"claim": "Independent credit and peer valuation assessment", "source_url": "https://www.crisil.com/ratings", "source_class": "CREDIT_RATING", "published_at": NOW, "observed_at": NOW, "supports": ["valuation", "governance", "demand_and_positioning", "listing_gain_setup"]},
    ]

def payload(**updates):
    data = {
        "company": "Example IPO Ltd", "stage": "OPEN_PRE_SUBSCRIPTION",
        "issue_price_low": 100, "issue_price_high": 110, "lot_size": 100,
        "capital_inr": 15000, "scores": {k: 4.0 for k in FACTORS},
        "evidence": evidence(), "as_of": NOW
    }
    data.update(updates)
    return data

def test_prelisting_apply_does_not_require_live_market_data_or_qib():
    result = assess_prelisting(PreListingRequest(**payload()))
    assert result["recommendation"] == "APPLY"
    assert result["policy"]["live_market_price_required"] is False
    assert result["subscription"]["provided"] is False

def test_weak_valuation_is_avoid_even_with_high_total_score():
    scores = {k: 5.0 for k in FACTORS}
    scores["valuation"] = 1.0
    result = assess_prelisting(PreListingRequest(**payload(scores=scores)))
    assert result["recommendation"] == "AVOID"

def test_missing_factor_evidence_fails_closed():
    ev = evidence()
    ev[1]["supports"] = ["business_quality"]
    result = assess_prelisting(PreListingRequest(**payload(evidence=ev)))
    assert result["recommendation"] == "INSUFFICIENT EVIDENCE"

def test_lot_above_capital_is_not_recommended():
    result = assess_prelisting(PreListingRequest(**payload(capital_inr=5000)))
    assert result["recommendation"] == "AVOID — LOT EXCEEDS CAPITAL"

def test_open_issue_with_missing_qib_is_downgraded_not_blocked_by_live_price():
    result = assess_prelisting(PreListingRequest(**payload(stage="OPEN_DAY2")))
    assert result["recommendation"] == "APPLY SPECULATIVELY"
    assert result["policy"]["live_market_price_required"] is False

def test_low_qib_demand_blocks_apply():
    subscription = {"stage": "FINAL", "qib_x": 0.3, "nii_x": 1.4, "retail_x": 2.0, "observed_at": NOW, "source_url": "https://www.nseindia.com/ipo"}
    result = assess_prelisting(PreListingRequest(**payload(stage="OPEN_FINAL", subscription=subscription)))
    assert result["recommendation"] == "AVOID"

def test_prelisting_route_is_mounted():
    paths = set(app.openapi()["paths"])
    assert "/api/ipo/prelisting-health" in paths
    assert "/api/ipo/prelisting-recommendation" in paths

def test_qib_source_must_be_official_exchange():
    subscription = {"stage": "FINAL", "qib_x": 0.3, "nii_x": 1.4, "retail_x": 2.0, "observed_at": NOW, "source_url": "https://example.com/ipo"}
    import pytest
    with pytest.raises(ValueError):
        PreListingRequest(**payload(stage="OPEN_FINAL", subscription=subscription))

def test_subscription_stage_must_match_ipo_stage():
    subscription = {"stage": "DAY1", "qib_x": 1.2, "observed_at": NOW, "source_url": "https://www.nseindia.com/ipo"}
    import pytest
    with pytest.raises(ValueError):
        PreListingRequest(**payload(stage="OPEN_FINAL", subscription=subscription))

def test_unresolved_contrary_evidence_downgrades_apply():
    result = assess_prelisting(PreListingRequest(**payload(unresolved_contrary_evidence=["Promoter pledge exposure remains unresolved"])))
    assert result["recommendation"] == "APPLY SPECULATIVELY"

def test_listing_gain_setup_is_a_required_scored_factor():
    scores = {k: 4.0 for k in FACTORS}
    scores.pop("listing_gain_setup")
    result = assess_prelisting(PreListingRequest(**payload(scores=scores)))
    assert result["recommendation"] == "INSUFFICIENT EVIDENCE"

def test_business_demand_engine_is_linked_into_prelisting_recommendation():
    from ipo_demand_intelligence import WEIGHTS as DEMAND_WEIGHTS
    demand_factors = list(DEMAND_WEIGHTS)
    demand = {
        "company": "Example IPO Ltd",
        "ipo_stage": "UPCOMING",
        "scores": {k: 4.0 for k in demand_factors},
        "evidence": [
            {"claim": "Issuer RHP business and financial evidence", "source_url": "https://www.nseindia.com/ipo", "source_class": "ISSUER_RHP", "published_at": NOW, "observed_at": NOW, "primary_source": True, "supports": demand_factors},
            {"claim": "Independent credit and market assessment", "source_url": "https://www.crisil.com/ratings", "source_class": "INDEPENDENT_RESEARCH", "published_at": NOW, "observed_at": NOW, "primary_source": False, "supports": demand_factors}
        ],
        "competitor_benchmarks": [
            {"competitor": "Peer A", "competitor_type": "PARTNER_NETWORK", "metric": "HOTEL_STOREFRONTS", "value": 100, "as_of": NOW, "source_url": "https://issuer.example/peer-a", "source_class": "ISSUER_RHP", "metric_definition": "Active partner hotels", "ownership_or_control": "PARTNER_LISTING", "country_or_region": "India"},
            {"competitor": "Peer B", "competitor_type": "PARTNER_NETWORK", "metric": "HOTEL_STOREFRONTS", "value": 120, "as_of": NOW, "source_url": "https://issuer.example/peer-b", "source_class": "ISSUER_RHP", "metric_definition": "Active partner hotels", "ownership_or_control": "PARTNER_LISTING", "country_or_region": "India"}
        ],
        "customer_experience": {"resolution_rate_pct": 95}
    }
    scores = {k: 4.0 for k in FACTORS if k != "demand_and_positioning"}
    result = assess_prelisting(PreListingRequest(**payload(scores=scores, demand_assessment=demand)))
    assert result["evidence_complete"] is True
    assert result["factor_scores"]["demand_and_positioning"] == 4.0
    assert result["linked_business_demand_assessment"]["evidence_complete"] is True
    assert result["recommendation"] == "APPLY"


def test_low_qib_also_downgrades_speculative_base_case_to_avoid():
    scores = {k: 4.0 for k in FACTORS}
    scores["business_quality"] = 3.0
    scores["financial_quality"] = 3.0
    scores["valuation"] = 3.0
    scores["governance"] = 3.0
    scores["issue_structure"] = 3.0
    scores["demand_and_positioning"] = 3.0
    scores["listing_gain_setup"] = 3.0
    subscription = {"stage": "FINAL", "qib_x": 0.3, "nii_x": 1.4, "retail_x": 2.0, "observed_at": NOW, "source_url": "https://www.nseindia.com/ipo"}
    result = assess_prelisting(PreListingRequest(**payload(stage="OPEN_FINAL", scores=scores, subscription=subscription)))
    assert result["recommendation"] == "AVOID"


def test_unresolved_contrary_evidence_caps_speculative_case():
    scores = {k: 3.5 for k in FACTORS}
    result = assess_prelisting(PreListingRequest(**payload(scores=scores, unresolved_contrary_evidence=["Material litigation unresolved"])))
    assert result["recommendation"] in {"APPLY SPECULATIVELY", "WAIT / REASSESS", "AVOID"}


def test_self_diagnostics_exposes_known_capability_gaps():
    from ipo_self_diagnostics import run_diagnostics
    report = run_diagnostics()
    assert report["status"] == "PARTIAL"
    assert any(x["check"] == "source_content_verification" and x["status"] == "GAP" for x in report["checks"])


def test_gmp_positive_is_separate_and_never_upgrades_decision():
    observations = [
        {"source_url":"https://example-one.test/ipo","observed_at":NOW,"premium_inr":50,"issue_price":100},
        {"source_url":"https://example-two.test/ipo","observed_at":NOW,"premium_inr":48,"issue_price":100},
    ]
    result = assess_prelisting(PreListingRequest(**payload(gmp_observations=observations)))
    assert result["gmp_sentiment"]["status"] == "POSITIVE_CONSENSUS"
    assert result["recommendation"] == "APPLY"


def test_negative_gmp_caps_apply_but_does_not_change_fundamental_score():
    observations = [
        {"source_url":"https://example-one.test/ipo","observed_at":NOW,"premium_inr":-8,"issue_price":100},
        {"source_url":"https://example-two.test/ipo","observed_at":NOW,"premium_inr":-10,"issue_price":100},
    ]
    result = assess_prelisting(PreListingRequest(**payload(gmp_observations=observations)))
    assert result["gmp_sentiment"]["status"] == "NEGATIVE_CONSENSUS"
    assert result["recommendation"] == "APPLY SPECULATIVELY"
    assert result["score"] == 80.0


def test_gmp_mirror_hosts_do_not_count_as_independent_sources():
    from ipo_gmp_sentiment import GMPObservation, assess_gmp
    observations = [
        GMPObservation(source_url="https://tracker.test/a", observed_at=NOW, premium_inr=10, issue_price=100),
        GMPObservation(source_url="https://tracker.test/b", observed_at=NOW, premium_inr=11, issue_price=100),
    ]
    result = assess_gmp(observations)
    assert result["source_count"] == 1
    assert result["status"] == "SINGLE_SOURCE_LOW_CONFIDENCE"


def test_gmp_source_disagreement_is_not_hidden():
    observations = [
        {"source_url":"https://example-one.test/ipo","observed_at":NOW,"premium_inr":5,"issue_price":100},
        {"source_url":"https://example-two.test/ipo","observed_at":NOW,"premium_inr":30,"issue_price":100},
    ]
    result = assess_prelisting(PreListingRequest(**payload(gmp_observations=observations)))
    assert result["gmp_sentiment"]["status"] == "SOURCE_DISAGREEMENT"
    assert result["recommendation"] == "APPLY SPECULATIVELY"
