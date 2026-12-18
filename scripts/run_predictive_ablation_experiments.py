#!/usr/bin/env python3
"""Research-only point-in-time model ablations on a deterministic 20-stock sample.

Uses the same pinned TejHQ personal-research dataset and deployed technical features.
No raw market data is published. This is exploratory, not a confirmatory holdout.
"""
from __future__ import annotations
import hashlib, json, os, sys
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
ENGINE_SOURCE = Path(os.getenv("FORECAST_ENGINE_SOURCE", "/tmp/forecast_engine_src"))
sys.path.insert(0, str(ENGINE_SOURCE))
import forecast_api
from run_historical_model_proof import (
    REPO_ID, CARD_URL, TERMS_URL, EXCHANGE_TERMS_STATUS, TZ, REFIT_BLOCK,
    HOLDOUT_START, DEVELOPMENT_START, download_dataset, select_frozen_cohort,
    prepare_prices, unadjusted_action_map, action_in_window, ist_stamp,
    digest_json, date_cluster_block_bootstrap_core,
)

HORIZONS = (1, 5, 21)
VARIANTS = ("LOGIT_BALANCED", "LOGIT_UNWEIGHTED", "PLATT_BALANCED", "PLATT_UNWEIGHTED")
BENCHMARKS = ("ZERO_50PCT", "EXPANDING_BASE_RATE", "MOMENTUM_20")
FEATURE_SETS = ("TECHNICAL_ONLY", "TECHNICAL_PLUS_SAMPLE_MARKET_CONTEXT")
MARKET_FIELDS = ["sample_market_ret_1", "sample_market_breadth", "sample_market_dispersion", "sample_market_ret_20", "relative_strength_20"]
SAMPLE_SIZE = 20
MIN_TRAIN = 625
CALIBRATION_FRACTION = 0.20
FAMILY_SIZE = len(HORIZONS) * len(FEATURE_SETS) * len(VARIANTS) * len(BENCHMARKS)


def non_overlapping_fold_origins(fold_start: int, fold_end: int, horizon: int) -> range:
    """Return globally horizon-aligned origins so windows cannot overlap across refit folds."""
    if horizon <= 0 or fold_end < fold_start:
        raise ValueError("invalid fold bounds or horizon")
    first = fold_start + ((-fold_start) % horizon)
    return range(first, fold_end, horizon)


def fit_variant_models(train: pd.DataFrame, features: list[str]):
    """Fit raw classifiers on an earlier training slice; fit Platt maps on a later calibration slice."""
    cut = int(len(train) * (1.0 - CALIBRATION_FRACTION))
    fit, calibration = train.iloc[:cut], train.iloc[cut:]
    if len(fit) < 300 or len(calibration) < 50 or fit.target_up.nunique() < 2 or calibration.target_up.nunique() < 2:
        return None
    models, calibrators = {}, {}
    for name, weight in (("LOGIT_BALANCED", "balanced"), ("LOGIT_UNWEIGHTED", None)):
        model = make_pipeline(
            SimpleImputer(strategy="median"), StandardScaler(),
            LogisticRegression(max_iter=2000, class_weight=weight, random_state=17),
        )
        model.fit(fit[features], fit.target_up)
        models[name] = model
        pcal = model.predict_proba(calibration[features])[:, list(model.classes_).index(1)]
        logits = np.log(np.clip(pcal, 1e-6, 1-1e-6) / np.clip(1-pcal, 1e-6, 1))
        if len(np.unique(calibration.target_up)) == 2:
            calibrator = LogisticRegression(C=1e6, solver="lbfgs", max_iter=1000)
            calibrator.fit(logits.reshape(-1, 1), calibration.target_up)
            calibrators[name] = calibrator
    return models, calibrators


def calibrated_probability(model, calibrator, X):
    raw = model.predict_proba(X)[:, list(model.classes_).index(1)]
    logits = np.log(np.clip(raw, 1e-6, 1-1e-6) / np.clip(1-raw, 1e-6, 1))
    return calibrator.predict_proba(logits.reshape(-1, 1))[:, list(calibrator.classes_).index(1)]


def sample_symbols(symbols):
    ordered = sorted(set(map(str, symbols)))
    if len(ordered) <= SAMPLE_SIZE:
        return ordered
    rng = np.random.default_rng(20261217)
    return sorted(rng.choice(ordered, size=SAMPLE_SIZE, replace=False).tolist())


