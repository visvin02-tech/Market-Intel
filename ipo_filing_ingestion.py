"""Official IPO filing retrieval, PDF text extraction and page-level evidence candidates.

Retrieval and text extraction do not verify claims. Extracted figures are candidates
requiring reconciliation to the filed document and audit notes before scoring.
"""
from __future__ import annotations
import hashlib, ipaddress, os, re, socket, sqlite3
from datetime import datetime, timezone
from html import escape
from urllib.parse import urlparse
import requests
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, HttpUrl
router=APIRouter(prefix="/api/ipo/filings",tags=["IPO official filing ingestion"])
MAX_BYTES=20_000_000
MAX_PAGES=500
MAX_TEXT_CHARS=500_000
DEFAULT_HOSTS={"nseindia.com","bseindia.com","sebi.gov.in"}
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
  return psycopg.connect(url,sslmode="require")
 c=sqlite3.connect(os.getenv("MARKETINTEL_DB","marketintel_v12.db"))
 return c

def _persist(row):
 with _connect() as c:
  c.execute("""CREATE TABLE IF NOT EXISTS ipo_filing_documents(
   document_id TEXT PRIMARY KEY, issuer TEXT NOT NULL, filing_type TEXT NOT NULL,
   source_url TEXT NOT NULL, source_host TEXT NOT NULL, captured_at TEXT NOT NULL,
   published_at TEXT, content_sha256 TEXT NOT NULL, page_count INTEGER NOT NULL,
   extracted_text TEXT NOT NULL, extraction_status TEXT NOT NULL)""")
  c.execute("""INSERT INTO ipo_filing_documents
   (document_id,issuer,filing_type,source_url,source_host,captured_at,published_at,content_sha256,page_count,extracted_text,extraction_status)
   VALUES(?,?,?,?,?,?,?,?,?,?,?)
   ON CONFLICT(document_id) DO UPDATE SET captured_at=excluded.captured_at,
   content_sha256=excluded.content_sha256,page_count=excluded.page_count,
   extracted_text=excluded.extracted_text,extraction_status=excluded.extraction_status""",
   (row["document_id"],row["issuer"],row["filing_type"],row["source_url"],row["source_host"],
    row["captured_at"],row.get("published_at"),row["content_sha256"],row["page_count"],
    row["extracted_text"],row["extraction_status"]))

def _extract_pdf(body):
 try:
  from pypdf import PdfReader
  import io
  reader=PdfReader(io.BytesIO(body),strict=False)
  if len(reader.pages)>MAX_PAGES: raise ValueError("PDF exceeds 500-page extraction limit.")
  pages=[]
  for i,page in enumerate(reader.pages,1):
   text=page.extract_text() or ""
   if text.strip(): pages.append({"page":i,"text":text[:12000]})
  full="\n".join(f"[PAGE {p['page']}]\n{p['text']}" for p in pages)[:MAX_TEXT_CHARS]
  return len(reader.pages),pages,full
 except ImportError as exc: raise RuntimeError("pypdf dependency is not installed.") from exc

def _metric_candidates(pages):
 found=[]
 for metric,pattern in METRIC_PATTERNS.items():
  for page in pages:
   lines=page["text"].splitlines()
   for i,line in enumerate(lines):
    if re.search(pattern,line):
     context=" | ".join(x.strip() for x in lines[max(0,i-1):min(len(lines),i+3)] if x.strip())
     nums=re.findall(r"(?<![A-Za-z])(?:₹|Rs\.?\s*)?\(?-?\d[\d,]*(?:\.\d+)?\)?",context)
     found.append({"metric":metric,"page":page["page"],"context":context[:700],"numeric_tokens":nums[:12],"status":"CANDIDATE_REQUIRES_MANUAL_RECONCILIATION"})
     if len(found)>=250: return found
 return found

@router.post("/ingest")
def ingest_filing(req:FilingRequest):
 try:
  if req.published_at:
   stamp=datetime.fromisoformat(req.published_at.replace("Z","+00:00"))
   if stamp.tzinfo is None or stamp>datetime.now(timezone.utc): raise ValueError("published_at must be timezone-aware and not future-dated")
  host=_validate_url(str(req.url))
  response=requests.get(str(req.url),timeout=(5,25),allow_redirects=False,stream=True,
   headers={"User-Agent":"MarketIntel-Official-Filing-Reader/1.0","Accept":"application/pdf"})
  if response.status_code in {301,302,303,307,308}: response.close(); raise ValueError("Redirect blocked; submit the final official filing URL.")
  if response.status_code!=200: status=response.status_code; response.close(); raise ValueError(f"Filing server returned HTTP {status}.")
  content_type=response.headers.get("Content-Type","").split(";")[0].lower()
  chunks=[]; size=0
  try:
   for chunk in response.iter_content(65536):
    if chunk:
     size+=len(chunk)
     if size>MAX_BYTES: raise ValueError("Filing exceeds 20 MB limit.")
     chunks.append(chunk)
  finally: response.close()
  body=b"".join(chunks)
  if not body.startswith(b"%PDF-"): raise ValueError("Response is not a PDF; HTML/JSON pages are not accepted as filings.")
  page_count,pages,full=_extract_pdf(body)
  digest=hashlib.sha256(body).hexdigest()
  doc_id=hashlib.sha256((str(req.url)+"|"+digest).encode()).hexdigest()
  row={"document_id":doc_id,"issuer":req.issuer,"filing_type":req.filing_type,"source_url":str(req.url),
   "source_host":host,"captured_at":datetime.now(timezone.utc).isoformat(),"published_at":req.published_at,
   "content_sha256":digest,"page_count":page_count,"extracted_text":full,
   "extraction_status":"TEXT_EXTRACTED" if full.strip() else "SCANNED_OR_EMPTY_TEXT"}
  _persist(row)
  return {"engine":"MarketIntel IPO Filing Ingestion V1","document_id":doc_id,"issuer":req.issuer,
   "filing_type":req.filing_type,"source_url":str(req.url),"source_host":host,"captured_at":row["captured_at"],
   "content_sha256":digest,"page_count":page_count,"extraction_status":row["extraction_status"],
   "extracted_characters":len(full),"metric_candidates":_metric_candidates(pages),
   "verification":{"document_retrieved":True,"hash_recorded":True,"page_references_available":True,
    "claims_verified":False,"auditor_opinion_reviewed":False,"manual_reconciliation_required":True},
   "policy":"Extraction is not claim verification. Numeric candidates must be reconciled against audited statements, units, restatements and auditor qualifications before financial scoring."}
 except ValueError as exc: raise HTTPException(status_code=422,detail=str(exc))
 except RuntimeError as exc: raise HTTPException(status_code=503,detail=str(exc))
 except Exception as exc: raise HTTPException(status_code=502,detail="Filing ingestion failed: "+type(exc).__name__)

@router.get("/health")
def filing_health():
 return {"status":"ready","retrieval":"HTTPS allowlisted hosts; redirects blocked; public DNS required; 20MB cap",
  "pdf_extraction":"pypdf page extraction; 500-page cap","metric_extraction":"candidate snippets only",
  "claim_verification":"NOT_AUTOMATED","default_hosts":sorted(_allowed_hosts())}
