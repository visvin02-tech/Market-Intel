"""Leakage-aware chronological model validation for MarketIntel."""
from typing import Any
import numpy as np
import pandas as pd
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.metrics import accuracy_score, balanced_accuracy_score, brier_score_loss, f1_score, log_loss, mean_absolute_error, mean_squared_error, precision_score, recall_score, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
router=APIRouter(prefix="/validation",tags=["forecast-validation"])
FEATURES=["ret_1","ret_5","ret_20","ma_20_gap","ma_50_gap","rsi_14","volatility_20","volume_z_20","atr_proxy"]
FACTOR_CATALOG={
 "market_sector":["benchmark_return","sector_return","market_volatility","market_breadth","relative_strength"],
 "macro":["india_vix","usd_inr_return","crude_oil_return","india_10y_yield_change","repo_rate","inflation_yoy"],
 "flows_liquidity":["fii_net_flow","dii_net_flow","delivery_pct","turnover","bid_ask_spread"],
 "fundamentals":["revenue_growth_yoy","earnings_growth_yoy","roe","debt_to_equity","pe_ratio","pb_ratio","earnings_surprise_pct"],
 "derivatives":["futures_oi_change","put_call_ratio","implied_volatility","options_skew"],
 "events":["days_to_results","days_to_policy_event","days_to_dividend"]
}
FACTOR_FIELDS=[v for group in FACTOR_CATALOG.values() for v in group]
class ValidationRequest(BaseModel):
    bars:list[dict[str,Any]]=Field(min_length=625)
    factor_rows:list[dict[str,Any]]=Field(default_factory=list)
    data_source:str=Field(min_length=3,max_length=160)
    horizon_bars:int=Field(default=5,ge=1,le=60)
    n_splits:int=Field(default=4,ge=2,le=8)
    min_train_size:int=Field(default=300,ge=250,le=5000)
    test_size:int=Field(default=80,ge=20,le=2000)
    transaction_cost_bps:float=Field(default=20.0,ge=0,le=500)
    probability_threshold:float=Field(default=.55,ge=.50,le=.90)
def _features(df):
    x=df.copy()
    x["ret_1"]=x.close.pct_change(); x["ret_5"]=x.close.pct_change(5); x["ret_20"]=x.close.pct_change(20)
    x["ma_20_gap"]=x.close/x.close.rolling(20).mean()-1; x["ma_50_gap"]=x.close/x.close.rolling(50).mean()-1
    d=x.close.diff(); gain=d.clip(lower=0).rolling(14).mean(); loss=-d.clip(upper=0).rolling(14).mean()
    rs=gain/loss.replace(0,np.nan); x["rsi_14"]=100-100/(1+rs)
    x["volatility_20"]=x.close.pct_change().rolling(20).std()*np.sqrt(252)
    vs=x.volume.rolling(20).std().replace(0,np.nan); x["volume_z_20"]=(x.volume-x.volume.rolling(20).mean())/vs
    x["atr_proxy"]=(x.high-x.low).rolling(14).mean()/x.close
    return x.replace([np.inf,-np.inf],np.nan)
def _validate_input(bars):
    required={"timestamp","close","high","low","volume"}
    if not bars or any(not isinstance(r,dict) or not required.issubset(r) for r in bars): raise ValueError("Each bar requires timestamp, close, high, low and volume.")
    df=pd.DataFrame(bars)
    try:
        df["timestamp"]=pd.to_datetime(df.timestamp,utc=True,errors="raise")
        for c in ("close","high","low","volume"): df[c]=pd.to_numeric(df[c],errors="raise")
    except Exception as exc: raise ValueError(f"Invalid timestamp or OHLCV value: {exc}") from exc
    if df.timestamp.isna().any() or df.timestamp.duplicated().any(): raise ValueError("Timestamps must be present and unique.")
    if not df.timestamp.is_monotonic_increasing: raise ValueError("Bars must be strictly chronological; automatic reordering is disabled.")
    v=df[["close","high","low","volume"]].to_numpy(dtype=float)
    if not np.isfinite(v).all() or (df[["close","high","low"]].to_numpy()<=0).any() or (df.volume<0).any(): raise ValueError("OHLCV must be finite, prices positive and volume non-negative.")
    if (df.high<df[["close","low"]].max(axis=1)).any() or (df.low>df.close).any(): raise ValueError("Inconsistent OHLC: high must cover close/low and low must not exceed close.")
    return df