def build_sample_market_features(prepared: pd.DataFrame, symbols: list[str]):
    """Build leave-one-stock-out breadth/market context from the frozen sample."""
    panel=prepared[prepared.symbol.astype(str).isin(symbols)].copy()
    panel=panel.sort_values(["symbol","date"])
    panel["daily_return"]=panel.groupby("symbol").model_close.pct_change()
    outputs=[]
    for symbol in sorted(set(map(str,symbols))):
        peers=panel[panel.symbol.astype(str)!=symbol]
        daily=peers.groupby("date").daily_return.agg(
            sample_market_ret_1="mean",
            sample_market_breadth=lambda x: float((x.dropna()>0).mean()) if x.notna().any() else np.nan,
            sample_market_dispersion="std",
            sample_market_coverage="count",
        ).reset_index()
        daily["sample_market_ret_20"]=(1+daily.sample_market_ret_1).rolling(20,min_periods=20).apply(np.prod,raw=True)-1
        daily["sample_market_coverage"]=daily.sample_market_coverage.astype(int)
        daily["symbol"]=symbol
        outputs.append(daily)
    return pd.concat(outputs,ignore_index=True) if outputs else pd.DataFrame()


def run_symbol(symbol, raw, action_map, source_hash, market_features):
    frame=raw.sort_values("date").reset_index(drop=True).copy()
    model_input=pd.DataFrame({
        "close":frame.model_close.astype(float),"high":frame.model_high.astype(float),
        "low":frame.model_low.astype(float),"volume":frame.volume.astype(float),
    })
    ff=forecast_api.features(model_input)
    ff["date"]=frame.date
    ff=ff.merge(market_features[market_features.symbol.astype(str)==str(symbol)].drop(columns=["symbol"]),on="date",how="left",validate="one_to_one")
    ff["relative_strength_20"]=ff.ret_20-ff.sample_market_ret_20
    feature_sets={
        "TECHNICAL_ONLY":list(forecast_api.FEATURES),
        "TECHNICAL_PLUS_SAMPLE_MARKET_CONTEXT":list(forecast_api.FEATURES)+MARKET_FIELDS,
    }
    rows=[]
    holdout_start=int(np.searchsorted(frame.date.values,np.datetime64(HOLDOUT_START)))
    for horizon in HORIZONS:
        ff["forward_return"]=ff.close.shift(-horizon)/ff.close-1.0
        ff["target_up"]=(ff.forward_return>0).astype(int)
        last_valid=len(frame)-horizon
        for fold_start in range(holdout_start,last_valid,REFIT_BLOCK):
            train_end=fold_start-horizon
            if train_end<=0:
                continue
            training_frame=ff.iloc[:train_end]
            fitted_by_set={}
            for feature_set,features in feature_sets.items():
                train=training_frame.dropna(subset=features+["forward_return","target_up"])
                if len(train)<MIN_TRAIN or train.target_up.nunique()<2:
                    continue
                fitted=fit_variant_models(train,features)
                if fitted is not None:
                    fitted_by_set[feature_set]=(train,features,*fitted)
            if not fitted_by_set:
                continue
            candidates=non_overlapping_fold_origins(fold_start,min(fold_start+REFIT_BLOCK,last_valid),horizon)
            for i in candidates:
                origin_day=frame.date.iloc[i].date()
                target_day=frame.date.iloc[i+horizon].date()
                if action_in_window(action_map,symbol,origin_day,target_day):
                    continue
                actual=float(frame.model_close.iloc[i+horizon]/frame.model_close.iloc[i]-1)
                if not np.isfinite(actual):
                    continue
                momentum_up=float(ff.ret_20.iloc[i])>0
                origin_ts=ist_stamp(frame.date.iloc[i+1].date(),8,30)
                feature_cutoff=ist_stamp(origin_day,15,30)
                target_start=ist_stamp(frame.date.iloc[i+1].date(),9,15)
                target_end=ist_stamp(target_day,15,30)
                for feature_set,(train,features,models,calibrators) in fitted_by_set.items():
                    X=ff.iloc[[i]][features]
                    if X.isna().all(axis=None):
                        continue
                    base=float(train.target_up.mean())
                    cond=train[train.ret_20>0] if momentum_up else train[train.ret_20<=0]
                    momentum_prob=float(cond.target_up.mean()) if len(cond)>=20 else base
                    for benchmark,base_prob in (("ZERO_50PCT",.5),("EXPANDING_BASE_RATE",base),("MOMENTUM_20",momentum_prob)):
                        for variant in VARIANTS:
                            model_key="LOGIT_BALANCED" if variant.endswith("BALANCED") else "LOGIT_UNWEIGHTED"
                            model=models[model_key]
                            if variant.startswith("PLATT_"):
                                calibrator=calibrators.get(model_key)
                                if calibrator is None:
                                    continue
                                prob=float(calibrated_probability(model,calibrator,X)[0])
                            else:
                                prob=float(model.predict_proba(X)[:,list(model.classes_).index(1)][0])
                            rows.append({
                                "forecast_id":digest_json({"symbol":symbol,"horizon":horizon,"origin":origin_ts,"feature_set":feature_set,"variant":variant,"benchmark":benchmark}),
                                "symbol":symbol,"horizon":str(horizon),"feature_set":feature_set,
                                "variant":variant,"benchmark":benchmark,"forecast_origin":origin_ts,
                                "feature_cutoff":feature_cutoff,"target_start":target_start,"target_end":target_end,
                                "actual_return":actual,"probability_up":prob,"benchmark_probability_up":base_prob,
                                "source_hash":source_hash,"train_rows":int(len(train)),
                                "fit_rows":int(len(train)*(1-CALIBRATION_FRACTION)),
                                "calibration_rows":int(len(train)-int(len(train)*(1-CALIBRATION_FRACTION))),
                                "point_in_time_verified":False,
                                "point_in_time_assumption":"EOD close treated as available next session 08:30 IST; source row has no publication timestamp",
                                "universe_frozen":True,
                            })
    return rows


