"""MarketIntel IPO Intelligence V2: structured inputs, sentiment separation and calibrated decisions.

This module intentionally does not scrape restricted feeds or fabricate evidence.
It accepts source-attributed observations, computes transparent diagnostics and
fails closed when rights, provenance or calibration are missing.
"""
from __future__ import annotations
import json, math, os, sqlite3, re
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
        factors={"business_quality","financial_quality","valuation","governance","issue_structure","demand_and_positioning","listing_gain_setup"}
        source_types=PRIMARY|INDEPENDENT|{"MEDIA","OTHER"}
        if self.published_at.tzinfo is None or self.observed_at.tzinfo is None: raise ValueError("Evidence timestamps require timezone.")
        if self.published_at>self.observed_at or self.observed_at>NOW(): raise ValueError("Invalid evidence chronology.")
        if urlparse(self.url).scheme!="https": raise ValueError("Evidence must use HTTPS.")
        if self.rights_status not in {"PUBLIC_PERMITTED","LICENSED","PERSONAL_ONLY","PROHIBITED","UNKNOWN"}: raise ValueError("Invalid rights status.")
        if self.source_type not in source_types: raise ValueError("Unsupported evidence source type.")
        if self.factor not in factors: raise ValueError("Unsupported underwriting factor.")
        if self.capture_status not in {"UNVERIFIED","CAPTURED","CLAIM_REVIEWED","REJECTED"}: raise ValueError("Unsupported evidence review status.")
        if self.document_hash is not None and not re.fullmatch(r"[0-9a-fA-F]{64}",self.document_hash): raise ValueError("Document hash must be a SHA-256 hex digest.")
        if self.capture_status=="CLAIM_REVIEWED" and not self.document_hash: raise ValueError("Claim-reviewed evidence requires a document hash.")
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
        if idx: bins.append({"bin":f"{lo:.1f}-{lo + 0.2:.1f}","count":len(idx),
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


class LifecycleEvent(BaseModel):
    company:str=Field(min_length=2,max_length=180)
    ipo_id:str=Field(min_length=2,max_length=100)
    event_type:str
    occurred_at:datetime
    source_url:str
    source_rights:str="UNKNOWN"
    details:dict=Field(default_factory=dict)
    @model_validator(mode="after")
    def valid_event(self):
        if self.occurred_at.tzinfo is None or self.occurred_at>NOW(): raise ValueError("Lifecycle event timestamp must be timezone-aware and not future-dated.")
        if urlparse(self.source_url).scheme!="https": raise ValueError("Lifecycle source must use HTTPS.")
        allowed={"DRHP_FILED","RHP_FILED","PRICE_BAND_ANNOUNCED","ANCHOR_ALLOCATION","SUBSCRIPTION_SNAPSHOT","ISSUE_CLOSED","ALLOTMENT","LISTING","LOCKUP_EXPIRY","POST_LISTING_REVIEW","WITHDRAWN","POSTPONED"}
        if self.event_type not in allowed: raise ValueError("Unsupported IPO lifecycle event.")
        return self

@router.post("/lifecycle-event/validate")
def validate_lifecycle_event(event:LifecycleEvent):
    return {"company":event.company,"ipo_id":event.ipo_id,"event_type":event.event_type,
            "occurred_at":event.occurred_at.isoformat(),"event_accepted":True,
            "rights_permitted":event.source_rights in {"PUBLIC_PERMITTED","LICENSED"},
            "warning":"Validation only; durable event-ledger persistence and source verification are not implied."}

@router.post("/financial-and-valuation-metrics")
def financial_and_valuation_metrics(payload:dict):
    """Calculate transparent ratios from caller-supplied, source-linked inputs."""
    try:
        financials=[Financials(**x) for x in payload.get("financials",[])]
        peers=[Peer(**x) for x in payload.get("peers",[])]
        terms=IssueTerms(**payload["issue_terms"])
        market_cap=float(payload["post_issue_market_cap_cr"])
        enterprise_value=float(payload.get("enterprise_value_cr",market_cap))
    except Exception as e: raise HTTPException(422,detail=str(e))
    if len(financials)<2: raise HTTPException(422,detail="At least two financial periods are required.")
    if market_cap<=0 or enterprise_value<=0: raise HTTPException(422,detail="Market cap and enterprise value must be positive.")
    ordered=sorted(financials,key=lambda x:x.period)
    latest=ordered[-1]; prior=ordered[-2]
    growth=((latest.revenue_inr_cr/prior.revenue_inr_cr)-1)*100 if prior.revenue_inr_cr>0 else None
    ebitda_margin=(latest.ebitda_inr_cr/latest.revenue_inr_cr*100) if latest.ebitda_inr_cr is not None and latest.revenue_inr_cr else None
    pat_margin=(latest.pat_inr_cr/latest.revenue_inr_cr*100) if latest.pat_inr_cr is not None and latest.revenue_inr_cr else None
    cfo_pat=(latest.cfo_inr_cr/latest.pat_inr_cr) if latest.cfo_inr_cr is not None and latest.pat_inr_cr not in (None,0) else None
    fcf=(latest.cfo_inr_cr-latest.capex_inr_cr) if latest.cfo_inr_cr is not None and latest.capex_inr_cr is not None else None
    ev_sales=enterprise_value/latest.revenue_inr_cr if latest.revenue_inr_cr else None
    ev_ebitda=enterprise_value/latest.ebitda_inr_cr if latest.ebitda_inr_cr and latest.ebitda_inr_cr>0 else None
    peer_ev_sales=[p.ev_sales for p in peers if p.ev_sales is not None]
    peer_ev_ebitda=[p.ev_ebitda for p in peers if p.ev_ebitda is not None]
    return {"company":payload.get("company"),"periods":[x.period for x in ordered],
        "latest_period":latest.period,"revenue_growth_pct":round(growth,2) if growth is not None else None,
        "ebitda_margin_pct":round(ebitda_margin,2) if ebitda_margin is not None else None,
        "pat_margin_pct":round(pat_margin,2) if pat_margin is not None else None,
        "cfo_to_pat":round(cfo_pat,2) if cfo_pat is not None else None,
        "free_cash_flow_inr_cr":round(fcf,2) if fcf is not None else None,
        "net_debt_inr_cr":latest.net_debt_inr_cr,
        "enterprise_value_to_sales":round(ev_sales,2) if ev_sales is not None else None,
        "enterprise_value_to_ebitda":round(ev_ebitda,2) if ev_ebitda is not None else None,
        "peer_median_ev_sales":round(median(peer_ev_sales),2) if peer_ev_sales else None,
        "peer_median_ev_ebitda":round(median(peer_ev_ebitda),2) if peer_ev_ebitda else None,
        "fresh_issue_pct":round(terms.fresh_issue_cr/terms.issue_size_cr*100,2),
        "ofs_pct":round(terms.ofs_cr/terms.issue_size_cr*100,2),
        "peer_sample_size":len(peers),"calculation_status":"DESCRIPTIVE_ONLY",
        "caveats":["No automatic valuation verdict is generated.","Check accounting comparability, exceptional items, diluted share count and peer business mix.","Caller-supplied inputs must be reconciled to filed source documents."]}

@router.post("/walk-forward-validation")
def walk_forward_validation(payload:dict):
    """Validate chronological out-of-sample predictions; reject time leakage."""
    observations=payload.get("observations",[])
    if len(observations)<30:
        return {"status":"INSUFFICIENT_SAMPLE","minimum_sample":30,"received":len(observations)}
    test_start=datetime.fromisoformat(payload["test_start"].replace("Z","+00:00"))
    train_end=datetime.fromisoformat(payload["train_end"].replace("Z","+00:00"))
    if test_start.tzinfo is None or train_end.tzinfo is None or train_end>=test_start:
        raise HTTPException(422,detail="Training period must end before out-of-sample test period begins.")
    clean=[]
    for row in observations:
        decision=datetime.fromisoformat(row["decision_at"].replace("Z","+00:00"))
        outcome_at=datetime.fromisoformat(row["outcome_at"].replace("Z","+00:00"))
        if decision.tzinfo is None or outcome_at.tzinfo is None or decision>=outcome_at:
            raise HTTPException(422,detail="Invalid decision/outcome chronology.")
        if decision<test_start or outcome_at<test_start:
            raise HTTPException(422,detail="Observation is not wholly inside the declared out-of-sample period.")
        if row.get("model_version")!=payload.get("model_version"):
            raise HTTPException(422,detail="Mixed model versions are not permitted in one validation batch.")
        clean.append({"probability":row["probability"],"outcome":row["outcome"]})
    metrics=calibration_metrics(clean)
    return {"status":"OUT_OF_SAMPLE_METRICS_ONLY","model_version":payload.get("model_version"),
            "train_end":train_end.isoformat(),"test_start":test_start.isoformat(),
            "test_end":max(datetime.fromisoformat(x["outcome_at"].replace("Z","+00:00")) for x in observations).isoformat(),
            **metrics,"model_approval":"NOT_GRANTED"}


class DecisionRequest(BaseModel):
    company:str
    stage:str
    issue_price_high:float=Field(gt=0)
    lot_size:int=Field(gt=0)
    capital_inr:float=Field(gt=0)
    scores:dict[str,float]
    evidence:list[SourceObservation]=Field(min_length=2,max_length=100)
    critical_gaps:list[str]=Field(default_factory=list)
    unresolved_contrary_evidence:list[str]=Field(default_factory=list)
    qib_x:float|None=Field(default=None,ge=0)
    qib_observed_at:datetime|None=None
    qib_source_url:str=""
    @model_validator(mode="after")
    def validate_decision(self):
        expected={"UPCOMING","OPEN_PRE_SUBSCRIPTION","OPEN_DAY1","OPEN_DAY2","OPEN_FINAL","CLOSED_PRELISTING"}
        if self.stage not in expected: raise ValueError("Unsupported IPO stage.")
        factors={"business_quality","financial_quality","valuation","governance","issue_structure","demand_and_positioning","listing_gain_setup"}
        if set(self.scores)!=factors: raise ValueError("All seven underwriting factors must be supplied.")
        if any(not 0<=v<=5 for v in self.scores.values()): raise ValueError("Factor scores must be between 0 and 5.")
        qib_fields=(self.qib_x is not None,self.qib_observed_at is not None,bool(self.qib_source_url))
        if any(qib_fields) and not all(qib_fields):
            raise ValueError("QIB multiple, timestamp and official source URL must be supplied together.")
        if self.qib_observed_at and (self.qib_observed_at.tzinfo is None or self.qib_observed_at>NOW()):
            raise ValueError("QIB timestamp must be timezone-aware and not future-dated.")
        if self.qib_source_url and (urlparse(self.qib_source_url).scheme!="https" or _host(self.qib_source_url) not in {"nseindia.com","bseindia.com"}):
            raise ValueError("QIB source must be official NSE/BSE HTTPS.")
        return self

@router.post("/decision")
def ipo_decision(req:DecisionRequest):
    weights={"business_quality":15,"financial_quality":15,"valuation":20,"governance":15,
             "issue_structure":10,"demand_and_positioning":10,"listing_gain_setup":15}
    score=round(sum(req.scores[k]/5*weights[k] for k in weights),1)
    lot_cost=req.issue_price_high*req.lot_size
    captured=[e for e in req.evidence if e.capture_status=="CLAIM_REVIEWED" and e.document_hash and e.rights_status in {"PUBLIC_PERMITTED","LICENSED"}]
    primary=[e for e in captured if e.source_type in PRIMARY]
    primary_hosts={_host(e.url) for e in primary}
    independent_hosts={_host(e.url) for e in captured if e.source_type in INDEPENDENT}
    covered_factors={e.factor for e in captured}
    required_factors=set(req.scores)
    evidence_gaps=[]
    if not primary: evidence_gaps.append("No captured and claim-reviewed primary source.")
    if not independent_hosts: evidence_gaps.append("No captured and claim-reviewed independent source.")
    if not (independent_hosts-primary_hosts): evidence_gaps.append("Independent evidence must come from a domain distinct from primary evidence.")
    if required_factors-covered_factors: evidence_gaps.append("Missing claim-reviewed evidence for factors: "+", ".join(sorted(required_factors-covered_factors)))
    if any(e.capture_status!="CLAIM_REVIEWED" or e.rights_status not in {"PUBLIC_PERMITTED","LICENSED"} for e in req.evidence):
        evidence_gaps.append("One or more evidence items are unreviewed or lack permitted rights.")
    if req.critical_gaps: evidence_gaps.extend(req.critical_gaps)
    hard_weak=[k for k in ("financial_quality","valuation","governance","listing_gain_setup") if req.scores[k]<2]
    qib_age=None
    if req.qib_observed_at: qib_age=(NOW()-req.qib_observed_at).total_seconds()/3600
    qib_fresh=qib_age is not None and 0<=qib_age<=24 and req.qib_x is not None
    if evidence_gaps:
        verdict="INSUFFICIENT EVIDENCE"
        reason="Resolve evidence and rights gaps before underwriting can be decision-grade."
    elif lot_cost>req.capital_inr:
        verdict="AVOID — LOT EXCEEDS CAPITAL"
        reason="One lot exceeds the declared capital."
    elif hard_weak:
        verdict="AVOID"
        reason="Critical underwriting weaknesses: "+", ".join(hard_weak)
    elif not (os.getenv("MARKETINTEL_IPO_MODEL_STATUS","NOT_VALIDATED").upper()=="APPROVED" and os.getenv("MARKETINTEL_IPO_MODEL_VERSION","").strip() and os.getenv("MARKETINTEL_IPO_MODEL_VALIDATION_REF","").strip()):
        verdict="PROVISIONAL — NO APPLY SIGNAL"
        reason="No server-approved, versioned out-of-sample model validation is configured. Client-supplied approval claims are not accepted."
    elif req.unresolved_contrary_evidence:
        verdict="WAIT / REASSESS"
        reason="Material contrary evidence remains unresolved."
    elif req.stage in {"OPEN_DAY1","OPEN_DAY2","OPEN_FINAL"} and not qib_fresh:
        verdict="WAIT / REASSESS"
        reason="A fresh official QIB snapshot is required while the issue is open."
    elif req.stage in {"OPEN_DAY1","OPEN_DAY2","OPEN_FINAL"} and req.qib_x is not None and req.qib_x<0.5:
        verdict="AVOID"
        reason="Institutional demand is below the minimum policy threshold."
    elif score>=78:
        verdict="APPLY"
        reason="All evidence, risk, demand and approved-model gates pass."
    elif score>=68:
        verdict="APPLY SPECULATIVELY"
        reason="Approved model and evidence gates pass, but composite underwriting strength is moderate."
    elif score>=55:
        verdict="WAIT / REASSESS"
        reason="Composite underwriting strength is below application threshold."
    else:
        verdict="AVOID"
        reason="Composite underwriting score is below minimum threshold."
    return {"company":req.company,"stage":req.stage,"recommendation":verdict,"score":score,
            "factor_scores":req.scores,"lot_cost_inr":round(lot_cost,2),"capital_eligible":lot_cost<=req.capital_inr,
            "primary_reviewed_evidence":len(primary),"independent_reviewed_domains":len(independent_hosts),
            "qib_fresh_within_24h":qib_fresh,"qib_age_hours":round(qib_age,2) if qib_age is not None else None,
            "evidence_gaps":evidence_gaps,"hard_weaknesses":hard_weak,
            "unresolved_contrary_evidence":req.unresolved_contrary_evidence,
            "model_validation_status":os.getenv("MARKETINTEL_IPO_MODEL_STATUS","NOT_VALIDATED").upper(),
            "model_version":os.getenv("MARKETINTEL_IPO_MODEL_VERSION") or None,
            "model_validation_reference":os.getenv("MARKETINTEL_IPO_MODEL_VALIDATION_REF") or None,
            "gmp_policy":"GMP is not used as a standalone recommendation trigger or intrinsic valuation input.",
            "live_market_price_required":False,"application_submitted":False}
