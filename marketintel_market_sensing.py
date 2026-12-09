"""MarketIntel market sensing v2: auditable evidence, decision, risk and learning."""
from datetime import datetime, timezone
from urllib.parse import urlparse
from typing import Literal
import math, os, sqlite3
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, model_validator
router=APIRouter(prefix="/api/market-sensing",tags=["Market Sensing v2"])
DB=os.getenv("MARKETINTEL_DB","marketintel_v12.db")
def dt(s):
    try:
        x=datetime.fromisoformat(s.replace("Z","+00:00"))
        return x.replace(tzinfo=timezone.utc) if x.tzinfo is None else x.astimezone(timezone.utc)
    except Exception as e: raise ValueError("Use ISO-8601 timestamp.") from e

class Evidence(BaseModel):
    metric:str=Field(min_length=1,max_length=120); value:float|str
    source:str=Field(min_length=2,max_length=160); origin_group:str=Field(min_length=2,max_length=160)
    source_type:Literal["EXCHANGE","REGULATOR","FILING","PROVIDER","BROKER","NEWS","MODEL","OTHER"]
    observed_at:str; url:str=""; authority:int=Field(ge=1,le=5); confidence:float=Field(ge=0,le=1); primary:bool=False
class EvidenceReq(BaseModel):
    evidence:list[Evidence]=Field(min_length=1,max_length=100); max_age_minutes:int=Field(default=1440,ge=1,le=525600); conflict_tolerance_pct:float=Field(default=2,ge=0,le=100)
def evidence_check(r):
    now=datetime.now(timezone.utc); groups=set(); primary=False; vals={}; items=[]
    for e in r.evidence:
        age=(now-dt(e.observed_at)).total_seconds()/60; fresh=-5<=age<=r.max_age_minutes
        u=urlparse(e.url) if e.url else None; urlok=not e.url or (u.scheme=="https" and bool(u.netloc))
        ok=fresh and urlok and e.confidence>=.5
        if ok: groups.add(e.origin_group.strip().lower()); primary|=e.primary and e.authority<=2
        if isinstance(e.value,(int,float)) and not isinstance(e.value,bool): vals.setdefault(e.metric,[]).append(float(e.value))
        items.append({"metric":e.metric,"source":e.source,"age_minutes":round(max(0,age),2),"fresh":fresh,"url_valid":urlok,"accepted":ok})
    spread={}
    for k,v in vals.items():
        if len(v)>1:
            m=sum(v)/len(v); spread[k]=round((max(v)-min(v))/abs(m)*100 if abs(m)>1e-12 else (100 if max(v)!=min(v) else 0),3)
    conflict=any(x>r.conflict_tolerance_pct for x in spread.values()); passed=len(groups)>=2 and primary and not conflict and any(x["accepted"] for x in items)
    return {"status":"PASS" if passed else "FAIL_CLOSED","action_gate":"EVIDENCE_ELIGIBLE" if passed else "NO_TRADE_OR_NO_ACTION","independent_origin_groups":len(groups),"primary_source":primary,"conflicts_pct":spread,"conflict_detected":conflict,"items":items,"note":"Source-origin independence must be checked against a maintained source registry."}
@router.post("/evidence/verify")
def verify(r:EvidenceReq): return evidence_check(r)

class Validation(BaseModel):
    name:str; version:str; oos_n:int=Field(ge=0); walk_forward:bool; leakage_ok:bool; costs_included:bool
    model_brier:float=Field(ge=0,le=1); baseline_brier:float=Field(ge=0,le=1); net_return_pct:float; max_drawdown_pct:float=Field(ge=0,le=100); window:str
@router.post("/models/validate")
def validate(m:Validation):
    checks={"oos>=60":m.oos_n>=60,"walk_forward":m.walk_forward,"leakage":m.leakage_ok,"costs":m.costs_included,"brier_beats_baseline":m.model_brier<m.baseline_brier,"net_return_positive":m.net_return_pct>0,"drawdown<=25":m.max_drawdown_pct<=25}
    ok=all(checks.values())
    return {"status":"VALIDATION_PASS" if ok else "NOT_VALIDATED","eligible_for_decision_weight":ok,"checks":checks,"brier_skill":round(m.baseline_brier-m.model_brier,5),"warning":"Submitted metrics are not independently audited; require reproducible test artifacts."}

class Case(BaseModel):
    case:Literal["BEAR","BASE","BULL"]; probability_pct:float=Field(ge=0,le=100); return_pct:float=Field(ge=-100,le=1000); evidence_refs:list[str]=[]
