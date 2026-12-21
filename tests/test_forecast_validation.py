import unittest
from unittest.mock import patch
import forecast_api
import numpy as np
import pandas as pd
from forecast_validation import ValidationRequest,evaluate_walk_forward,_validate_input,_features,_attach_factors,_fit_calibrated_classifier

def make_bars(n=900,seed=21):
    rng=np.random.default_rng(seed); shock=rng.normal(.0004,.012,n); ret=np.zeros(n)
    for i in range(1,n): ret[i]=.18*ret[i-1]+shock[i]
    close=100*np.exp(np.cumsum(ret)); dates=pd.date_range("2020-01-01",periods=n,freq="B",tz="UTC"); out=[]
    for i in range(n):
        spread=close[i]*.006
        out.append({"timestamp":dates[i].isoformat(),"close":float(close[i]),"high":float(close[i]+spread),"low":float(close[i]-spread),"volume":float(100000+rng.integers(0,30000))})
    return out
class Tests(unittest.TestCase):
    def test_walk_forward_metrics_and_live_gate(self):
        r=evaluate_walk_forward(ValidationRequest(bars=make_bars(),data_source="synthetic-unit-test"))
        self.assertEqual(r["status"],"EVALUATED"); self.assertEqual(r["observations"]["folds"],4)
        self.assertIn("roc_auc",r["classification_metrics"]); self.assertIn("mae",r["return_regression_metrics"])
        self.assertFalse(r["eligible_for_live_trading"])
    def test_fold_local_platt_calibration_uses_chronological_holdout(self):
        bars=make_bars(900)
        frame=_features(_validate_input(bars))
        frame["target_up"]=(frame.close.shift(-5)/frame.close-1>0).astype(int)
        train=frame.iloc[:-5].dropna(subset=["ret_1","ret_5","ret_20","ma_20_gap","ma_50_gap","rsi_14","volatility_20","volume_z_20","atr_proxy","target_up"])
        test=train.tail(20)
        probs,info=_fit_calibrated_classifier(train.iloc[:-20],test,
            ["ret_1","ret_5","ret_20","ma_20_gap","ma_50_gap","rsi_14","volatility_20","volume_z_20","atr_proxy"])
        self.assertEqual(info["method"],"chronological_holdout_platt")
        self.assertGreaterEqual(info["calibration_n"],30)
        self.assertTrue(np.isfinite(probs).all())
        self.assertTrue(((probs>=0)&(probs<=1)).all())

    def test_point_in_time_factor_join_never_uses_future_publication(self):
        bars=make_bars(40)
        frame=_features(_validate_input(bars))
        factor=[{"available_at":bars[15]["timestamp"],"benchmark_return":0.012}]
        joined,used=_attach_factors(frame,factor)
        self.assertIn("benchmark_return",used)
        self.assertTrue(pd.isna(joined.loc[14,"benchmark_return"]))
        self.assertAlmostEqual(joined.loc[15,"benchmark_return"],0.012)
        self.assertAlmostEqual(joined.loc[25,"benchmark_return"],0.012)
    def test_factor_features_enter_walk_forward_model(self):
        bars=make_bars()
        factors=[{"available_at":b["timestamp"],"benchmark_return":0.001*np.sin(i/10),"sector_return":0.001*np.cos(i/9)} for i,b in enumerate(bars)]
        result=evaluate_walk_forward(ValidationRequest(bars=bars,factor_rows=factors,data_source="synthetic-unit-test"))
        self.assertIn("benchmark_return",result["design"]["features"])
        self.assertIn("sector_return",result["design"]["point_in_time_factor_features"])

    def test_technical_forecast_abstains_when_oos_gate_fails(self):
        req=forecast_api.TechnicalRequest(bars=make_bars(700),horizon_bars=5)
        failed={"validation_decision":"FAIL_OR_INCONCLUSIVE",
                "classification_metrics":{"roc_auc":0.49,"brier":0.26,"brier_skill":-0.04},
                "return_regression_metrics":{"skill_vs_zero":-0.02},
                "strategy_diagnostic":{"compounded_strategy_return":-0.03,"compounded_buy_hold_same_origins":0.02}}
        with patch.object(forecast_api,"evaluate_walk_forward",return_value=failed):
            result=forecast_api.technical(req)
        self.assertEqual(result["status"],"ABSTAIN")
        self.assertEqual(result["action"],"NO_TRADE")
        self.assertNotIn("probability_up",result)
    def test_unsorted(self):
        b=make_bars(30); b[0],b[1]=b[1],b[0]
        with self.assertRaises(ValueError): _validate_input(b)
    def test_duplicate(self):
        b=make_bars(30); b[1]["timestamp"]=b[0]["timestamp"]
        with self.assertRaises(ValueError): _validate_input(b)
    def test_bad_ohlc(self):
        b=make_bars(30); b[5]["high"]=b[5]["close"]-1
        with self.assertRaises(ValueError): _validate_input(b)
    def test_insufficient_history(self):
        with self.assertRaises(ValueError): evaluate_walk_forward(ValidationRequest(bars=make_bars(625),data_source="synthetic-unit-test",test_size=81))
if __name__=="__main__": unittest.main()
