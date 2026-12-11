"""Isolated MarketIntel probabilistic forecasting API; research prototype."""
from typing import Literal
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

app=FastAPI(title="MarketIntel Forecast Engine",version="0.1.1",description="Separate research forecast service; no live feed or order execution.")
FEATURES=["ret_1","ret_5","ret_20","ma_20_gap","ma_50_gap","rsi_14","volatility_20","volume_z_20","atr_proxy"]

class Bar(BaseModel):
    timestamp:str|None=None
    close:float=Field(gt=0)
    high:float=Field(gt=0)
    low:float=Field(gt=0)
    volume:float=Field(ge=0)
class TechnicalRequest(BaseModel):
    bars:list[Bar]=Field(min_length=80)
    horizon_bars:int=Field(default=5,ge=1,le=60)
class Scenario(BaseModel):
    name:str
    probability:float=Field(ge=0,le=1)
    expected_return:float
    rationale:str=""
class ScenarioRequest(BaseModel):
    scenarios:list[Scenario]=Field(min_length=1)
class DecisionRequest(BaseModel):
    probability_up:float=Field(ge=0,le=1)
    expected_return:float
    estimated_costs:float=Field(default=0,ge=0)
    drawdown_estimate:float=Field(ge=0,le=1)
    data_fresh:bool=False
    evidence_verified:bool=False
    validation_passed:bool=False

@app.get("/health")
def health():
    return {"status":"ok","service":"marketintel-forecast-engine","version":"0.1.1","mode":"research prototype","live_market_data":False,"broker_execution":False}

def features(df):
    x=df.copy()
    x["ret_1"]=x.close.pct_change(); x["ret_5"]=x.close.pct_change(5); x["ret_20"]=x.close.pct_change(20)
    x["ma_20_gap"]=x.close/x.close.rolling(20).mean()-1; x["ma_50_gap"]=x.close/x.close.rolling(50).mean()-1
    d=x.close.diff(); gain=d.clip(lower=0).rolling(14).mean(); loss=-d.clip(upper=0).rolling(14).mean()
    rs=gain/loss.replace(0,np.nan); x["rsi_14"]=100-100/(1+rs)
    x["volatility_20"]=x.ret_1.rolling(20).std()*np.sqrt(252)
    x["volume_z_20"]=(x.volume-x.volume.rolling(20).mean())/x.volume.rolling(20).std()
    x["atr_proxy"]=(x.high-x.low).rolling(14).mean()/x.close
    return x.replace([np.inf,-np.inf],np.nan)

@app.post("/forecast/technical")
def technical(req:TechnicalRequest):
    df=pd.DataFrame([b.model_dump() for b in req.bars])
    if (df.high<df.low).any(): raise HTTPException(422,"Invalid OHLC: high below low")
    x=features(df); x["target"]=(x.close.shift(-req.horizon_bars)/x.close-1>0).astype(int)
    train=x.iloc[:-req.horizon_bars].dropna(subset=FEATURES+["target"])
    latest=x.dropna(subset=FEATURES).tail(1)
    if len(train)<250 or train.target.nunique()<2 or latest.empty:
        return {"status":"ABSTAIN","reason":"Insufficient history or target classes","observations":len(train)}
    model=make_pipeline(SimpleImputer(strategy="median"),StandardScaler(),LogisticRegression(max_iter=1500,class_weight="balanced"))
    model.fit(train[FEATURES],train.target); p=float(model.predict_proba(latest[FEATURES])[0,1])
    return {"status":"MODEL_OUTPUT_NOT_INVESTMENT_ADVICE","horizon_bars":req.horizon_bars,"probability_up":round(p,4),"probability_down":round(1-p,4),"signal":"BULLISH_BIAS" if p>=.55 else "BEARISH_BIAS" if p<=.45 else "NEUTRAL","features_as_of_index":str(latest.index[0]),"warning":"In-sample training baseline; validate with walk-forward tests and real costs before use."}

@app.post("/forecast/scenarios")
def scenarios(req:ScenarioRequest):
    total=sum(s.probability for s in req.scenarios)
    if abs(total-1)>1e-6: raise HTTPException(422,"Scenario probabilities must sum to 1")
    ev=sum(s.probability*s.expected_return for s in req.scenarios)
    return {"expected_return":ev,"scenarios":[s.model_dump() for s in req.scenarios],"interpretation":"Assumption-driven scenario estimate; not a price forecast unless assumptions are independently sourced."}

@app.post("/decision")
def decision_disabled():
    raise HTTPException(409, detail={
        "code": "MODEL_DECISION_GATE_DISABLED",
        "message": "The forecast prototype cannot issue investment or trade decisions. Use MarketIntel independent evidence verification and trade preflight; this service is research-only.",
        "action": "NO_TRADE",
    })
    reasons=[]; net=req.expected_return-req.estimated_costs
    if not req.data_fresh: reasons.append("DATA_STALE_OR_UNVERIFIED")
    if not req.evidence_verified: reasons.append("EVIDENCE_NOT_VERIFIED")
    if not req.validation_passed: reasons.append("MODEL_VALIDATION_NOT_PASSED")
    if req.drawdown_estimate>.08: reasons.append("RISK_LIMIT_EXCEEDED")
    if reasons: action="NO_TRADE"
    elif net<.005: action="WAIT"
    elif req.probability_up>=.60: action="REVIEW_BUY_OR_ACCUMULATE"
    else: action="WAIT"
    return {"action":action,"net_expected_return":net,"reasons":reasons,"warning":"Prototype gate accepts flags from request; production must calculate and audit gates internally. No orders are placed."}
