#!/usr/bin/env python3
"""Independent computational audit for predictive ablation outputs; imports no model code."""
from __future__ import annotations
import hashlib, json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT=Path("artifacts/model-proof-ablation")
SCORE=json.loads((ROOT/"ablation_scorecard.json").read_text())
ROWS=pd.read_csv(ROOT/"ablation_forecasts.csv")
ERRORS=[]
RAW_FIELDS={"open","high","low","close","adj_close","model_close","volume","raw_ohlcv"}
REQUIRED={"forecast_id","symbol","horizon","feature_set","variant","benchmark",
          "forecast_origin","feature_cutoff","target_start","target_end",
          "actual_return","probability_up","benchmark_probability_up",
          "source_hash","point_in_time_verified","point_in_time_assumption"}

def ece(p,y,bins=10):
    result=0.0
    for i in range(bins):
        lo=i/bins; hi=(i+1)/bins
        mask=(p>=lo)&((p<hi) if i<bins-1 else (p<=hi))
        if mask.any():
            result += mask.sum()/len(p)*abs(float(p[mask].mean())-float(y[mask].mean()))
    return float(result)

def bootstrap(frame,draws=4000,block=5,seed=20261217):
    dates=frame.forecast_origin.map(lambda x:str(x)[:10]).to_numpy()
    truth=(frame.actual_return.to_numpy(float)>0).astype(float)
    ml=(frame.probability_up.to_numpy(float)-truth)**2
    bl=(frame.benchmark_probability_up.to_numpy(float)-truth)**2
    unique=sorted(set(dates))
    if len(unique)<30:
        return {"status":"LOW_POWER_NOT_PROVEN","date_clusters":len(unique)}
    d=np.asarray([float(np.mean((bl-ml)[dates==day])) for day in unique])
    observed=float(d.mean()); centered=d-observed
    rng=np.random.default_rng(seed); n=len(d); blocks=int(np.ceil(n/block))
    samples=np.empty(draws)
    for j in range(draws):
        starts=rng.integers(0,n,size=blocks)
        idx=np.concatenate([(st+np.arange(block))%n for st in starts])[:n]
        samples[j]=float(centered[idx].mean())
    ci=np.quantile(samples+observed,[.025,.975])
    return {"status":"SCORED","date_clusters":n,"mean_loss_improvement":observed,
            "ci95":[float(ci[0]),float(ci[1])],
            "bootstrap_probability_positive":float(np.mean(samples+observed>0)),
            "p_value_one_sided":float((1+np.sum(samples>=observed))/(draws+1)),
            "approx_two_sided_p":float((1+np.sum(np.abs(samples)>=abs(observed)))/(draws+1)),
            "block_size_dates":block,"draws":draws}

missing=sorted(REQUIRED-set(ROWS.columns))
if missing: ERRORS.append({"error":"MISSING_COLUMNS","columns":missing})
leaked=sorted(RAW_FIELDS.intersection(ROWS.columns))
if leaked: ERRORS.append({"error":"RAW_MARKET_FIELDS_IN_ARTIFACT","columns":leaked})
# A model forecast is intentionally repeated once per paired benchmark row.
# The forecast_id identifies the model prediction, not the benchmark comparison.
# Validate that repeated IDs preserve every forecast-level field and have
# distinct, recognized benchmark labels instead of rejecting the paired layout.
FORECAST_LEVEL_FIELDS = ["symbol", "horizon", "feature_set", "variant",
                        "forecast_origin", "feature_cutoff", "target_start",
                        "target_end", "actual_return", "probability_up", "source_hash"]
for forecast_id, group in ROWS.groupby("forecast_id", dropna=False):
    if any(group[column].nunique(dropna=False) > 1 for column in FORECAST_LEVEL_FIELDS):
        ERRORS.append({"error": "FORECAST_ID_COLLISION", "forecast_id": str(forecast_id)})
        break
    if group.benchmark.duplicated().any() or not set(group.benchmark.astype(str)).issubset(
        {"ZERO_50PCT", "EXPANDING_BASE_RATE", "MOMENTUM_20"}
    ):
        ERRORS.append({"error": "DUPLICATE_OR_UNKNOWN_BENCHMARK_ROW", "forecast_id": str(forecast_id)})
        break
