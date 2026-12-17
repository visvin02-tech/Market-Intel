"""Official IPO filing retrieval, PDF text extraction and page-level evidence candidates.

Retrieval and text extraction do not verify claims. Extracted figures are candidates
requiring reconciliation to the filed document and audit notes before scoring.
"""
from __future__ import annotations
import hashlib, ipaddress, os, re, socket, sqlite3
from datetime import datetime, timezone
from urllib.parse import urlparse
import requests
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, HttpUrl
from ipo_feed import fetch_exchange_feed
router=APIRouter(prefix="/api/ipo/filings",tags=["IPO official filing ingestion"])
MAX_BYTES=20_000_000
MAX_PAGES=500
MAX_TEXT_CHARS=500_000
DEFAULT_HOSTS={"nseindia.com","nseindia.in","bseindia.com","bsesme.com","sebi.gov.in"}
METRIC_PATTERNS={
 "revenue":r"(?i)\b(revenue from operations|total income|revenue)\b",
 "ebitda":r"(?i)\b(ebitda|earnings before interest,? tax,? depreciation and amorti[sz]ation)\b",
 "profit_after_tax":r"(?i)\b(profit for the year|profit after tax|net profit)\b",
 "operating_cash_flow":r"(?i)\b(net cash (?:generated from|used in) operating activities|cash flow from operating activities)\b",
 "total_borrowings":r"(?i)\b(total borrowings|borrowings|total debt)\b",
 "net_worth":r"(?i)\b(net worth|total equity)\b",
}
class FilingRequest(BaseModel):
 issuer: str=Field(min_length=2,max_length=180)
 filing_type: str=Field(pattern="^(DRHP|RHP|ADDENDUM|ANNUAL_REPORT|OTHER)$")
 url: HttpUrl
 published_at: str|None=None
 def validate_published(self):
  if self.published_at:
   dt=datetime.fromisoformat(self.published_at.replace("Z","+00:00"))
   if dt.tzinfo is None or dt>datetime.now(timezone.utc): raise ValueError("published_at must be timezone-aware and not future-dated")
  return self

def _allowed_hosts():
 raw=os.getenv("MARKETINTEL_IPO_FILING_ALLOWED_HOSTS","")
 return {x.strip().lower().lstrip(".") for x in raw.split(",") if x.strip()} or DEFAULT_HOSTS

def _validate_url(url):
 p=urlparse(url); host=(p.hostname or "").lower().rstrip(".")
 if p.scheme!="https" or not host or p.username or p.password: raise ValueError("Only credential-free HTTPS filing URLs are accepted.")
 allowed=_allowed_hosts()
 if not any(host==d or host.endswith("."+d) for d in allowed): raise ValueError("Filing host is not allowlisted. Configure MARKETINTEL_IPO_FILING_ALLOWED_HOSTS after source review.")
 try: addresses=socket.getaddrinfo(host,443,type=socket.SOCK_STREAM)
 except OSError as exc: raise ValueError("Filing host DNS resolution failed.") from exc
 if not addresses or any(not ipaddress.ip_address(a[4][0]).is_global for a in addresses): raise ValueError("Filing host resolves to a non-public IP.")
 return host

def _connect():
 url=os.getenv("DATABASE_URL","").strip()
 if url:
  import psycopg
  from psycopg.rows import dict_row
  return psycopg.connect(url,sslmode="require",row_factory=dict_row)
 c=sqlite3.connect(os.getenv("MARKETINTEL_DB","marketintel_v12.db"))
 return c

def _persist(row):
 c=_connect()
 try:
  with c:
   pg=not isinstance(c,sqlite3.Connection)
   c.execute("""CREATE TABLE IF NOT EXISTS ipo_filing_documents(
    document_id TEXT PRIMARY KEY,issuer TEXT NOT NULL,filing_type TEXT NOT NULL,
    source_url TEXT NOT NULL,source_host TEXT NOT NULL,captured_at TEXT NOT NULL,
    published_at TEXT,content_sha256 TEXT NOT NULL,page_count INTEGER NOT NULL,
    extracted_text TEXT NOT NULL,extraction_status TEXT NOT NULL)""")
   sql="""INSERT INTO ipo_filing_documents
    (document_id,issuer,filing_type,source_url,source_host,captured_at,published_at,content_sha256,page_count,extracted_text,extraction_status)
    VALUES(?,?,?,?,?,?,?,?,?,?,?)
    ON CONFLICT(document_id) DO UPDATE SET captured_at=excluded.captured_at,
    content_sha256=excluded.content_sha256,page_count=excluded.page_count,
    extracted_text=excluded.extracted_text,extraction_status=excluded.extraction_status"""
   c.execute(sql.replace("?","%s") if pg else sql,
    (row["document_id"],row["issuer"],row["filing_type"],row["source_url"],row["source_host"],
     row["captured_at"],row.get("published_at"),row["content_sha256"],row["page_count"],
     row["extracted_text"],row["extraction_status"]))
 finally:
  c.close()


@router.post("/ingest-discovered")
def ingest_discovered_filings():
 feed=fetch_exchange_feed(force=True)
 records=feed.get("records") or []
 ingested=[]; skipped=[]; rejected=[]
 for row in records:
  url=row.get("offer_document_url")
  if not url:
   skipped.append({"issuer":row.get("name"),"reason":"exchange feed has no offer-document URL"})
   continue
  try:
   result=ingest_filing(FilingRequest(issuer=str(row.get("name") or "Unknown issuer"),
    filing_type="OTHER",url=url))
   ingested.append({"issuer":result["issuer"],"document_id":result["document_id"],
    "content_sha256":result["content_sha256"],"page_count":result["page_count"],
    "extraction_status":result["extraction_status"]})
  except Exception as exc:
   rejected.append({"issuer":row.get("name"),"url":str(url),"reason":getattr(exc,"detail",type(exc).__name__)})
 return {"status":"PARTIAL" if ingested and (skipped or rejected) else "OK" if ingested else "NO_FILINGS_INGESTED",
  "feed_status":feed.get("status"),"discovered":len(records),"ingested":len(ingested),
  "skipped":len(skipped),"rejected":len(rejected),"ingested_filings":ingested,
  "skipped_filings":skipped,"rejected_filings":rejected,
  "policy":"Only document URLs supplied by the exchange discovery feed are attempted; host allowlisting, PDF validation and manual claim review still apply."}

@router.get("/{document_id}")
def get_filing_document(document_id:str):
 c=_connect()
 try:
  if not isinstance(c,sqlite3.Connection):
   cur=c.execute("SELECT document_id,issuer,filing_type,source_url,source_host,captured_at,published_at,content_sha256,page_count,extracted_text,extraction_status FROM ipo_filing_documents WHERE document_id=%s",(document_id,))
  else:
   cur=c.execute("SELECT document_id,issuer,filing_type,source_url,source_host,captured_at,published_at,content_sha256,page_count,extracted_text,extraction_status FROM ipo_filing_documents WHERE document_id=?",(document_id,))
  row=cur.fetchone()
 finally:
  c.close()
 if not row: raise HTTPException(status_code=404,detail="Filing document not found.")
 return dict(row)|{"claims_verified":False,"manual_reconciliation_required":True}