class Decision(BaseModel):
    symbol:str; horizon:Literal["SHORT","MID","LONG"]; cases:list[Case]=Field(min_length=3,max_length=3)
    costs_pct:float=Field(default=0,ge=0,le=100); max_loss_pct:float=Field(default=8,gt=0,le=100)
    evidence:Literal["PASS","FAIL_CLOSED"]; model:Literal["VALIDATION_PASS","NOT_VALIDATED"]; portfolio:Literal["PASS","FAIL_CLOSED"]="FAIL_CLOSED"
    @model_validator(mode="after")
    def valid_cases(self):
        if {c.case for c in self.cases}!={"BEAR","BASE","BULL"}: raise ValueError("One BEAR/BASE/BULL required.")
        if abs(sum(c.probability_pct for c in self.cases)-100)>.25: raise ValueError("Probabilities must sum to 100.")
        return self
@router.post("/decision/evaluate")
def decide(d:Decision):
    ev=sum(c.probability_pct*c.return_pct for c in d.cases)/100; net=ev-d.costs_pct
    lp=sum(c.probability_pct for c in d.cases if c.return_pct<0); worst=max((abs(c.return_pct) for c in d.cases if c.return_pct<0),default=0)
    gates={"evidence":d.evidence=="PASS","validated_model":d.model=="VALIDATION_PASS","portfolio":d.portfolio=="PASS","loss_limit":worst<=d.max_loss_pct,"net_ev_positive":net>0}
    action="NO_TRADE" if not all(gates.values()) else ("CONDITIONAL_ACTION_REVIEW" if net>=2 and lp<=35 else "WAIT")
    return {"symbol":d.symbol.upper(),"horizon":d.horizon,"expected_return_pct":round(ev,3),"net_ev_pct":round(net,3),"loss_probability_pct":round(lp,2),"worst_loss_pct":round(worst,2),"gates":gates,"decision":action,"orders_placed":False}

class Sector(BaseModel):
    sector:str; rs_1w:float; rs_1m:float; breadth_pct:float=Field(ge=0,le=100); volume_ratio:float=Field(ge=0); strong_weeks:int=Field(ge=0,le=4); evidence:Literal["PASS","FAIL_CLOSED"]
@router.post("/sector/rotation")
def sector(s:Sector):
    state="UNVERIFIED" if s.evidence!="PASS" else "CONFIRMED_LEADERSHIP" if s.rs_1w>0 and s.rs_1m>0 and s.breadth_pct>=60 and s.volume_ratio>=1 and s.strong_weeks>=3 else "EARLY_ROTATION" if s.rs_1w>0 and s.breadth_pct>=50 else "WEAKENING" if s.rs_1w<0 and s.rs_1m<0 and s.breadth_pct<40 else "MIXED_OR_RANGE"
    return {"sector":s.sector,"state":state,"inputs":s.model_dump(),"method":"rule-based; not predictive"}

class Exposure(BaseModel):
    company:str; input_cost_share_pct:float=Field(ge=0,le=100); commodity_shock_pct:float; pass_through_pct:float=Field(ge=0,le=100)
    net_unhedged_fx_cost_share_pct:float=Field(ge=-100,le=100); fx_shock_pct:float
    top5_suppliers_pct:float|None=Field(default=None,ge=0,le=100); top5_customers_pct:float|None=Field(default=None,ge=0,le=100); evidence:Literal["PASS","FAIL_CLOSED"]
@router.post("/company/exposure")
def exposure(x:Exposure):
    raw=x.input_cost_share_pct/100*x.commodity_shock_pct*(1-x.pass_through_pct/100); fx=x.net_unhedged_fx_cost_share_pct/100*x.fx_shock_pct
    flags=(["SUPPLIER_CONCENTRATION"] if x.top5_suppliers_pct is not None and x.top5_suppliers_pct>=50 else [])+(["CUSTOMER_CONCENTRATION"] if x.top5_customers_pct is not None and x.top5_customers_pct>=50 else [])
    return {"company":x.company,"status":"SENSITIVITY" if x.evidence=="PASS" else "UNVERIFIED","commodity_margin_impact_pp":round(raw,3),"fx_margin_impact_pp":round(fx,3),"combined_impact_pp":round(raw+fx,3),"concentration_flags":flags,"caveat":"Estimate only; source actual currency-matched inputs, hedges, pass-through lag and contracts."}

