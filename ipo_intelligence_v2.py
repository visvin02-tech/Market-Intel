"""MarketIntel IPO Intelligence V2: structured inputs, sentiment separation and calibrated decisions.

This module intentionally does not scrape restricted feeds or fabricate evidence.
It accepts source-attributed observations, computes transparent diagnostics and
fails closed when rights, provenance or calibration are missing.
"""
from __future__ import annotations
import json, math, os, sqlite3
from datetime import datetime, timezone
from statistics import median
from urllib.parse import urlparse
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, model_validator

router=APIRouter(prefix="/api/ipo/v2",tags=["IPO Intelligence V2"])
NOW=lambda: datetime.now(timezone.utc)
PRIMARY={"ISSUER_RHP","EXCHANGE","REGULATOR","AUDITED_FINANCIALS"}
INDEPENDENT={"INDEPENDENT_RESEARCH","CREDIT_RATING"}
class SourceObservation(BaseModel):
    claim:str=Field(min_length=8,max_length=500)
    url:str=Field(min_length=12,max_length=2048)
    source_type:str=Field(min_length=3,max_length=40)
    published_at:datetime
    observed_at:datetime
    factor:str=Field(min_length=2,max_length=80)
    document_hash:str|None=None
    capture_status:str="UNVERIFIED"
    rights_status:str="UNKNOWN"
    excerpt:str=""
    @model_validator(mode="after")
    def timestamps(self):
        if self.published_at.tzinfo is None or self.observed_at.tzinfo is None: raise ValueError("Evidence timestamps require timezone.")
        if self.published_at>self.observed_at or self.observed_at>NOW(): raise ValueError("Invalid evidence chronology.")
        if urlparse(self.url).scheme!="https": raise ValueError("Evidence must use HTTPS.")
        if self.rights_status not in {"PUBLIC_PERMITTED","LICENSED","PERSONAL_ONLY","PROHIBITED","UNKNOWN"}: raise ValueError("Invalid rights status.")
        return self

class GMPObservation(BaseModel):
    source_name:str=Field(min_length=2,max_length=100)
    source_url:str=Field(min_length=12,max_length=2048)
    observed_at:datetime
    gmp_inr:float
    issue_price:float=Field(gt=0)
    source_type:str=Field(default="UNVERIFIED",max_length=40)
    rights_status:str="UNKNOWN"
    @model_validator(mode="after")
    def valid(self):
        if urlparse(self.source_url).scheme!="https": raise ValueError("GMP source must be HTTPS.")
        if self.observed_at.tzinfo is None or self.observed_at>NOW(): raise ValueError("GMP timestamp must be timezone-aware and not future-dated.")
        return self

class GmpRequest(BaseModel):
    company:str
    observations:list[GMPObservation]=Field(min_length=1,max_length=100)

class Scenario(BaseModel):
    name:str
    listing_price:float=Field(gt=0)
    probability:float=Field(ge=0,le=1)
class ScenarioRequest(BaseModel):
    company:str
    issue_price:float=Field(gt=0)
    lot_size:int=Field(gt=0)
    capital_inr:float=Field(gt=0)
    allotment_probability:float|None=Field(default=None,ge=0,le=1)
    scenarios:list[Scenario]=Field(min_length=2,max_length=10)
    fees_per_lot_inr:float=Field(default=0,ge=0)
    @model_validator(mode="after")
    def probs(self):
        if abs(sum(x.probability for x in self.scenarios)-1)>0.0001: raise ValueError("Scenario probabilities must sum to 1.")
        return self

class Financials(BaseModel):
    period:str
    revenue_inr_cr:float=Field(ge=0)
    ebitda_inr_cr:float|None=None
    pat_inr_cr:float|None=None
    cfo_inr_cr:float|None=None
    capex_inr_cr:float|None=None
    net_debt_inr_cr:float|None=None
    source_hash:str|None=None
    audited:bool=False
class Peer(BaseModel):
    name:str
    revenue_growth_pct:float|None=None
    ev_sales:float|None=Field(default=None,ge=0)
    ev_ebitda:float|None=Field(default=None,ge=0)
    pe:float|None=Field(default=None,ge=0)
    as_of:datetime
    source_url:str