def expected_calibration_error(probabilities, outcomes, bins=10):
    """Weighted equal-width ECE; empty bins contribute zero."""
    p=np.asarray(probabilities,dtype=float)
    y=np.asarray(outcomes,dtype=float)
    if len(p)!=len(y) or len(p)==0 or not np.isfinite(p).all() or not np.isfinite(y).all():
        raise ValueError("ECE requires equal-length, non-empty finite arrays")
    if ((p<0)|(p>1)).any() or ((y<0)|(y>1)).any():
        raise ValueError("ECE inputs must be probabilities/outcomes in [0,1]")
    total=len(p); error=0.0
    for i in range(bins):
        lo=i/bins; hi=(i+1)/bins
        mask=(p>=lo)&((p<hi) if i<bins-1 else (p<=hi))
        if mask.any():
            error += mask.sum()/total * abs(float(p[mask].mean())-float(y[mask].mean()))
    return float(error)


def score_experiments(rows):
    frame = pd.DataFrame(rows)
    score, pvals = {}, {}
    expected_keys = [
        (str(h), feature_set, variant, benchmark)
        for h in HORIZONS for feature_set in FEATURE_SETS for variant in VARIANTS for benchmark in BENCHMARKS
    ]
    for horizon, feature_set, variant, benchmark in expected_keys:
        key=f"{horizon}:{feature_set}:{variant}:{benchmark}"
        group=frame[(frame.horizon.astype(str)==horizon)
                    &(frame.feature_set==feature_set)&(frame.variant==variant)&(frame.benchmark==benchmark)] if not frame.empty else frame
        if group.empty:
            score[key]={"status":"NOT_TESTED_NO_ELIGIBLE_FORECASTS",
                        "horizon":int(horizon),"feature_set":feature_set,"variant":variant,"benchmark":benchmark,
                        "observations":0,"date_clusters":0,
                        "statistical_power":"NOT_ESTABLISHED"}
            pvals[key]=1.0
            continue
        truth=(group.actual_return.to_numpy(float)>0).astype(float)
        prob=group.probability_up.to_numpy(float)
        base=group.benchmark_probability_up.to_numpy(float)
        brier=float(np.mean((prob-truth)**2))
        base_brier=float(np.mean((base-truth)**2))
        eps=1e-12
        ll=float(-np.mean(truth*np.log(np.clip(prob,eps,1))+(1-truth)*np.log(np.clip(1-prob,eps,1))))
        base_ll=float(-np.mean(truth*np.log(np.clip(base,eps,1))+(1-truth)*np.log(np.clip(1-base,eps,1))))
        boot=date_cluster_block_bootstrap_core(
            group.forecast_origin.map(lambda x:str(x)[:10]).tolist(),
            (prob-truth)**2,(base-truth)**2,block_size=5,draws=4000,seed=20261217
        )
        pvals[key]=float(boot.get("approx_two_sided_p",1.0)) if boot.get("status")=="SCORED" else 1.0
        score[key]={
            "status":"SCORED","horizon":int(horizon),"feature_set":feature_set,"variant":variant,"benchmark":benchmark,
            "observations":int(len(group)),"symbols":int(group.symbol.nunique()),
            "date_clusters":int(group.forecast_origin.map(lambda x:str(x)[:10]).nunique()),
            "direction_accuracy":float(np.mean((prob>=.5)==(truth==1))),
            "brier":brier,"benchmark_brier":base_brier,
            "brier_skill":float(1-brier/base_brier) if base_brier>0 else None,
            "log_loss":ll,"benchmark_log_loss":base_ll,
            "log_loss_skill":float(1-ll/base_ll) if base_ll>0 else None,
            "ece_10_bins":expected_calibration_error(prob,truth,10),
            "date_cluster_bootstrap":boot,
            "statistical_power":"NOT_ESTABLISHED_BY_ABLATION_SAMPLE",
        }
    ordered=sorted(pvals.items(),key=lambda x:x[1])
    running=0.0
    for rank,(key,p) in enumerate(ordered):
        running=max(running,min(1.0,(len(ordered)-rank)*p))
        score[key]["holm_adjusted_p"]=running
    return {
        "status":"EXPLORATORY_ABLATION_NOT_CONFIRMATORY",
        "dataset":"TejHQ Indian markets; private personal research only",
        "sample_size_stocks":int(frame.symbol.nunique()) if not frame.empty else 0,
        "horizons":list(HORIZONS),"feature_sets":list(FEATURE_SETS),"variants":list(VARIANTS),
        "benchmark_groups":list(BENCHMARKS),"predeclared_test_family_size":FAMILY_SIZE,
        "tested_family_size":len(expected_keys),
        "calibration":"chronological 80/20 training/calibration split within each expanding fold; calibration labels are not used to fit the base classifier",
        "sample_market_proxy":"equal-weight daily return, breadth, dispersion and 20-session return calculated from the same frozen 20-stock sample; no official index data is used",
        "metrics":score,
        "selection_rule":"Use development-only evidence to nominate a candidate; do not select on this already-inspected 2022+ period.",
        "rights":"PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED",
        "limitations":["Sample-derived market return, breadth, dispersion and relative strength are included as a proxy; this is not an official market or sector index.",
                       "No official sector/index, macro or fundamental factors in this ablation.",
                       "Daily EOD bars have no per-row publication timestamp; next-session availability is assumed, not independently verified.",
                       "20 stocks are a deterministic random sample of the frozen 50-stock cohort.",
                       "No portfolio simulation, execution costs or prospective confirmation.",
                       "This sample does not certify predictive superiority or permit live trading."]
    }


