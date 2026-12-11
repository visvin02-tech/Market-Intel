import unittest
import numpy as np
import pandas as pd
from forecast_validation import ValidationRequest,evaluate_walk_forward,_validate_input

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