class IssueTerms(BaseModel):
    price_low:float=Field(gt=0)
    price_high:float=Field(gt=0)
    lot_size:int=Field(gt=0)
    fresh_issue_cr:float=Field(ge=0)
    ofs_cr:float=Field(ge=0)
    issue_size_cr:float=Field(gt=0)
    proceeds_use:str=""
    promoter_pre_pct:float|None=Field(default=None,ge=0,le=100)
    promoter_post_pct:float|None=Field(default=None,ge=0,le=100)
    @model_validator(mode="after")
    def totals(self):
        if self.price_high<self.price_low: raise ValueError("Price band invalid.")
        if self.fresh_issue_cr+self.ofs_cr>self.issue_size_cr*1.02: raise ValueError("Fresh issue plus OFS exceeds issue size.")
        return self

def _host(url):
    h=(urlparse(url).hostname or "").lower()
    return h[4:] if h.startswith("www.") else h

@router.get("/health")
def health():
    return {"status":"ready","version":"2.0","gmp":"separate sentiment-only observations","scenario_engine":"transparent probability-weighted arithmetic","recommendation":"provisional unless source rights, verified claims and calibrated validation gates pass"}

@router.post("/gmp-sentiment")
def gmp_sentiment(req:GmpRequest):
    now=NOW(); rows=[]
    for x in req.observations:
        age=max(0,(now-x.observed_at).total_seconds()/3600)
        rows.append({"source":x.source_name,"host":_host(x.source_url),"gmp_inr":x.gmp_inr,
                     "premium_pct":round(x.gmp_inr/x.issue_price*100,2),"observed_at":x.observed_at.isoformat(),
                     "age_hours":round(age,2),"fresh":age<=24,"rights_status":x.rights_status})
    values=[r["gmp_inr"] for r in rows if r["fresh"] and r["rights_status"] in {"PUBLIC_PERMITTED","LICENSED"}]
    hosts={r["host"] for r in rows if r["fresh"]}
    return {"company":req.company,"sentiment_only":True,"fresh_observation_count":len(values),
            "fresh_source_domains":len(hosts),"median_gmp_inr":median(values) if values else None,
            "dispersion_inr":round(max(values)-min(values),2) if len(values)>1 else None,
            "observations":rows,"decision_use":"Do not treat GMP as intrinsic valuation, guaranteed listing price or standalone APPLY trigger.",
            "confidence":"LOW" if len(values)<2 or len(hosts)<2 else "PROVISIONAL",
            "rights_warning":"Only permitted/licensed observations contribute to the summary."}

@router.post("/scenario-economics")
def scenario_economics(req:ScenarioRequest):
    lot_cost=req.issue_price*req.lot_size
    if lot_cost>req.capital_inr: capital=False
    else: capital=True
    rows=[]
    for s in req.scenarios:
        gross=(s.listing_price-req.issue_price)*req.lot_size
        net=gross-req.fees_per_lot_inr
        rows.append({"scenario":s.name,"probability":s.probability,"listing_price":s.listing_price,
                     "gross_pnl_inr":round(gross,2),"net_pnl_inr":round(net,2)})
    conditional=sum(x["probability"]*x["net_pnl_inr"] for x in rows)
    expected=conditional*req.allotment_probability if req.allotment_probability is not None else None
    return {"company":req.company,"lot_cost_inr":round(lot_cost,2),"capital_eligible":capital,
            "conditional_expected_pnl_inr":round(conditional,2),
            "allotment_probability":req.allotment_probability,
            "expected_pnl_inr":round(expected,2) if expected is not None else None,
            "scenarios":rows,"probabilities_are_user_supplied":True,
            "recommendation":"NOT_GENERATED_BY_SCENARIO_ARITHMETIC"}

