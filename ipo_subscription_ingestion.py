"""Official IPO subscription snapshot ingestion.

Polling is opt-in through explicitly configured official JSON URLs. No guessed
exchange endpoints or third-party GMP feeds are used. Unrecognised schemas fail closed.
"""
from __future__ import annotations
import hashlib,json,os,sqlite3,ipaddress,socket
from datetime import datetime,timezone

from urllib.parse import urlparse
import requests
from fastapi import APIRouter,HTTPException
from pydantic import BaseModel,Field,model_validator
router=APIRouter(prefix="/api/ipo/subscriptions",tags=["IPO official subscription ingestion"])
OFFICIAL_HOSTS={"nseindia.com","nseindia.in","bseindia.com","bsesme.com"}
class SubscriptionRecord(BaseModel):
 issuer:str=Field(min_length=2,max_length=180)
 issue_id:str=Field(min_length=1,max_length=120)
 stage:str=Field(pattern="^(DAY1|DAY2|DAY3|FINAL)$")
 qib_x:float|None=Field(default=None,ge=0)
 nii_x:float|None=Field(default=None,ge=0)
 retail_x:float|None=Field(default=None,ge=0)
 observed_at:str
 source_url:str
 source_record_id:str|None=None
 @model_validator(mode="after")
 def validate_record(self):
  dt=datetime.fromisoformat(self.observed_at.replace("Z","+00:00"))
  if dt.tzinfo is None or dt>datetime.now(timezone.utc): raise ValueError("observed_at must be timezone-aware and not future-dated")
  p=urlparse(self.source_url); host=(p.hostname or "").lower().rstrip(".")
  if p.scheme!="https" or not any(host==d or host.endswith("."+d) for d in OFFICIAL_HOSTS):
   raise ValueError("Subscription source must be an official NSE/BSE HTTPS URL.")
  if all(v is None for v in (self.qib_x,self.nii_x,self.retail_x)): raise ValueError("At least one category subscription multiple is required.")
  return self

def _connect():
 url=os.getenv("DATABASE_URL","").strip()
 if url:
  import psycopg
  from psycopg.rows import dict_row
  return psycopg.connect(url,sslmode="require",row_factory=dict_row)
 return sqlite3.connect(os.getenv("MARKETINTEL_DB","marketintel_v12.db"))

def _save(record):
 payload=record.model_dump(); key=hashlib.sha256((record.issuer.lower()+"|"+record.issue_id+"|"+record.stage+"|"+record.observed_at+"|"+record.source_url).encode()).hexdigest()
 c=_connect()
 try:
  with c:
   pg=not isinstance(c,sqlite3.Connection)
   c.execute("""CREATE TABLE IF NOT EXISTS ipo_subscription_observations(
    observation_id TEXT PRIMARY KEY,issuer TEXT NOT NULL,issue_id TEXT NOT NULL,stage TEXT NOT NULL,
    qib_x DOUBLE PRECISION,nii_x DOUBLE PRECISION,retail_x DOUBLE PRECISION,observed_at TEXT NOT NULL,
    source_url TEXT NOT NULL,source_record_id TEXT,raw_json TEXT NOT NULL)""")
   sql="""INSERT INTO ipo_subscription_observations
    (observation_id,issuer,issue_id,stage,qib_x,nii_x,retail_x,observed_at,source_url,source_record_id,raw_json)
    VALUES(?,?,?,?,?,?,?,?,?,?,?) ON CONFLICT(observation_id) DO NOTHING"""
   c.execute(sql.replace("?","%s") if pg else sql,
    (key,record.issuer,record.issue_id,record.stage,record.qib_x,record.nii_x,record.retail_x,
     record.observed_at,record.source_url,record.source_record_id,json.dumps(payload)))
 finally:
  c.close()
 return key

def _validate_official_url(url):
 p=urlparse(url); host=(p.hostname or "").lower().rstrip(".")
 if p.scheme!="https" or not any(host==d or host.endswith("."+d) for d in OFFICIAL_HOSTS):
  raise ValueError("non-official HTTPS source")
 try: ips={x[4][0] for x in socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)}
 except OSError as exc: raise ValueError("source DNS resolution failed") from exc
 if not ips or any(not ipaddress.ip_address(x).is_global for x in ips): raise ValueError("source resolves to non-public IP")
 return host

def _configured_sources():
 raw=os.getenv("MARKETINTEL_IPO_SUBSCRIPTION_JSON_URLS","")
 return [x.strip() for x in raw.split(",") if x.strip()]

