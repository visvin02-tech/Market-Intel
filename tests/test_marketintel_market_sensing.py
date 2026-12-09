import unittest
from datetime import datetime,timezone
from marketintel_market_sensing import Evidence,EvidenceReq,evidence_check,Validation,validate,Case,Decision,decide,Exposure,exposure,Sector,sector,Portfolio,portfolio
def now():return datetime.now(timezone.utc).isoformat()
class SensingTests(unittest.TestCase):
 def ev(self,v,origin,primary=False):
  return Evidence(metric="price",value=v,source=origin,origin_group=origin,source_type="EXCHANGE" if primary else "PROVIDER",observed_at=now(),authority=1 if primary else 2,confidence=.95,primary=primary)
 def test_verified_evidence(self):
  r=EvidenceReq(evidence=[self.ev(100,"exchange",True),self.ev(100.1,"provider")],max_age_minutes=60);self.assertEqual(evidence_check(r)["status"],"PASS")
 def test_conflicting_evidence_fails(self):
  r=EvidenceReq(evidence=[self.ev(100,"exchange",True),self.ev(120,"provider")],max_age_minutes=60);self.assertEqual(evidence_check(r)["status"],"FAIL_CLOSED")
 def test_short_validation_fails(self):
  x=Validation(name="m",version="1",oos_n=20,walk_forward=True,leakage_ok=True,costs_included=True,model_brier=.1,baseline_brier=.2,net_return_pct=4,max_drawdown_pct=10,window="test");self.assertEqual(validate(x)["status"],"NOT_VALIDATED")
 def test_decision_fail_closed(self):
  d=Decision(symbol="X",horizon="SHORT",cases=[Case(case="BEAR",probability_pct=20,return_pct=-8),Case(case="BASE",probability_pct=60,return_pct=2),Case(case="BULL",probability_pct=20,return_pct=10)],evidence="PASS",model="NOT_VALIDATED",portfolio="PASS");self.assertEqual(decide(d)["decision"],"NO_TRADE")
 def test_fx_and_input_sensitivity(self):
  x=Exposure(company="A",input_cost_share_pct=40,commodity_shock_pct=10,pass_through_pct=50,net_unhedged_fx_cost_share_pct=20,fx_shock_pct=5,evidence="PASS");r=exposure(x);self.assertAlmostEqual(r["commodity_margin_impact_pp"],2);self.assertAlmostEqual(r["fx_margin_impact_pp"],1)
 def test_missing_correlations_block(self):
  p=Portfolio(positions=[{"symbol":"A","market_value_inr":50000,"sector":"IT","annual_volatility_pct":20},{"symbol":"B","market_value_inr":50000,"sector":"IT","annual_volatility_pct":25}],evidence="PASS");self.assertEqual(portfolio(p)["status"],"FAIL_CLOSED")
if __name__=="__main__":unittest.main()