def _attach_factors(feat, factor_rows):
    if not factor_rows: return feat, []
    fr=pd.DataFrame(factor_rows)
    if "available_at" not in fr: raise ValueError("Each factor row requires available_at (the timestamp when the value became public).")
    fields=[name for name in FACTOR_FIELDS if name in fr.columns]
    if not fields: raise ValueError("Factor rows contain no recognized factor fields.")
    fr["available_at"]=pd.to_datetime(fr.available_at,utc=True,errors="coerce")
    if fr.available_at.isna().any() or fr.available_at.duplicated().any(): raise ValueError("Factor available_at values must be valid and unique.")
    for name in fields:
        fr[name]=pd.to_numeric(fr[name],errors="coerce")
        if np.isinf(fr[name].to_numpy(dtype=float,na_value=np.nan)).any(): raise ValueError(f"Factor {name} contains infinite values.")
    left=feat.sort_values("timestamp").copy()
    right=fr[["available_at"]+fields].sort_values("available_at")
    merged=pd.merge_asof(left,right,left_on="timestamp",right_on="available_at",direction="backward")
    merged=merged.drop(columns=["available_at"])
    included=[name for name in fields if merged[name].notna().mean()>=.20]
    return merged, included

@router.get("/factor-requirements")
def factor_requirements():
    return {
      "status":"CATALOG_AVAILABLE",
      "core_price_volume_fields":["timestamp","close","high","low","volume"],
      "factor_publication_contract":"Every factor row must carry available_at, the time the value became public. The engine uses backward as-of joins only; future publications are never backfilled into earlier forecast origins.",
      "factor_groups":{k:{"fields":v,"priority":"CORE_CONTEXT" if k in ("market_sector","macro","flows_liquidity") else "ENRICHMENT"} for k,v in FACTOR_CATALOG.items()},
      "minimum_production_data_requirements":["point-in-time adjusted OHLCV with split/dividend handling","benchmark and sector returns aligned to each security","macro series with actual release timestamps and vintage-aware revisions","FII/DII and delivery/turnover data with publication timestamps","fundamental ratios and earnings changes using filing/publication dates","derivatives and event calendar data where relevant","source URL/provider, retrieval timestamp, instrument identifier and exchange calendar"],
      "current_limitations":["The service has no connected NSE/BSE market-data feed.","User-supplied factor data is not independently authenticated.","Fundamental/macro values must be point-in-time; revised or future-known values cause leakage if supplied without correct available_at."],
      "live_trading_eligible":False
    }

def _ece(y,p,bins=10):
    edges=np.linspace(0,1,bins+1); err=0.0
    for i in range(bins):
        m=(p>=edges[i])&(p<(edges[i+1]) if i<bins-1 else p<=edges[i+1])
        if m.any(): err+=m.sum()/len(y)*abs(float(y[m].mean())-float(p[m].mean()))
    return float(err)
MIN_TEST_ORIGINS = 5
FEATURE_WARMUP_BARS = 50

def horizon_scaled_design(horizon_bars, requested_test_size, min_train_size, n_splits):
    """Research-only design: retain at least five non-overlapping test origins per fold.

    This patch is isolated from the live deployment and never relaxes sample gates.
    """
    values = (horizon_bars, requested_test_size, min_train_size, n_splits)
    if any(int(value) <= 0 for value in values):
        raise ValueError("Horizon, requested test size, minimum training size and split count must be positive.")
    horizon = int(horizon_bars)
    effective_test_size = max(int(requested_test_size), MIN_TEST_ORIGINS * horizon)
    # After the horizon purge and 50-bar feature warm-up, retain at least 200 train rows.
    effective_min_train_size = max(int(min_train_size), 200 + FEATURE_WARMUP_BARS + horizon)
    minimum_bars = effective_min_train_size + int(n_splits) * effective_test_size + horizon
    return {
        "requested_test_size": int(requested_test_size),
        "effective_test_size": effective_test_size,
        "effective_min_train_size": effective_min_train_size,
        "minimum_bars_required": minimum_bars,
        "minimum_test_origins_per_fold": MIN_TEST_ORIGINS,
    }

