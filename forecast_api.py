"""Isolated MarketIntel probabilistic forecasting API; research prototype."""
from typing import Literal
import os
import numpy as np
import pandas as pd
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from forecast_access import parse_trusted_cidrs, is_trusted_caller
from pydantic import BaseModel, Field
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

app=FastAPI(title="MarketIntel Forecast Engine",version="0.4.0",description="Research forecasting and chronological validation; no live feed or order execution.",docs_url=None,redoc_url=None,openapi_url=None)

@app.middleware("http")
async def enforce_internal_forecast_access(request: Request, call_next):
    # Keep only the non-sensitive health probe public; all model/validation routes are internal.
    if request.url.path == "/health" and request.method == "GET":
        return await call_next(request)
    raw_cidrs = os.getenv("FORECAST_TRUSTED_CALLER_CIDRS", "").strip()
    if not raw_cidrs:
        return JSONResponse(status_code=503, content={"code": "FORECAST_CALLER_ALLOWLIST_NOT_CONFIGURED"})
    try:
        networks = parse_trusted_cidrs(raw_cidrs)
    except ValueError:
        return JSONResponse(status_code=503, content={"code": "FORECAST_CALLER_ALLOWLIST_INVALID"})
    client_host = request.client.host if request.client else ""
    if not is_trusted_caller(client_host, networks):
        return JSONResponse(status_code=403, content={"code": "FORECAST_INTERNAL_CALLER_REQUIRED"})
    return await call_next(request)
from forecast_validation import router as validation_router, ValidationRequest, evaluate_walk_forward, _fit_calibrated_classifier
app.include_router(validation_router)
FEATURES=["ret_1","ret_5","ret_20","ma_20_gap","ma_50_gap","rsi_14","volatility_20","volume_z_20","atr_proxy"]

class Bar(BaseModel):
    timestamp:str
    close:float=Field(gt=0)
    high:float=Field(gt=0)
    low:float=Field(gt=0)
    volume:float=Field(ge=0)
class TechnicalRequest(BaseModel):
    bars:list[Bar]=Field(min_length=625,max_length=2500)
    horizon_bars:int=Field(default=5,ge=1,le=60)
class Scenario(BaseModel):
    name:str
    probability:float=Field(ge=0,le=1)
    expected_return:float
    rationale:str=""
class ScenarioRequest(BaseModel):
    scenarios:list[Scenario]=Field(min_length=1,max_length=10)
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
    return {"status":"ok","service":"marketintel-forecast-engine","version":"0.4.0","mode":"research prototype","live_market_data":False,"broker_execution":False}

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
    # Mandatory nested time-ordered validation before any model probability is emitted.
    try:
        validation=evaluate_walk_forward(ValidationRequest(
            bars=[b.model_dump() for b in req.bars],
            data_source="caller_supplied_unverified",
            horizon_bars=req.horizon_bars,
            n_splits=4,
            min_train_size=300,
            test_size=80,
            transaction_cost_bps=20.0,
        ))
    except ValueError as exc:
        raise HTTPException(422,detail={"code":"FORECAST_VALIDATION_INPUT_REJECTED","message":str(exc)}) from exc
    if validation.get("validation_decision") != "PASS_RESEARCH_BENCHMARKS":
        return {
            "status":"ABSTAIN",
            "reason":"Chronological out-of-sample research gates did not all pass.",
            "validation_decision":validation.get("validation_decision"),
            "validation_metrics":{
                "roc_auc":validation.get("classification_metrics",{}).get("roc_auc"),
                "brier":validation.get("classification_metrics",{}).get("brier"),
                "brier_skill":validation.get("classification_metrics",{}).get("brier_skill"),
                "return_skill_vs_zero":validation.get("return_regression_metrics",{}).get("skill_vs_zero"),
                "net_strategy_return":validation.get("strategy_diagnostic",{}).get("compounded_strategy_return"),
                "buy_hold_return":validation.get("strategy_diagnostic",{}).get("compounded_buy_hold_same_origins"),
            },
            "eligible_for_live_trading":False,
            "action":"NO_TRADE",
        }
    x=features(df); x["target_up"]=(x.close.shift(-req.horizon_bars)/x.close-1>0).astype(int)
    train=x.iloc[:-req.horizon_bars].dropna(subset=FEATURES+["target_up"])
    latest=x.dropna(subset=FEATURES).tail(1)
    if len(train)<250 or train.target_up.nunique()<2 or latest.empty:
        return {"status":"ABSTAIN","reason":"Insufficient history or target classes","observations":len(train),"action":"NO_TRADE"}
    try:
        calibrated, calibration_info = _fit_calibrated_classifier(train,latest,FEATURES)
    except ValueError as exc:
        return {"status":"ABSTAIN","reason":str(exc),"observations":len(train),"action":"NO_TRADE"}
    p=float(calibrated[0])
    return {
        "status":"MODEL_OUTPUT_NOT_INVESTMENT_ADVICE",
        "horizon_bars":req.horizon_bars,
        "probability_up":round(p,4),
        "probability_down":round(1-p,4),
        "signal":"BULLISH_BIAS" if p>=.55 else "BEARISH_BIAS" if p<=.45 else "NEUTRAL",
        "validation_decision":validation["validation_decision"],
        "validation_metrics":{
            "roc_auc":validation["classification_metrics"]["roc_auc"],
            "brier":validation["classification_metrics"]["brier"],
            "brier_skill":validation["classification_metrics"]["brier_skill"],
            "return_skill_vs_zero":validation["return_regression_metrics"]["skill_vs_zero"],
            "net_strategy_return":validation["strategy_diagnostic"]["compounded_strategy_return"],
            "buy_hold_return":validation["strategy_diagnostic"]["compounded_buy_hold_same_origins"],
        },
        "data_provenance":"CALLER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED",\n        "probability_calibration":calibration_info,
        "eligible_for_live_trading":False,
        "warning":"Calibration corrects probability reliability only; it does not create directional skill. Inputs remain unauthenticated and output is not authorized for trading.",
    }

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