def _parse_row(row,source_url):
 def pick(*keys):
  for key in keys:
   if row.get(key) not in (None,"","-"): return row[key]
  return None
 return SubscriptionRecord(
  issuer=pick("issuer","companyName","company_name","company"),
  issue_id=str(pick("issue_id","issueId","symbol","securityCode") or ""),
  stage=str(pick("stage","day") or "").upper().replace("DAY 1","DAY1").replace("DAY 2","DAY2").replace("DAY 3","DAY3").replace("CLOSING","FINAL"),
  qib_x=pick("qib_x","qibSubscription","qib"),
  nii_x=pick("nii_x","niiSubscription","nii","hni"),
  retail_x=pick("retail_x","retailSubscription","retail","rII"),
  observed_at=pick("observed_at","timestamp","lastUpdated","asOf"),
  source_url=source_url,source_record_id=str(pick("recordId","issueId") or "") or None)

@router.post("/ingest")
def ingest_subscription(req:SubscriptionRecord):
 key=_save(req)
 return {"status":"STORED","observation_id":key,"record":req.model_dump(),"source_verification":"OFFICIAL_HOST_AND_SCHEMA_VALIDATED_NOT_EXCHANGE_SIGNATURE_VERIFIED"}

@router.post("/poll-configured")
def poll_configured():
 sources=_configured_sources()
 if not sources: return {"status":"NOT_CONFIGURED","polled":0,"accepted":0,"rejected":0,
  "required_configuration":"MARKETINTEL_IPO_SUBSCRIPTION_JSON_URLS","note":"No exchange subscription endpoint is assumed. Configure only a reviewed public NSE/BSE JSON URL."}
 accepted=[];rejected=[]
 for url in sources:
  try: _validate_official_url(url)
  except ValueError as exc:
   rejected.append({"url":url,"reason":str(exc)});continue
  try:
   r=requests.get(url,timeout=(4,12),allow_redirects=False,headers={"User-Agent":"MarketIntel-IPO-Subscription/1.0","Accept":"application/json"})
   if r.status_code in {301,302,303,307,308}: raise ValueError("redirect blocked")
   r.raise_for_status()
   if len(r.content)>4_000_000: raise ValueError("response exceeds 4 MB limit")
   if "json" not in r.headers.get("Content-Type","").lower(): raise ValueError("response is not JSON")
   data=r.json()
   rows=data if isinstance(data,list) else next((data[k] for k in ("data","records","issues","results") if isinstance(data,dict) and isinstance(data.get(k),list)),None)
   if rows is None: raise ValueError("unrecognised exchange JSON schema")
   count=0
   for row in rows:
    if not isinstance(row,dict): continue
    try:
     record=_parse_row(row,url); key=_save(record);accepted.append({"observation_id":key,"issuer":record.issuer,"stage":record.stage});count+=1
    except Exception as exc: rejected.append({"url":url,"reason":"row rejected: "+type(exc).__name__})
   if count==0: rejected.append({"url":url,"reason":"no valid subscription rows"})
  except Exception as exc: rejected.append({"url":url,"reason":type(exc).__name__+": "+str(exc)[:180]})
 return {"status":"PARTIAL" if accepted and rejected else "OK" if accepted else "DEGRADED","polled":len(sources),
  "accepted":len(accepted),"rejected":len(rejected),"observations":accepted,"rejections":rejected,
  "policy":"Only configured official exchange JSON sources are polled; no unofficial GMP or third-party subscription source is accepted."}

@router.get("/latest/{issue_id}")
def latest_subscription(issue_id:str):
 c=_connect()
 try:
  if isinstance(c,sqlite3.Connection): c.row_factory=sqlite3.Row
  sql="SELECT issuer,issue_id,stage,qib_x,nii_x,retail_x,observed_at,source_url,source_record_id FROM ipo_subscription_observations WHERE issue_id=? ORDER BY observed_at DESC"
  cur=c.execute(sql if isinstance(c,sqlite3.Connection) else sql.replace("?","%s"),(issue_id,))
  rows=cur.fetchall()
 finally:
  c.close()
 if not rows: return {"status":"NO_OBSERVATIONS","issue_id":issue_id}
 values=[dict(r) for r in rows]
 return {"status":"OBSERVATIONS_AVAILABLE","issue_id":issue_id,"observations":values}

@router.get("/health")
def subscription_health():
 return {"status":"ready","configured_sources":len(_configured_sources()),"source_policy":"official NSE/BSE HTTPS JSON only","official_source_directory":"https://www.sebi.gov.in/Curation_Links_for_Securities_Market_Data.html",
  "polling":"CONFIGURATION_REQUIRED","schema":"strict; unknown records rejected","gmp":"NOT_ACCEPTED"}
