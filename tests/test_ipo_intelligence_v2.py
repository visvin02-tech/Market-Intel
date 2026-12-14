from datetime import datetime, timezone, timedelta, timedelta
import pytest
from ipo_intelligence_v2 import GmpObservation, GmpRequest, Scenario, ScenarioRequest, gmp_sentiment, scenario_economics, calibration_metrics, IssueTerms

def test_gmp_is_sentiment_only_and_rights_gated():
    now=datetime.now(timezone.utc)
    req=GmpRequest(company="Demo",observations=[
      GmpObservation(source_name="A",source_url="https://a.example/gmp",observed_at=now,gmp_inr=50,issue_price=100,rights_status="PUBLIC_PERMITTED"),
      GmpObservation(source_name="B",source_url="https://b.example/gmp",observed_at=now,gmp_inr=60,issue_price=100,rights_status="LICENSED"),
      GmpObservation(source_name="C",source_url="https://c.example/gmp",observed_at=now,gmp_inr=90,issue_price=100,rights_status="UNKNOWN")])
    out=gmp_sentiment(req)
    assert out["median_gmp_inr"]==55
    assert out["sentiment_only"] is True
    assert "guaranteed" in out["decision_use"]

def test_scenario_economics_separates_allotment_probability():
    req=ScenarioRequest(company="Demo",issue_price=100,lot_size=10,capital_inr=2000,allotment_probability=.5,
      scenarios=[Scenario(name="bear",listing_price=80,probability=.4),Scenario(name="bull",listing_price=130,probability=.6)])
    out=scenario_economics(req)
    assert out["conditional_expected_pnl_inr"]==100
    assert out["expected_pnl_inr"]==50
    assert out["probabilities_are_user_supplied"] is True

def test_scenario_probabilities_must_sum_to_one():
    with pytest.raises(ValueError):
      ScenarioRequest(company="Demo",issue_price=100,lot_size=10,capital_inr=2000,
      scenarios=[Scenario(name="a",listing_price=90,probability=.2),Scenario(name="b",listing_price=120,probability=.2)])

def test_issue_fresh_issue_and_ofs_cannot_exceed_size():
    with pytest.raises(ValueError):
      IssueTerms(price_low=10,price_high=12,lot_size=10,fresh_issue_cr=80,ofs_cr=40,issue_size_cr=100)

def test_calibration_metrics_known_case():
    out=calibration_metrics([{"probability":.9,"outcome":1},{"probability":.1,"outcome":0}])
    assert out["brier_score"]==pytest.approx(.01)

def test_financial_metrics_calculate_cash_conversion_and_peer_multiples():
    from ipo_intelligence_v2 import financial_and_valuation_metrics
    out=financial_and_valuation_metrics({
      "company":"Demo","post_issue_market_cap_cr":1000,"enterprise_value_cr":1100,
      "issue_terms":{"price_low":90,"price_high":100,"lot_size":10,"fresh_issue_cr":60,"ofs_cr":40,"issue_size_cr":100},
      "financials":[
       {"period":"FY25","revenue_inr_cr":100,"ebitda_inr_cr":10,"pat_inr_cr":4,"cfo_inr_cr":5,"capex_inr_cr":2,"net_debt_inr_cr":20,"audited":True},
       {"period":"FY26","revenue_inr_cr":150,"ebitda_inr_cr":18,"pat_inr_cr":6,"cfo_inr_cr":9,"capex_inr_cr":3,"net_debt_inr_cr":15,"audited":True}],
      "peers":[{"name":"Peer 1","ev_sales":6,"ev_ebitda":40,"as_of":datetime.now(timezone.utc),"source_url":"https://peer.example/filing"}]})
    assert out["revenue_growth_pct"]==50
    assert out["cfo_to_pat"]==1.5
    assert out["free_cash_flow_inr_cr"]==6
    assert out["enterprise_value_to_sales"]==pytest.approx(7.33)
    assert out["ofs_pct"]==40

def test_walk_forward_rejects_time_leakage():
    from ipo_intelligence_v2 import walk_forward_validation
    now=datetime.now(timezone.utc)
    rows=[{"probability":.7,"outcome":1,"decision_at":(now-timedelta(days=4)).isoformat(),
           "outcome_at":(now-timedelta(days=1)).isoformat(),"model_version":"v1"} for _ in range(30)]
    with pytest.raises(Exception):
      walk_forward_validation({"observations":rows,"train_end":(now-timedelta(days=4)).isoformat(),
       "test_start":(now-timedelta(days=3)).isoformat(),"model_version":"v1"})

def test_walk_forward_needs_minimum_sample():
    from ipo_intelligence_v2 import walk_forward_validation
    out=walk_forward_validation({"observations":[]})
    assert out["status"]=="INSUFFICIENT_SAMPLE"