if ROWS.point_in_time_verified.map(lambda x:str(x).lower() in ("true","1")).any():
    ERRORS.append({"error":"UNAUTHENTICATED_EOD_TIMESTAMP_MARKED_VERIFIED"})
if not ROWS.point_in_time_assumption.astype(str).str.contains("no publication timestamp",case=False).all():
    ERRORS.append({"error":"EOD_AVAILABILITY_ASSUMPTION_NOT_DECLARED"})
for c in ("forecast_origin","feature_cutoff","target_start","target_end"):
    ROWS[c+"_ts"]=pd.to_datetime(ROWS[c],utc=True,errors="coerce")
    if ROWS[c+"_ts"].isna().any(): ERRORS.append({"error":"INVALID_TIMESTAMP","column":c})
if not ERRORS:
    if not (ROWS.feature_cutoff_ts<=ROWS.forecast_origin_ts).all(): ERRORS.append({"error":"FEATURE_CUTOFF_AFTER_ORIGIN"})
    if not (ROWS.forecast_origin_ts<ROWS.target_start_ts).all(): ERRORS.append({"error":"ORIGIN_NOT_BEFORE_TARGET"})
    if not (ROWS.target_start_ts<=ROWS.target_end_ts).all(): ERRORS.append({"error":"TARGET_ORDER_INVALID"})
    unique=ROWS.drop_duplicates(["symbol","horizon","feature_set","variant","forecast_origin","target_start","target_end"])
    for _,g in unique.groupby(["symbol","horizon","feature_set","variant"]):
        g=g.sort_values("target_start_ts")
        if len(g)>1 and (g.target_start_ts.iloc[1:].to_numpy()<g.target_end_ts.iloc[:-1].to_numpy()).any():
            ERRORS.append({"error":"OVERLAPPING_TARGET_WINDOWS"})
            break

