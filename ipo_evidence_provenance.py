"""Capture IPO source provenance; retrieval is not claim verification."""
import hashlib, ipaddress, os, socket, sqlite3
from datetime import datetime, timezone
from html.parser import HTMLParser
from urllib.parse import urlparse
import requests
from fastapi import APIRouter
from pydantic import BaseModel, Field, HttpUrl
router=APIRouter(prefix="/api/ipo/evidence",tags=["IPO Evidence Provenance"])
MAX_BYTES=1_500_000
DEFAULT_HOSTS={"nseindia.com","bseindia.com","sebi.gov.in","mca.gov.in"}
class Item(BaseModel):
    url: HttpUrl
    claim: str=Field(min_length=8,max_length=500)
    factor: str=Field(min_length=3,max_length=80)
class CaptureRequest(BaseModel):
    items: list[Item]=Field(min_length=1,max_length=12)
class Extractor(HTMLParser):
    def __init__(self): super().__init__(); self.parts=[]; self.skip=0
    def handle_starttag(self,t,a):
        if t in {"script","style","noscript","svg"}: self.skip+=1
    def handle_endtag(self,t):
        if t in {"script","style","noscript","svg"} and self.skip: self.skip-=1
    def handle_data(self,d):
        if not self.skip and d.strip(): self.parts.append(d.strip())
def allowed_hosts():
    raw=os.getenv("MARKETINTEL_EVIDENCE_ALLOWED_HOSTS","")
    return {x.strip().lower().lstrip(".") for x in raw.split(",") if x.strip()} or DEFAULT_HOSTS
def validate_target(url,allowed):
    p=urlparse(url); host=(p.hostname or "").lower().rstrip(".")
    if p.scheme!="https" or not host or p.username or p.password: raise ValueError("Only credential-free HTTPS URLs are accepted.")
    matches=[d for d in allowed if host==d or host.endswith("."+d)]
    if not matches: raise ValueError("Host is not on MARKETINTEL_EVIDENCE_ALLOWED_HOSTS.")
    try: records=socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)
    except OSError as e: raise ValueError("DNS resolution failed.") from e
    ips={r[4][0] for r in records}
    if not ips or any(not ipaddress.ip_address(x).is_global for x in ips): raise ValueError("Host resolves to a non-public IP.")
    return max(matches,key=len)
def persist(row):
    url=os.getenv("DATABASE_URL","").strip()
    if url:
        import psycopg
        with psycopg.connect(url,sslmode="require") as c:
            c.execute("""CREATE TABLE IF NOT EXISTS ipo_evidence_observations(
            id BIGSERIAL PRIMARY KEY,captured_at TIMESTAMPTZ NOT NULL,source_url TEXT NOT NULL,
            canonical_host TEXT NOT NULL,content_sha256 TEXT NOT NULL,content_type TEXT NOT NULL,
            claim TEXT NOT NULL,factor TEXT NOT NULL,excerpt TEXT NOT NULL,review_status TEXT NOT NULL)""")
            c.execute("""INSERT INTO ipo_evidence_observations
            (captured_at,source_url,canonical_host,content_sha256,content_type,claim,factor,excerpt,review_status)
            VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (row["captured_at"],row["source_url"],row["canonical_host"],row["content_sha256"],
             row["content_type"],row["claim"],row["factor"],row["excerpt"],row["review_status"]))
    else:
        with sqlite3.connect(os.getenv("MARKETINTEL_DB","marketintel_v12.db")) as c:
            c.execute("""CREATE TABLE IF NOT EXISTS ipo_evidence_observations(
            id INTEGER PRIMARY KEY AUTOINCREMENT,captured_at TEXT NOT NULL,source_url TEXT NOT NULL,
            canonical_host TEXT NOT NULL,content_sha256 TEXT NOT NULL,content_type TEXT NOT NULL,
            claim TEXT NOT NULL,factor TEXT NOT NULL,excerpt TEXT NOT NULL,review_status TEXT NOT NULL)""")
            c.execute("""INSERT INTO ipo_evidence_observations
            (captured_at,source_url,canonical_host,content_sha256,content_type,claim,factor,excerpt,review_status)
            VALUES(?,?,?,?,?,?,?,?,?)""",
            (row["captured_at"],row["source_url"],row["canonical_host"],row["content_sha256"],
             row["content_type"],row["claim"],row["factor"],row["excerpt"],row["review_status"]))
def capture_one(item,allowed):
    url=str(item.url); group=validate_target(url,allowed)
    try: r=requests.get(url,timeout=(4,12),allow_redirects=False,stream=True,headers={"User-Agent":"MarketIntel-EvidenceBot/1.0"})
    except requests.RequestException as e: raise ValueError("Fetch failed: "+type(e).__name__) from e
    if r.status_code in {301,302,303,307,308}: r.close(); raise ValueError("Redirect blocked; submit final official URL.")
    if r.status_code!=200: status=r.status_code; r.close(); raise ValueError(f"HTTP {status}; capture rejected.")
    ct=r.headers.get("Content-Type","").split(";")[0].lower()
    if not any(x in ct for x in ("html","pdf","text/plain","application/json","text/csv","xml")): r.close(); raise ValueError("Unsupported content type.")
    chunks=[]; size=0
    try:
        for chunk in r.iter_content(65536):
            if chunk:
                size+=len(chunk)
                if size>MAX_BYTES: raise ValueError("Document exceeds 1.5 MB capture limit.")
                chunks.append(chunk)
    finally: r.close()
    body=b"".join(chunks)
    if not body: raise ValueError("Empty source document.")
    excerpt=""
    if "html" in ct:
        p=Extractor(); p.feed(body.decode("utf-8",errors="replace")); excerpt=" ".join(p.parts)[:1200]
    elif any(x in ct for x in ("text/","json","xml")): excerpt=body.decode("utf-8",errors="replace")[:1200]
    row={"captured_at":datetime.now(timezone.utc).isoformat(),"source_url":url,"canonical_host":group,
         "content_sha256":hashlib.sha256(body).hexdigest(),"content_type":ct,"claim":item.claim,
         "factor":item.factor,"excerpt":excerpt,"review_status":"FETCHED_NEEDS_HUMAN_CLAIM_REVIEW"}
    persist(row)
    return row|{"human_review_required":True,"claim_verified":False}
@router.post("/capture")
def capture(req:CaptureRequest):
    from fastapi import HTTPException
    if os.getenv("MARKETINTEL_EVIDENCE_CAPTURE_ENABLED","false").lower()!="true":
        raise HTTPException(status_code=503,detail="Evidence capture disabled until pinned-egress SSRF controls and source-rights review are completed.")
    allow=allowed_hosts(); ok=[]; rejected=[]
    for item in req.items:
        try: ok.append(capture_one(item,allow))
        except ValueError as e: rejected.append({"url":str(item.url),"claim":item.claim,"error":str(e)})
    domains=sorted({x["canonical_host"] for x in ok})
    return {"engine":"IPO Evidence Provenance V1","captured_count":len(ok),"rejected_count":len(rejected),
    "source_domains":domains,"independent_source_domains_captured":len(domains),"observations":ok,"rejections":rejected,
    "policy":"Fetch and hash prove retrievability/integrity only, not claim truth or source independence. Human review remains mandatory."}
@router.get("/health")
def health():
    return {"status":"ready","capture":"allowlisted HTTPS, public-IP DNS validation, redirects blocked, 1.5 MB limit",
    "claim_verification":"HUMAN_REVIEW_REQUIRED","limitations":["PDF is hash-captured but not parsed","claims are not automatically verified","domain independence is a coarse grouping"]}
