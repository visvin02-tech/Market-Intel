from decision_scenarios import ScenarioRequest, analyze

def payload(**overrides):
    data = {
        "instrument": "Example IPO",
        "instrument_type": "IPO",
        "horizon": "SHORT",
        "horizon_months": 1,
        "capital_inr": 10000,
        "allotment_probability_pct": 40,
        "max_loss_pct": 25,
        "max_loss_probability_pct": 40,
        "minimum_edge_pct": 2,
        "scenarios": [
            {"name":"BEAR","probability_pct":25,"apply_return_pct":-20,"wait_return_pct":-5,"evidence_refs":["source-a"],"explanation":"Downside case"},
            {"name":"BASE","probability_pct":50,"apply_return_pct":12,"wait_return_pct":6,"evidence_refs":["source-b"],"explanation":"Central case"},
            {"name":"BULL","probability_pct":25,"apply_return_pct":35,"wait_return_pct":18,"evidence_refs":["source-c"],"explanation":"Upside case"}
        ],
        "probability_basis":"Comparable IPO cohort and observed demand, dated",
        "evidence_verified":True,
        "evidence_as_of":"2026-12-04T10:00:00+05:30",
        "source_references":["https://source-a.example","https://source-b.example"],
        "critical_gaps":[]
    }
    data.update(overrides)
    return data

def test_probability_weighted_returns_and_allotment_adjustment():
    report = analyze(ScenarioRequest(**payload()))
    assert report["expected_return_pct"]["apply_or_buy"] == 9.75
    assert report["expected_profit_inr"]["apply_or_buy"] == 390.0
    assert report["evidence"]["decision_gate_passed"] is True
    assert report["recommendation"] == "APPLY — CONDITIONAL LISTING TRADE"

def test_missing_verification_shows_scenarios_but_blocks_action():
    report = analyze(ScenarioRequest(**payload(evidence_verified=False)))
    assert report["recommendation"] == "PROVISIONAL ANALYSIS — NO ACTION"
    assert report["scenario_outcomes"]
    assert report["evidence"]["decision_gate_passed"] is False

def test_probabilities_must_total_one_hundred():
    data = payload()
    data["scenarios"][0]["probability_pct"] = 10
    try:
        ScenarioRequest(**data)
    except Exception as exc:
        assert "total 100%" in str(exc)
    else:
        raise AssertionError("Expected probability validation failure")

def test_short_ipo_requires_allotment_probability():
    data = payload(allotment_probability_pct=None)
    try:
        ScenarioRequest(**data)
    except Exception as exc:
        assert "allotment_probability_pct" in str(exc)
    else:
        raise AssertionError("Expected allotment probability validation failure")

def test_wait_recommendation_when_wait_expected_return_is_better():
    data = payload()
    for scenario in data["scenarios"]:
        scenario["wait_return_pct"] = scenario["apply_return_pct"] + 8
    report = analyze(ScenarioRequest(**data))
    assert report["recommendation"] == "WAIT FOR TRIGGER / BETTER ENTRY"
