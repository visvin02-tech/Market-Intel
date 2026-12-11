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

def full_context():
    now = datetime.now(timezone.utc).isoformat()
    return {
        "competitor_benchmarks": [
            {"competitor":"Peer A","competitor_type":"PARTNER_NETWORK","metric":"HOTEL_STOREFRONTS",
             "value":1000,"as_of":now,"source_url":"https://peer-a.example/data",
             "source_class":"INDEPENDENT_RESEARCH","metric_definition":"Partner hotel storefronts in India",
             "ownership_or_control":"FRANCHISED","country_or_region":"India"},
            {"competitor":"Peer B","competitor_type":"PARTNER_NETWORK","metric":"HOTEL_STOREFRONTS",
             "value":800,"as_of":now,"source_url":"https://peer-b.example/data",
             "source_class":"INDEPENDENT_RESEARCH","metric_definition":"Partner hotel storefronts in India",
             "ownership_or_control":"FRANCHISED","country_or_region":"India"}
        ],
        "customer_experience": {
            "complaint_counts":{"FY25":100,"FY26":80},
            "complaint_denominators":{"FY25":100000,"FY26":120000},
            "resolution_rate_pct":99.0
        }
    }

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
        scores=all_scores(), evidence=evidence(), **full_context(),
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
        scores=all_scores(), evidence=evidence(), **full_context())
    result = assess(req)
    assert result["evidence_linkage_pct"] == 100
    assert result["evidence_complete"] is True

def test_demand_routes_are_mounted_in_fastapi():
    from main import app
    paths = set(app.openapi()["paths"])
    assert "/api/ipo/demand-health" in paths
    assert "/api/ipo/demand-assessment" in paths

def test_complaint_yoy_and_consumer_testimony_are_reported_separately():
    now = datetime.now(timezone.utc).isoformat()
    req = IpoDemandRequest(company="Example Ltd", ipo_stage="OPEN",
        scores=all_scores(), evidence=evidence(),
        customer_experience={
            "complaint_counts": {"FY24": 100, "FY25": 70, "FY26": 60},
            "resolution_rate_pct": 99.3,
            "consumer_testimonies": [{
                "platform": "CONSUMER_COMMISSION",
                "source_url": "https://consumer.example/order",
                "published_at": now,
                "issue_tags": ["DENIED_CHECKIN", "EXTRA_CHARGES"],
                "sentiment": "NEGATIVE",
                "verification": "CONSUMER_COMMISSION_FINDING"
            }]
        })
    result = assess(req)
    assert result["customer_experience"]["complaint_trends_pct"]["FY24_to_FY25_pct"] == -30.0
    assert result["customer_experience"]["complaint_trends_pct"]["FY25_to_FY26_pct"] == round((60/70-1)*100, 2)
    assert result["customer_experience"]["testimony_summary"]["negative"] == 1
    assert result["customer_experience"]["testimony_summary"]["issue_tag_counts"]["DENIED_CHECKIN"] == 1

def test_distribution_comparison_flags_different_control_models():
    now = datetime.now(timezone.utc).isoformat()
    req = IpoDemandRequest(company="Example Ltd", ipo_stage="OPEN",
        scores=all_scores(), evidence=evidence(),
        competitor_benchmarks=[
            {"competitor":"OYO","competitor_type":"PARTNER_NETWORK","metric":"HOTEL_STOREFRONTS",
             "value":16000,"as_of":now,"source_url":"https://issuer.example/oyo",
             "source_class":"ISSUER_RHP","metric_definition":"Hotel storefronts","ownership_or_control":"FRANCHISED"},
            {"competitor":"IHCL","competitor_type":"OWNED_OR_MANAGED_CHAIN","metric":"HOTEL_STOREFRONTS",
             "value":360,"as_of":now,"source_url":"https://peer.example/ihcl",
             "source_class":"INDEPENDENT_RESEARCH","metric_definition":"Hotel storefronts","ownership_or_control":"OWNED"}
        ])
    result = assess(req)
    comp = result["competitive_ecosystem"]["benchmarks_by_metric"]["HOTEL_STOREFRONTS"]
    assert comp["strictly_comparable"] is False
    assert "normalise" in comp["warning"]

def test_complaint_rates_are_normalized_by_period_denominator():
    req = IpoDemandRequest(company="Example Ltd", ipo_stage="OPEN",
        scores={"end_customer_demand": 4.0}, evidence=evidence(),
        customer_experience={
            "complaint_counts":{"FY25":100,"FY26":80},
            "complaint_denominators":{"FY25":100000,"FY26":120000}
        })
    result = assess(req)
    rates = result["customer_experience"]["complaints_per_1000_bookings_or_room_nights"]
    assert rates["FY25"] == 1.0
    assert round(rates["FY26"], 4) == 0.6667

def test_partner_allegations_are_separated_from_customer_testimony():
    now = datetime.now(timezone.utc).isoformat()
    req = IpoDemandRequest(company="Example Ltd", ipo_stage="OPEN",
        scores={"end_customer_demand": 4.0}, evidence=evidence(),
        customer_experience={
            "hotel_partner_testimonies":[{
                "source_url":"https://association.example/letter",
                "published_at":now,"source_type":"HOTEL_ASSOCIATION",
                "issue_tags":["UNSETTLED_DUES","COMMISSION_DISPUTE"],
                "status":"ALLEGATION"
            }]
        })
    result = assess(req)
    assert result["customer_experience"]["testimony_summary"]["hotel_partner_testimony_count"] == 1
    assert result["customer_experience"]["testimony_summary"]["partner_allegation_warning"]