class Promise(BaseModel):
    commitment:str; due_date:str; delivered_date:str|None=None; expected_metric:float|None=None; actual_metric:float|None=None; tolerance_pct:float=Field(default=5,ge=0,le=100); evidence:Literal["PASS","FAIL_CLOSED"]
@router.post("/company/promise-tracker")
def promise(p:Promise):
    due=dt(p.due_date); actual=dt(p.delivered_date) if p.delivered_date else None; delay=max(0,(actual-due).days) if actual else max(0,(datetime.now(timezone.utc)-due).days)
    metric=None
    if p.expected_metric is not None and p.actual_metric is not None: metric=abs(p.actual_metric-p.expected_metric)/(abs(p.expected_metric) or 1)*100<=p.tolerance_pct
    state="UNVERIFIED" if p.evidence!="PASS" else "PENDING" if actual is None and datetime.now(timezone.utc)<=due else "MISSED_OR_DELAYED" if actual is None or delay>0 or metric is False else "DELIVERED"
    return {"commitment":p.commitment,"status":state,"delay_days":delay,"metric_within_tolerance":metric}

class Revisions(BaseModel):
    company:str; eps_revisions_pct:list[float]=Field(min_length=2,max_length=50); target_revisions_pct:list[float]=[]; independent_groups:int=Field(ge=0,le=50); evidence:Literal["PASS","FAIL_CLOSED"]
@router.post("/analyst/revisions")
def revisions(r:Revisions):
    v=r.eps_revisions_pct; avg=sum(v)/len(v); breadth=sum(x>0 for x in v)/len(v)*100; sd=math.sqrt(sum((x-avg)**2 for x in v)/len(v)); target=sum(r.target_revisions_pct)/len(r.target_revisions_pct) if r.target_revisions_pct else None
    state="UNVERIFIED" if r.evidence!="PASS" or r.independent_groups<2 else "POSITIVE_REVISIONS" if avg>=3 and breadth>=60 else "NEGATIVE_REVISIONS" if avg<=-3 and breadth<=40 else "MIXED_REVISIONS"
    return {"company":r.company,"state":state,"mean_eps_revision_pct":round(avg,3),"positive_breadth_pct":round(breadth,1),"dispersion":round(sd,3),"mean_target_revision_pct":round(target,3) if target is not None else None}

class Portfolio(BaseModel):
    positions:list[dict]=Field(min_length=1,max_length=100); correlations:dict[str,dict[str,float]]={}; stresses:dict[str,dict[str,float]]={}; evidence:Literal["PASS","FAIL_CLOSED"]
@router.post("/portfolio/risk")
def portfolio(p:Portfolio):
    total=sum(float(x.get("market_value_inr",0)) for x in p.positions)
    if total<=0 or any(float(x.get("market_value_inr",0))<0 for x in p.positions): raise HTTPException(422,"Positive total and nonnegative positions required.")
    w={str(x["symbol"]).upper():float(x["market_value_inr"])/total for x in p.positions}; sectors={}
    for x in p.positions: sectors[x.get("sector","UNKNOWN")]=sectors.get(x.get("sector","UNKNOWN"),0)+w[str(x["symbol"]).upper()]
    var=0; complete=True
    for a in p.positions:
        sa=str(a["symbol"]).upper(); va=float(a.get("annual_volatility_pct",0))/100
        for b in p.positions:
            sb=str(b["symbol"]).upper(); vb=float(b.get("annual_volatility_pct",0))/100
            corr=p.correlations.get(sa,{}).get(sb,p.correlations.get(sb,{}).get(sa))
            if sa==sb and corr is None: corr=1
            if corr is None or not -1<=float(corr)<=1: complete=False; continue
            var+=w[sa]*w[sb]*va*vb*float(corr)
    stress={name:round(sum(w[str(x["symbol"]).upper()]*float(shock.get(str(x["symbol"]).upper(),0)) for x in p.positions),3) for name,shock in p.stresses.items()}
    gates={"evidence":p.evidence=="PASS","position<=25%":max(w.values())<=.25,"sector<=45%":max(sectors.values())<=.45,"correlations_complete":complete}
    return {"value_inr":round(total,2),"position_weights_pct":{k:round(v*100,2) for k,v in w.items()},"sector_weights_pct":{k:round(v*100,2) for k,v in sectors.items()},"annualized_volatility_pct":round(math.sqrt(max(0,var))*100,3) if complete else None,"stress_returns_pct":stress,"gates":gates,"status":"PASS" if all(gates.values()) else "FAIL_CLOSED"}

