import numpy as np
import pandas as pd
from scripts.run_return_regression_tournament import (
    fit_regressor, cluster_bootstrap_mae, score_regression_rows
)

def test_regressors_fit_and_predict_finite_values():
    rng=np.random.default_rng(11)
    x=rng.normal(size=800)
    y=0.003+0.012*x+rng.normal(scale=.004,size=800)
    frame=pd.DataFrame({"x":x,"forward_return":y})
    for name in ("OLS","RIDGE_1","LASSO","ELASTIC_NET","HUBER","RANDOM_FOREST","EXTRA_TREES","HIST_GRADIENT_BOOSTING"):
        model=fit_regressor(name,frame,["x"])
        pred=model.predict(frame[["x"]].iloc[:20])
        assert np.isfinite(pred).all()

def test_cluster_bootstrap_detects_better_regression_losses():
    dates=np.repeat(np.arange(30),4)
    base=np.full(len(dates),.02)
    model=np.full(len(dates),.01)
    result=cluster_bootstrap_mae(dates,model,base,draws=500)
    assert result["status"]=="SCORED"
    assert result["mean_mae_difference"]<0
    assert result["ci_95"][1]<0

def test_regression_scorecard_records_oos_metrics():
    rows=[]
    for d in range(30):
        for sym in ("A","B"):
            rows.append({"horizon":1,"feature_set":"TECHNICAL_ONLY","model":"OLS",
              "baseline":"ZERO_RETURN","forecast_origin":f"2025-01-{d+1:02d}",
              "actual_return":.01,"predicted_return":.009,"baseline_return":0.0,"symbol":sym})
    result=score_regression_rows(rows)
    group=result["metrics"]["1:TECHNICAL_ONLY:OLS:ZERO_RETURN"]
    assert group["status"]=="SCORED"
    assert group["mae_skill"]>0
    assert group["r_squared_oos"] is not None
    assert "holm_adjusted_p" in group
