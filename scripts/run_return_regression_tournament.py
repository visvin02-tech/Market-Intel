#!/usr/bin/env python3
"""Research-only walk-forward return regression tournament; no production writes."""
from __future__ import annotations
import hashlib, json, os, shutil, sys
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, Ridge, ElasticNet, Lasso, HuberRegressor
from sklearn.ensemble import RandomForestRegressor, ExtraTreesRegressor, HistGradientBoostingRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
ENGINE_SOURCE=Path(os.getenv("FORECAST_ENGINE_SOURCE","/tmp/forecast_engine_src"))
sys.path.insert(0,str(ENGINE_SOURCE))
import forecast_api
from run_historical_model_proof import (REPO_ID,download_dataset,select_frozen_cohort,prepare_prices,
    unadjusted_action_map,action_in_window,ist_stamp,digest_json,REFIT_BLOCK,HOLDOUT_START)
from run_predictive_ablation_experiments import sample_symbols,build_sample_market_features,MARKET_FIELDS,non_overlapping_fold_origins

HORIZONS=(1,5,21)
MODELS=("OLS","RIDGE_1","LASSO","ELASTIC_NET","HUBER","RANDOM_FOREST","EXTRA_TREES","HIST_GRADIENT_BOOSTING")
FEATURE_SETS=("TECHNICAL_ONLY","TECHNICAL_PLUS_SAMPLE_MARKET_CONTEXT")
MIN_TRAIN=625
ALPHA=1.0
L1_RATIO=0.25

def fit_regressor(name, train, features):
    estimators={"OLS":LinearRegression(),"RIDGE_1":Ridge(alpha=ALPHA),
                "LASSO":Lasso(alpha=0.0005,max_iter=10000,random_state=17),
                "ELASTIC_NET":ElasticNet(alpha=0.0005,l1_ratio=L1_RATIO,max_iter=10000,random_state=17),
                "HUBER":HuberRegressor(epsilon=1.35,alpha=0.0001,max_iter=500),
                "RANDOM_FOREST":RandomForestRegressor(n_estimators=120,max_depth=6,min_samples_leaf=10,
                    max_features=0.8,n_jobs=1,random_state=17),
                "EXTRA_TREES":ExtraTreesRegressor(n_estimators=120,max_depth=6,min_samples_leaf=10,
                    max_features=0.8,n_jobs=1,random_state=17),
                "HIST_GRADIENT_BOOSTING":HistGradientBoostingRegressor(max_iter=100,max_leaf_nodes=15,
                    l2_regularization=1.0,learning_rate=0.05,random_state=17)}
    if name not in estimators: raise ValueError("unknown regression model")
    pipe=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),estimators[name])
    pipe.fit(train[features],train.forward_return.astype(float))
    return pipe