manifest=SCORE.get("manifest",{})
digest=hashlib.sha256(json.dumps(manifest,sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()
if digest!=SCORE.get("manifest_hash"): ERRORS.append({"error":"MANIFEST_HASH_MISMATCH"})
if set(ROWS.source_hash.astype(str))!={digest}: ERRORS.append({"error":"SOURCE_HASH_MISMATCH"})
if SCORE.get("status")!="EXPLORATORY_ABLATION_NOT_CONFIRMATORY": ERRORS.append({"error":"STATUS_NOT_EXPLORATORY"})
if SCORE.get("predeclared_test_family_size")!=72: ERRORS.append({"error":"PREDECLARED_FAMILY_SIZE_NOT_72"})

pvals={}
recomputed={}
for key,recorded in SCORE.get("metrics",{}).items():
    h,feature_set,variant,benchmark=key.split(":",3)
    g=ROWS[(ROWS.horizon.astype(str)==h)&(ROWS.feature_set==feature_set)&(ROWS.variant==variant)&(ROWS.benchmark==benchmark)]
    if g.empty:
        pvals[key]=1.0
        if recorded.get("status")!="NOT_TESTED_NO_ELIGIBLE_FORECASTS": ERRORS.append({"error":"EMPTY_GROUP_STATUS_MISMATCH","key":key})
        continue
    y=(g.actual_return.to_numpy(float)>0).astype(float)
    p=g.probability_up.to_numpy(float); b=g.benchmark_probability_up.to_numpy(float)
    brier=float(np.mean((p-y)**2)); bb=float(np.mean((b-y)**2)); eps=1e-12
    ll=float(-np.mean(y*np.log(np.clip(p,eps,1))+(1-y)*np.log(np.clip(1-p,eps,1))))
    bll=float(-np.mean(y*np.log(np.clip(b,eps,1))+(1-y)*np.log(np.clip(1-b,eps,1))))
    boot=bootstrap(g)
    values={"observations":len(g),"symbols":g.symbol.nunique(),
            "date_clusters":g.forecast_origin.map(lambda x:str(x)[:10]).nunique(),
            "direction_accuracy":float(np.mean((p>=.5)==(y==1))),
            "brier":brier,"benchmark_brier":bb,
            "brier_skill":float(1-brier/bb) if bb>0 else None,
            "log_loss":ll,"benchmark_log_loss":bll,
            "log_loss_skill":float(1-ll/bll) if bll>0 else None,
            "ece_10_bins":ece(p,y),"date_cluster_bootstrap":boot}
    recomputed[key]=values
    pvals[key]=float(boot.get("approx_two_sided_p",1.0)) if boot.get("status")=="SCORED" else 1.0
    for metric in ("observations","symbols","date_clusters"):
        if int(recorded.get(metric,-1))!=int(values[metric]): ERRORS.append({"error":"COUNT_MISMATCH","key":key,"metric":metric})
    for metric in ("direction_accuracy","brier","benchmark_brier","brier_skill","log_loss","benchmark_log_loss","log_loss_skill","ece_10_bins"):
        if not np.isclose(float(recorded.get(metric,np.nan)),float(values[metric]),rtol=1e-8,atol=1e-10):
            ERRORS.append({"error":"METRIC_MISMATCH","key":key,"metric":metric})
    rb=recorded.get("date_cluster_bootstrap",{})
    if boot.get("status")!=rb.get("status"): ERRORS.append({"error":"BOOTSTRAP_STATUS_MISMATCH","key":key})
    if boot.get("status")=="SCORED":
        for metric in ("date_clusters","mean_loss_improvement","bootstrap_probability_positive","p_value_one_sided","approx_two_sided_p","block_size_dates","draws"):
            # The scorer serializes the independent core's cluster count as
            # n_date_clusters; this auditor uses the clearer date_clusters name.
            recorded_value = rb.get("n_date_clusters", rb.get("date_clusters", np.nan)) if metric == "date_clusters" else rb.get(metric, np.nan)
            if not np.isclose(float(recorded_value),float(boot.get(metric,np.nan)),rtol=1e-8,atol=1e-10):
                ERRORS.append({"error":"BOOTSTRAP_MISMATCH","key":key,"metric":metric})
        if not np.allclose(rb.get("ci95",[]),boot.get("ci95",[]),rtol=1e-8,atol=1e-10):
            ERRORS.append({"error":"BOOTSTRAP_CI_MISMATCH","key":key})

ordered=sorted(pvals.items(),key=lambda x:x[1]); running=0.0; holm={}
for rank,(key,p) in enumerate(ordered):
    running=max(running,min(1.0,(len(ordered)-rank)*p)); holm[key]=running
    if key in SCORE.get("metrics",{}) and not np.isclose(float(SCORE["metrics"][key].get("holm_adjusted_p",np.nan)),running,rtol=1e-8,atol=1e-10):
        ERRORS.append({"error":"HOLM_MISMATCH","key":key})

result={"status":"PASS_MECHANICAL_REPRODUCIBILITY" if not ERRORS else "FAIL",
        "audit_type":"INDEPENDENT_ABLATION_RECOMPUTATION",
        "rows_checked":int(len(ROWS)),"groups_recomputed":len(recomputed),
        "predeclared_family_size":len(pvals),"manifest_hash":digest,
        "errors":ERRORS,"not_a_predictive_edge_certificate":True,
        "external_human_review":"NOT_PERFORMED"}
(ROOT/"independent_ablation_audit.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
print(json.dumps({"status":result["status"],"rows_checked":result["rows_checked"],
                  "groups_recomputed":result["groups_recomputed"],"error_count":len(ERRORS)},sort_keys=True))
if ERRORS: raise SystemExit(1)