def evaluate_walk_forward(req):
    design = horizon_scaled_design(
        req.horizon_bars, req.test_size, req.min_train_size, req.n_splits
    )
    effective_test_size = design["effective_test_size"]
    effective_min_train_size = design["effective_min_train_size"]
    minimum = design["minimum_bars_required"]
    if len(req.bars)<minimum: raise ValueError(f"Need at least {minimum} bars for this walk-forward design (effective test size {effective_test_size}; minimum {MIN_TEST_ORIGINS} origins per fold).")
    df=_validate_input(req.bars); f=_features(df)
    f,factor_features=_attach_factors(f,req.factor_rows)
    feature_cols=FEATURES+factor_features
    f["forward_return"]=df.close.shift(-req.horizon_bars)/df.close-1; f["target_up"]=(f.forward_return>0).astype(int)
    rows=[]; folds=[]; cost=req.transaction_cost_bps/10000
    for k in range(req.n_splits):
        start=effective_min_train_size+k*effective_test_size; end=min(start+effective_test_size,len(f)-req.horizon_bars)
        train=f.iloc[:start-req.horizon_bars].dropna(subset=feature_cols+["forward_return"])
        test=f.iloc[list(range(start,end,req.horizon_bars))].dropna(subset=feature_cols+["forward_return"])
        if len(train)<200 or train.target_up.nunique()<2 or len(test)<5: raise ValueError(f"Fold {k+1} has insufficient train/test observations or target classes.")
        clf=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),LogisticRegression(max_iter=2000,class_weight="balanced",random_state=17))
        reg=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),Ridge(alpha=10.0))
        clf.fit(train[feature_cols],train.target_up); reg.fit(train[feature_cols],train.forward_return)
        probs=clf.predict_proba(test[feature_cols])[:,list(clf.classes_).index(1)]; pred=reg.predict(test[feature_cols])
        base=float(train.target_up.mean()); vc=float(train.volatility_20.quantile(.67))
        for j,(_,r) in enumerate(test.iterrows()):
            rows.append({"actual_return":float(r.forward_return),"actual_up":int(r.target_up),"p":float(probs[j]),"pred":float(pred[j]),"base":base,"regime":"HIGH" if float(r.volatility_20)>=vc else "NORMAL"})
        folds.append({"fold":k+1,"train_n":len(train),"test_n":len(test),"train_end":train.timestamp.iloc[-1].isoformat(),"test_start":test.timestamp.iloc[0].isoformat(),"test_end":test.timestamp.iloc[-1].isoformat()})
    y=np.array([r["actual_up"] for r in rows]); p=np.array([r["p"] for r in rows]); bp=np.array([r["base"] for r in rows])
    a=np.array([r["actual_return"] for r in rows]); q=np.array([r["pred"] for r in rows]); cls=(p>=.5).astype(int)
    auc=float(roc_auc_score(y,p)) if len(np.unique(y))==2 else None
    brier=float(brier_score_loss(y,p)); bb=float(brier_score_loss(y,bp)); mae=float(mean_absolute_error(a,q)); zero=float(mean_absolute_error(a,np.zeros_like(a)))
    skill=float(1-np.sum((a-q)**2)/max(np.sum(a*a),1e-15))
    pos=(p>=req.probability_threshold).astype(float); net=pos*a-pos*cost; bh=a-cost
    sr=float(np.prod(1+net)-1); br=float(np.prod(1+bh)-1); active=pos>0
    curve=np.cumprod(1+net); peak=np.maximum.accumulate(np.insert(curve,0,1))[1:]; dd=float(np.min(curve/peak-1))
    residual=a-q; lag=float(np.corrcoef(residual[:-1],residual[1:])[0,1]) if len(residual)>2 and np.std(residual[:-1])>0 and np.std(residual[1:])>0 else None
    regimes={}
    for name in ("NORMAL","HIGH"):
        m=np.array([r["regime"]==name for r in rows])
        if m.sum()>=5: regimes[name]={"n":int(m.sum()),"accuracy":float(accuracy_score(y[m],p[m]>=.5)),"brier":float(brier_score_loss(y[m],p[m])),"return_mae":float(mean_absolute_error(a[m],q[m]))}
    checks={"auc_above_0_52":bool(auc is not None and auc>.52),"brier_beats_expanding_base_rate":bool(brier<bb),"return_regression_beats_zero":bool(skill>0 and mae<zero),"net_strategy_beats_buy_hold":bool(sr>br and active.sum()>=5)}
    passed=all(checks.values())
    return {"status":"EVALUATED","validation_decision":"PASS_RESEARCH_BENCHMARKS" if passed else "FAIL_OR_INCONCLUSIVE","eligible_for_live_trading":False,"data_provenance":"USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED","data_source_declared":req.data_source,"factor_features_used":factor_features,"factor_catalog_fields_missing":[x for x in FACTOR_FIELDS if x not in factor_features],"factor_features_used":factor_features,"factor_catalog_fields_missing":[x for x in FACTOR_FIELDS if x not in factor_features],
      "observations":{"bars":len(df),"oos_forecasts":len(rows),"folds":len(folds)},
      "design":{"method":"expanding_window_walk_forward","horizon_bars":req.horizon_bars,"forecast_step_and_label_gap":req.horizon_bars,"round_trip_cost_bps":req.transaction_cost_bps,**design,"features":feature_cols,"technical_features":FEATURES,"point_in_time_factor_features":factor_features,"classification":"LogisticRegression with fold-local preprocessing","return_regression":"Ridge with fold-local preprocessing","baselines":["expanding positive-rate classifier","zero-return regression","buy-and-hold on identical origins"]},
      "classification_metrics":{"accuracy":float(accuracy_score(y,cls)),"balanced_accuracy":float(balanced_accuracy_score(y,cls)),"precision":float(precision_score(y,cls,zero_division=0)),"recall":float(recall_score(y,cls,zero_division=0)),"f1":float(f1_score(y,cls,zero_division=0)),"roc_auc":auc,"brier":brier,"baseline_brier":bb,"brier_skill":float(1-brier/bb) if bb>0 else None,"log_loss":float(log_loss(y,np.clip(p,1e-6,1-1e-6),labels=[0,1])),"ece_10_bins":_ece(y,p)},
      "return_regression_metrics":{"mae":mae,"rmse":float(np.sqrt(mean_squared_error(a,q))),"r2":float(1-np.sum((a-q)**2)/max(np.sum((a-a.mean())**2),1e-15)),"skill_vs_zero":skill,"zero_baseline_mae":zero,"mean_residual":float(residual.mean()),"residual_lag1_autocorrelation":lag},
      "strategy_diagnostic":{"type":"long_only_thresholded","trades":int(active.sum()),"win_rate_after_cost":float((a[active]>cost).mean()) if active.any() else None,"compounded_strategy_return":sr,"compounded_buy_hold_same_origins":br,"max_drawdown":dd},
      "regime_metrics":regimes,"folds":folds,"gate_checks":{**checks,"all_research_benchmarks_pass":passed,"live_use_blocked_until_source_authentication_and_independent_review":True},
      "warnings":["Input source and corporate-action adjustments are not independently authenticated.","A benchmark pass is not proof of future profitability or a trade recommendation.","Simplified long-only simulation excludes market impact, taxes, liquidity, borrow and portfolio constraints."]}
@router.post("/walk-forward")
def walk_forward_validation(req:ValidationRequest):
    try: return evaluate_walk_forward(req)
    except ValueError as exc: raise HTTPException(status_code=422,detail={"code":"VALIDATION_INPUT_REJECTED","message":str(exc)}) from exc
