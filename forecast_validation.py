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
class ValidationRequest(BaseModel):
    bars:list[dict[str,Any]]=Field(min_length=625)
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
def _ece(y,p,bins=10):
    edges=np.linspace(0,1,bins+1); err=0.0
    for i in range(bins):
        m=(p>=edges[i])&(p<(edges[i+1]) if i<bins-1 else p<=edges[i+1])
        if m.any(): err+=m.sum()/len(y)*abs(float(y[m].mean())-float(p[m].mean()))
    return float(err)
def evaluate_walk_forward(req):
    minimum=req.min_train_size+req.n_splits*req.test_size+req.horizon_bars
    if len(req.bars)<minimum: raise ValueError(f"Need at least {minimum} bars for this walk-forward design.")
    df=_validate_input(req.bars); f=_features(df)
    f["forward_return"]=df.close.shift(-req.horizon_bars)/df.close-1; f["target_up"]=(f.forward_return>0).astype(int)
    rows=[]; folds=[]; cost=req.transaction_cost_bps/10000
    for k in range(req.n_splits):
        start=req.min_train_size+k*req.test_size; end=min(start+req.test_size,len(f)-req.horizon_bars)
        train=f.iloc[:start-req.horizon_bars].dropna(subset=FEATURES+["forward_return"])
        test=f.iloc[list(range(start,end,req.horizon_bars))].dropna(subset=FEATURES+["forward_return"])
        if len(train)<200 or train.target_up.nunique()<2 or len(test)<5: raise ValueError(f"Fold {k+1} has insufficient train/test observations or target classes.")
        clf=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),LogisticRegression(max_iter=2000,class_weight="balanced",random_state=17))
        reg=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),Ridge(alpha=10.0))
        clf.fit(train[FEATURES],train.target_up); reg.fit(train[FEATURES],train.forward_return)
        probs=clf.predict_proba(test[FEATURES])[:,list(clf.classes_).index(1)]; pred=reg.predict(test[FEATURES])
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
    return {"status":"EVALUATED","validation_decision":"PASS_RESEARCH_BENCHMARKS" if passed else "FAIL_OR_INCONCLUSIVE","eligible_for_live_trading":False,"data_provenance":"USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED","data_source_declared":req.data_source,
      "observations":{"bars":len(df),"oos_forecasts":len(rows),"folds":len(folds)},
      "design":{"method":"expanding_window_walk_forward","horizon_bars":req.horizon_bars,"forecast_step_and_label_gap":req.horizon_bars,"round_trip_cost_bps":req.transaction_cost_bps,"features":FEATURES,"classification":"LogisticRegression with fold-local preprocessing","return_regression":"Ridge with fold-local preprocessing","baselines":["expanding positive-rate classifier","zero-return regression","buy-and-hold on identical origins"]},
      "classification_metrics":{"accuracy":float(accuracy_score(y,cls)),"balanced_accuracy":float(balanced_accuracy_score(y,cls)),"precision":float(precision_score(y,cls,zero_division=0)),"recall":float(recall_score(y,cls,zero_division=0)),"f1":float(f1_score(y,cls,zero_division=0)),"roc_auc":auc,"brier":brier,"baseline_brier":bb,"brier_skill":float(1-brier/bb) if bb>0 else None,"log_loss":float(log_loss(y,np.clip(p,1e-6,1-1e-6),labels=[0,1])),"ece_10_bins":_ece(y,p)},
      "return_regression_metrics":{"mae":mae,"rmse":float(np.sqrt(mean_squared_error(a,q))),"r2":float(1-np.sum((a-q)**2)/max(np.sum((a-a.mean())**2),1e-15)),"skill_vs_zero":skill,"zero_baseline_mae":zero,"mean_residual":float(residual.mean()),"residual_lag1_autocorrelation":lag},
      "strategy_diagnostic":{"type":"long_only_thresholded","trades":int(active.sum()),"win_rate_after_cost":float((a[active]>cost).mean()) if active.any() else None,"compounded_strategy_return":sr,"compounded_buy_hold_same_origins":br,"max_drawdown":dd},
      "regime_metrics":regimes,"folds":folds,"gate_checks":{**checks,"all_research_benchmarks_pass":passed,"live_use_blocked_until_source_authentication_and_independent_review":True},
      "warnings":["Input source and corporate-action adjustments are not independently authenticated.","A benchmark pass is not proof of future profitability or a trade recommendation.","Simplified long-only simulation excludes market impact, taxes, liquidity, borrow and portfolio constraints."]}
@router.post("/walk-forward")
def walk_forward_validation(req:ValidationRequest):
    try: return evaluate_walk_forward(req)
    except ValueError as exc: raise HTTPException(status_code=422,detail={"code":"VALIDATION_INPUT_REJECTED","message":str(exc)}) from exc