@router.post("/underwriting-dossier")
def underwriting_dossier(payload:dict):
    """Validate dossier completeness without silently assigning analyst scores."""
    required={"company","as_of","issue_terms","financials","peers","evidence","scores"}
    missing=sorted(required-set(payload))
    if missing: raise HTTPException(422,detail={"missing_sections":missing})
    try:
        terms=IssueTerms(**payload["issue_terms"])
        financials=[Financials(**x) for x in payload["financials"]]
        peers=[Peer(**x) for x in payload["peers"]]
        evidence=[SourceObservation(**x) for x in payload["evidence"]]
    except Exception as e: raise HTTPException(422,detail=str(e))
    scores=payload["scores"]
    factors={"business_quality","financial_quality","valuation","governance","issue_structure","demand_and_positioning","listing_gain_setup"}
    score_gaps=sorted(factors-set(scores))
    invalid_scores={k:v for k,v in scores.items() if k in factors and (not isinstance(v,(int,float)) or not 0<=v<=5)}
    primary=sum(e.source_type in PRIMARY and e.capture_status=="CAPTURED" and e.rights_status in {"PUBLIC_PERMITTED","LICENSED"} for e in evidence)
    independent_hosts={_host(e.url) for e in evidence if e.source_type in INDEPENDENT and e.capture_status=="CAPTURED" and e.rights_status in {"PUBLIC_PERMITTED","LICENSED"}}
    unresolved=[e.claim for e in evidence if e.capture_status!="CLAIM_REVIEWED" or e.rights_status not in {"PUBLIC_PERMITTED","LICENSED"}]
    return {"company":payload["company"],"factor_score_coverage":round((len(factors)-len(score_gaps))/len(factors)*100,1),
            "missing_score_factors":score_gaps,"invalid_scores":invalid_scores,
            "primary_evidence_count":primary,"independent_source_domains":len(independent_hosts),
            "unresolved_evidence_count":len(unresolved),"unresolved_claims":unresolved[:30],
            "financial_periods":[x.period for x in financials],"audited_financial_periods":[x.period for x in financials if x.audited],
            "peer_count":len(peers),"issue_lot_cost_at_upper_band":round(terms.price_high*terms.lot_size,2),
            "fresh_issue_pct":round(terms.fresh_issue_cr/terms.issue_size_cr*100,1),
            "ofs_pct":round(terms.ofs_cr/terms.issue_size_cr*100,1),
            "status":"PROVISIONAL" if score_gaps or invalid_scores or primary<1 or len(independent_hosts)<1 or unresolved else "READY_FOR_MODEL_VALIDATION",
            "warning":"A complete schema is not proof of truth. Claim review, source-rights review and model validation are distinct gates."}

def calibration_metrics(rows):
    """Rows contain out-of-sample predicted probability and binary realized outcome."""
    if not rows: raise ValueError("No validation observations.")
    ps=[min(1-1e-9,max(1e-9,float(x["probability"]))) for x in rows]
    ys=[int(x["outcome"]) for x in rows]
    if any(y not in (0,1) for y in ys): raise ValueError("Outcome must be binary.")
    brier=sum((p-y)**2 for p,y in zip(ps,ys))/len(ys)
    logloss=-sum(y*math.log(p)+(1-y)*math.log(1-p) for p,y in zip(ps,ys))/len(ys)
    bins=[]
    for lo in (0,.2,.4,.6,.8):
        idx=[i for i,p in enumerate(ps) if lo<=p<lo+.2 or (lo==.8 and p==1)]
        if idx: bins.append({"bin":f"{lo:.1f}-{lo+.1f}","count":len(idx),
            "mean_predicted":sum(ps[i] for i in idx)/len(idx),"observed_rate":sum(ys[i] for i in idx)/len(idx)})
    return {"sample_size":len(rows),"brier_score":round(brier,5),"log_loss":round(logloss,5),
            "calibration_bins":bins,"validation_claim":"Only valid when rows are generated from chronological out-of-sample predictions."}

@router.post("/calibration-metrics")
def calibration_endpoint(payload:dict):
    rows=payload.get("observations",[])
    if len(rows)<30: return {"status":"INSUFFICIENT_SAMPLE","minimum_sample":30,"received":len(rows)}
    try: metrics=calibration_metrics(rows)
    except (ValueError,TypeError,KeyError) as e: raise HTTPException(422,detail=str(e))
    return {"status":"METRICS_ONLY_NOT_MODEL_APPROVAL",**metrics}

@router.get("/source-rights")
def source_rights():
    return {"default_policy":"DENY_UNTIL_REVIEWED","sources":[
        {"source":"NSE","host":"nseindia.com","rights_status":"UNREVIEWED","automated_ingestion_enabled":False},
        {"source":"BSE","host":"bseindia.com","rights_status":"UNREVIEWED","automated_ingestion_enabled":False},
        {"source":"SEBI","host":"sebi.gov.in","rights_status":"UNREVIEWED","automated_ingestion_enabled":False},
        {"source":"MCA","host":"mca.gov.in","rights_status":"UNREVIEWED","automated_ingestion_enabled":False},
        {"source":"Issuer offer documents","host":"issuer-specific","rights_status":"REVIEW_PER_DOCUMENT","automated_ingestion_enabled":False}],
        "policy":"Do not infer redistribution or automated extraction rights from public accessibility. Enable only after documented terms review."}