def db():
    url=os.getenv("DATABASE_URL","").strip()
    if url:
        try:
            import psycopg
            return psycopg.connect(url,sslmode="require"),True
        except Exception as e: raise HTTPException(503,"Forecast ledger unavailable: "+type(e).__name__)
    return sqlite3.connect(DB),False
class Outcome(BaseModel):
    model_name:str; model_version:str="unspecified"; probability_up:float=Field(ge=0,le=1); outcome_up:bool
@router.post("/forecast/outcome")
def record(o:Outcome):
    c,pg=db()
    try:
        c.execute("CREATE TABLE IF NOT EXISTS mi_forecast_outcomes(id BIGSERIAL PRIMARY KEY,recorded_at TEXT NOT NULL,model_name TEXT NOT NULL,model_version TEXT NOT NULL,probability_up DOUBLE PRECISION NOT NULL,outcome_up INTEGER NOT NULL)" if pg else "CREATE TABLE IF NOT EXISTS mi_forecast_outcomes(id INTEGER PRIMARY KEY AUTOINCREMENT,recorded_at TEXT NOT NULL,model_name TEXT NOT NULL,model_version TEXT NOT NULL,probability_up REAL NOT NULL,outcome_up INTEGER NOT NULL)")
        q="%s" if pg else "?"; c.execute(f"INSERT INTO mi_forecast_outcomes(recorded_at,model_name,model_version,probability_up,outcome_up) VALUES({q},{q},{q},{q},{q})",(datetime.now(timezone.utc).isoformat(),o.model_name,o.model_version,o.probability_up,int(o.outcome_up))); c.commit()
        return {"recorded":True,"persistence":"PostgreSQL" if pg else "SQLite (ephemeral on Render)"}
    finally: c.close()
@router.get("/forecast/calibration")
def calibration(model_name:str,model_version:str="unspecified",limit:int=500):
    limit=max(1,min(limit,5000)); c,pg=db()
    try:
        c.execute("CREATE TABLE IF NOT EXISTS mi_forecast_outcomes(id BIGSERIAL PRIMARY KEY,recorded_at TEXT NOT NULL,model_name TEXT NOT NULL,model_version TEXT NOT NULL,probability_up DOUBLE PRECISION NOT NULL,outcome_up INTEGER NOT NULL)" if pg else "CREATE TABLE IF NOT EXISTS mi_forecast_outcomes(id INTEGER PRIMARY KEY AUTOINCREMENT,recorded_at TEXT NOT NULL,model_name TEXT NOT NULL,model_version TEXT NOT NULL,probability_up REAL NOT NULL,outcome_up INTEGER NOT NULL)")
        q="%s" if pg else "?"; rows=c.execute(f"SELECT probability_up,outcome_up FROM mi_forecast_outcomes WHERE model_name={q} AND model_version={q} ORDER BY id DESC LIMIT {limit}",(model_name,model_version)).fetchall(); c.commit(); n=len(rows)
        if n<30:return {"status":"INSUFFICIENT_SAMPLE","n":n,"minimum":30,"brier_score":None,"bins":[]}
        pairs=[(float(a),int(b)) for a,b in rows]; brier=sum((a-b)**2 for a,b in pairs)/n; bins=[]
        for lo in (0,.2,.4,.6,.8):
            g=[(a,b) for a,b in pairs if lo<=a<lo+.2 or (lo==.8 and a==1)]
            bins.append({"band":f"{lo:.1f}-{lo+.2:.1f}","n":len(g),"predicted":round(sum(a for a,b in g)/len(g),3) if g else None,"observed":round(sum(b for a,b in g)/len(g),3) if g else None})
        return {"status":"CALIBRATION_AVAILABLE","n":n,"brier_score":round(brier,5),"bins":bins,"persistence":"PostgreSQL" if pg else "SQLite (ephemeral on Render)"}
    finally:c.close()
@router.get("/health")
def health():
    return {"status":"implemented","modules":["evidence_provenance_conflict_gate","walk_forward_model_validation","scenario_expected_value","sector_rotation","raw_material_fx_sensitivity","management_promise_tracking","analyst_revision_intelligence","portfolio_concentration_correlation_stress","forecast_outcome_calibration"],"market_data_env_configured":bool(os.getenv("MARKET_DATA_JSON_URL")),"calibration_requires":">=30 outcomes for Brier report; >=60 out-of-sample observations for model gate","broker_execution":False,"fail_closed":True}