def score_regression_rows(rows):
    frame=pd.DataFrame(rows)
    results={}
    keys=[(h,f,m,b) for h in HORIZONS for f in FEATURE_SETS for m in MODELS
          for b in ("ZERO_RETURN","EXPANDING_MEAN","MOMENTUM_20")]
    pvals={}
    for h,fs,model,baseline in keys:
        key=f"{h}:{fs}:{model}:{baseline}"
        g=frame[(frame.horizon.astype(int)==h)&(frame.feature_set==fs)&
                (frame.model==model)&(frame.baseline==baseline)] if not frame.empty else frame
        if g.empty:
            results[key]={"status":"NOT_TESTED_NO_ELIGIBLE_FORECASTS","observations":0}
            pvals[key]=1.0
            continue
        y=g.actual_return.to_numpy(float); pred=g.predicted_return.to_numpy(float)
        base=g.baseline_return.to_numpy(float)
        mae=float(np.mean(np.abs(y-pred))); base_mae=float(np.mean(np.abs(y-base)))
        rmse=float(np.sqrt(np.mean((y-pred)**2))); base_rmse=float(np.sqrt(np.mean((y-base)**2)))
        denom=float(np.sum((y-y.mean())**2))
        r2=float(1-np.sum((y-pred)**2)/denom) if denom>0 else None
        boot=cluster_bootstrap_mae(g.forecast_origin.tolist(),np.abs(y-pred),np.abs(y-base))
        pvals[key]=boot["p_two_sided"]
        results[key]={"status":"SCORED","horizon":h,"feature_set":fs,"model":model,"baseline":baseline,
          "observations":len(g),"symbols":int(g.symbol.nunique()),
          "date_clusters":int(g.forecast_origin.nunique()),"mae":mae,"baseline_mae":base_mae,
          "mae_skill":float(1-mae/base_mae) if base_mae>0 else None,
          "rmse":rmse,"baseline_rmse":base_rmse,
          "rmse_skill":float(1-rmse/base_rmse) if base_rmse>0 else None,"r_squared_oos":r2,
          "direction_accuracy":float(np.mean((pred>0)==(y>0))),
          "spearman_ic":float(pd.Series(pred).corr(pd.Series(y),method="spearman")),
          "date_cluster_bootstrap_mae_difference":boot}
    ordered=sorted(pvals.items(),key=lambda z:z[1]); running=0.0
    for rank,(key,p) in enumerate(ordered):
        running=max(running,min(1.0,(len(ordered)-rank)*p))
        results[key]["holm_adjusted_p"]=running
    return {"status":"EXPLORATORY_REGRESSION_NOT_CONFIRMATORY","metrics":results,
      "predeclared_test_family_size":len(keys),"tested_family_size":len(keys),
      "model_count":len(MODELS),"models_tested":list(MODELS),
      "model_specification":{"OLS":"ordinary least squares","RIDGE_1":f"Ridge alpha={ALPHA}",
        "LASSO":"Lasso alpha=0.0005","ELASTIC_NET":f"ElasticNet alpha=0.0005 l1_ratio={L1_RATIO}",
        "HUBER":"Huber robust regression epsilon=1.35","RANDOM_FOREST":"120 trees, max_depth=6, min_samples_leaf=10",
        "EXTRA_TREES":"120 randomized trees, max_depth=6, min_samples_leaf=10",
        "HIST_GRADIENT_BOOSTING":"100 iterations, 15 leaves, learning_rate=0.05"},
      "limitations":["2022+ inspected sample is exploratory, not an untouched holdout.",
       "TejHQ is private personal research only; exchange rights unconfirmed.",
       "EOD availability at next-session 08:30 IST is assumed, not source-authenticated.",
       "20-stock sample; sample-derived market context is not an official index.",
       "No portfolio simulation, execution costs or prospective confirmation.",
       "No claim of predictive superiority or trading authorization."]}

def cluster_bootstrap_mae(dates, model_loss, base_loss, draws=3000, seed=20261218):
    dates=np.asarray(dates); a=np.asarray(model_loss,float); b=np.asarray(base_loss,float)
    unique=np.unique(dates)
    if len(a)!=len(b) or len(a)!=len(dates) or len(unique)<10:
        return {"status":"INSUFFICIENT_CLUSTERS","clusters":int(len(unique)),"p_two_sided":1.0}
    rng=np.random.default_rng(seed); by_date={d:np.flatnonzero(dates==d) for d in unique}
    diffs=np.empty(draws)
    for j in range(draws):
        chosen=rng.choice(unique,size=len(unique),replace=True)
        idx=np.concatenate([by_date[d] for d in chosen])
        diffs[j]=np.mean(a[idx]-b[idx])
    observed=float(np.mean(a-b))
    p=float((1+np.sum(np.abs(diffs)>=abs(observed)))/(draws+1))
    return {"status":"SCORED","clusters":int(len(unique)),"mean_mae_difference":observed,
      "ci_95":[float(np.quantile(diffs,.025)),float(np.quantile(diffs,.975))],"p_two_sided":p,
      "draws":draws,"seed":seed}