def main():
    out=Path("artifacts/model-proof-ablation"); out.mkdir(parents=True,exist_ok=True)
    cache=Path("artifacts/model-proof-ablation-cache"); cache.mkdir(parents=True,exist_ok=True)
    requested=os.getenv("TEJHQ_DATASET_REVISION","").strip()
    from huggingface_hub import HfApi
    info=HfApi().dataset_info(REPO_ID,revision=requested or "main")
    revision=info.sha
    if requested and revision.lower()!=requested.lower():
        raise RuntimeError("Pinned dataset revision mismatch")
    prices,universe,actions,hashes=download_dataset(revision,cache)
    symbols,cohort_date,cohort=select_frozen_cohort(universe)
    sample=sample_symbols(symbols)
    prepared=prepare_prices(prices,sample)
    action_map=unadjusted_action_map(actions)
    market_features=build_sample_market_features(prepared,sample)
    manifest={"dataset_id":REPO_ID,"dataset_revision":revision,"file_hashes":hashes,
              "sample_symbols":sample,"cohort_date":cohort_date,
              "downloaded_at_utc":datetime.now(timezone.utc).isoformat(),
              "price_timestamp_precision":"EOD trading date only; next-session 08:30 IST availability is an explicit assumption, not source-authenticated",
              "raw_market_data_persisted_in_artifact":False}
    source_hash=digest_json(manifest)
    rows=[]
    for symbol in sample:
        raw=prepared[prepared.symbol.astype(str).eq(symbol)].copy()
        if len(raw)>=1000:
            rows.extend(run_symbol(symbol,raw,action_map,source_hash,market_features))
    if not rows:
        raise RuntimeError("No ablation forecasts generated")
    frame=pd.DataFrame(rows)
    frame.to_csv(out/"ablation_forecasts.csv",index=False)
    score=score_experiments(rows)
    score["manifest"]=manifest
    score["manifest_hash"]=digest_json(manifest)
    (out/"ablation_scorecard.json").write_text(json.dumps(score,indent=2,sort_keys=True)+"\n")
    print(json.dumps({"status":score["status"],"symbols":score["sample_size_stocks"],
                      "rows":len(rows),"groups":len(score["metrics"]),
                      "dataset_revision":revision,"manifest_hash":score["manifest_hash"]},sort_keys=True))
    import shutil
    shutil.rmtree(cache,ignore_errors=True)

if __name__=="__main__":
    main()