def run_symbol(symbol, raw, actions, source_hash, market_features):
    frame=raw.sort_values("date").reset_index(drop=True).copy()
    inp=pd.DataFrame({"close":frame.model_close.astype(float),"high":frame.model_high.astype(float),
      "low":frame.model_low.astype(float),"volume":frame.volume.astype(float)})
    ff=forecast_api.features(inp); ff["date"]=frame.date
    ff=ff.merge(market_features[market_features.symbol.astype(str)==str(symbol)].drop(columns=["symbol"]),
      on="date",how="left",validate="one_to_one")
    ff["relative_strength_20"]=ff.ret_20-ff.sample_market_ret_20
    feature_sets={"TECHNICAL_ONLY":list(forecast_api.FEATURES),
      "TECHNICAL_PLUS_SAMPLE_MARKET_CONTEXT":list(forecast_api.FEATURES)+MARKET_FIELDS}
    rows=[]; holdout=int(np.searchsorted(frame.date.values,np.datetime64(HOLDOUT_START)))
    for h in HORIZONS:
        ff["forward_return"]=ff.close.shift(-h)/ff.close-1.0
        last=len(frame)-h
        for fold_start in range(holdout,last,REFIT_BLOCK):
            train_end=fold_start-h
            if train_end<=0: continue
            train_all=ff.iloc[:train_end]
            candidates=non_overlapping_fold_origins(fold_start,min(fold_start+REFIT_BLOCK,last),h)
            for fs,features in feature_sets.items():
                train=train_all.dropna(subset=features+["forward_return"])
                if len(train)<MIN_TRAIN: continue
                fitted={m:fit_regressor(m,train,features) for m in MODELS}
                for i in candidates:
                    day=frame.date.iloc[i].date(); target=frame.date.iloc[i+h].date()
                    if action_in_window(actions,symbol,day,target): continue
                    X=ff.iloc[[i]][features]
                    if X.isna().all(axis=None): continue
                    actual=float(frame.model_close.iloc[i+h]/frame.model_close.iloc[i]-1)
                    momentum=float(ff.ret_20.iloc[i])
                    cond=train[train.ret_20>0] if momentum>0 else train[train.ret_20<=0]
                    baselines={"ZERO_RETURN":0.0,"EXPANDING_MEAN":float(train.forward_return.mean()),
                      "MOMENTUM_20":float(cond.forward_return.mean()) if len(cond)>=20 else float(train.forward_return.mean())}
                    for m,est in fitted.items():
                        pred=float(est.predict(X)[0])
                        for b,base in baselines.items():
                            rows.append({"symbol":symbol,"horizon":h,"feature_set":fs,"model":m,"baseline":b,
                              "forecast_origin":ist_stamp(day,15,30),"actual_return":actual,
                              "predicted_return":pred,"baseline_return":base,"source_hash":source_hash,
                              "train_rows":len(train),"point_in_time_verified":False})
    return rows

def main():
    out=Path("artifacts/model-proof-regression"); out.mkdir(parents=True,exist_ok=True)
    cache=Path("artifacts/model-proof-regression-cache"); cache.mkdir(parents=True,exist_ok=True)
    requested=os.getenv("TEJHQ_DATASET_REVISION","").strip()
    from huggingface_hub import HfApi
    info=HfApi().dataset_info(REPO_ID,revision=requested or "main"); revision=info.sha
    if requested and revision.lower()!=requested.lower(): raise RuntimeError("Pinned dataset revision mismatch")
    prices,universe,actions,hashes=download_dataset(revision,cache)
    symbols,cohort_date,_=select_frozen_cohort(universe); sample=sample_symbols(symbols)
    prepared=prepare_prices(prices,sample); action_map=unadjusted_action_map(actions)
    market=build_sample_market_features(prepared,sample)
    manifest={"dataset_id":REPO_ID,"dataset_revision":revision,"file_hashes":hashes,
      "sample_symbols":sample,"cohort_date":cohort_date,"downloaded_at_utc":datetime.now(timezone.utc).isoformat(),
      "raw_market_data_persisted_in_artifact":False}
    source_hash=digest_json(manifest); rows=[]
    for symbol in sample:
        raw=prepared[prepared.symbol.astype(str).eq(symbol)].copy()
        if len(raw)>=1000: rows.extend(run_symbol(symbol,raw,action_map,source_hash,market))
    if not rows: raise RuntimeError("No eligible regression forecasts")
    frame=pd.DataFrame(rows); frame.to_csv(out/"regression_forecasts.csv",index=False)
    score=score_regression_rows(rows); score["manifest"]=manifest; score["manifest_hash"]=digest_json(manifest)
    (out/"regression_scorecard.json").write_text(json.dumps(score,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":score["status"],"rows":len(rows),"groups":len(score["metrics"]),
      "dataset_revision":revision,"manifest_hash":score["manifest_hash"]},sort_keys=True))
    shutil.rmtree(cache,ignore_errors=True)

if __name__=="__main__": main()
