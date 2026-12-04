"""Credential-free IPO discovery from official exchange-published public endpoints.

This is discovery, not underwriting. It never bypasses authentication, CAPTCHA,
robots restrictions, or anti-bot controls. Missing/unavailable source means
feed status DEGRADED and the decision engine remains fail-closed.
"""
from __future__ import annotations
import json
import re
import time
import urllib.error
import urllib.request
from fastapi import APIRouter
from datetime import datetime, timezone
from typing import Any

NSE_HOME = "https://www.nseindia.com/"
NSE_CURRENT = "https://www.nseindia.com/api/ipo-current-issues"
NSE_UPCOMING = "https://www.nseindia.com/api/ipo-upcoming-issues"
BSE_PUBLIC_ISSUES = "https://www.bseindia.com/markets/PublicIssues/IPOIssues_new.aspx?id=1&Type=p"
SEBI_SOURCE_DIRECTORY = "https://www.sebi.gov.in/Curation_Links_for_Securities_Market_Data.html"
router = APIRouter(prefix="/api/ipo/feed", tags=["IPO public exchange feed"])
CACHE_SECONDS = 300
_MAX_BYTES = 4_000_000
_cache: dict[str, Any] = {"at": 0.0, "payload": None}


def _fetch(url: str, cookie: str = "") -> bytes:
    headers = {
        "User-Agent": "Mozilla/5.0 (compatible; MarketIntel public-market-data/1.0)",
        "Accept": "application/json,text/html,*/*",
        "Referer": NSE_HOME,
    }
    if cookie:
        headers["Cookie"] = cookie
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=15) as response:
        body = response.read(_MAX_BYTES + 1)
        if len(body) > _MAX_BYTES:
            raise ValueError("Exchange response exceeds size limit.")
        return body


def _nse_cookie() -> str:
    # Establish the ordinary public-site session; no login or token is used.
    try:
        with urllib.request.urlopen(urllib.request.Request(
            NSE_HOME, headers={"User-Agent": "Mozilla/5.0 MarketIntel public data"}
        ), timeout=10) as response:
            return "; ".join(response.headers.get_all("Set-Cookie", [])).split(";")[0]
    except Exception:
        return ""


def _pick(row: dict, *names):
    norm = {re.sub(r"[^a-z0-9]", "", str(k).lower()): v for k, v in row.items()}
    for name in names:
        val = norm.get(re.sub(r"[^a-z0-9]", "", name.lower()))
        if val not in (None, "", "-", "NA", "N/A"):
            return val
    return None


def _date(value):
    if value is None:
        return None
    text = str(value).strip()
    for fmt in ("%d-%b-%Y", "%d-%B-%Y", "%d-%m-%Y", "%Y-%m-%d", "%d/%m/%Y"):
        try:
            return datetime.strptime(text[:20], fmt).date().isoformat()
        except ValueError:
            pass
    # Do not silently convert unparsed exchange dates.
    return None


def _normalise(row: dict, source: str):
    name = _pick(row, "companyName", "company_name", "issuer", "company", "name", "issueName")
    if not name:
        return None
    low = _pick(row, "priceBandLow", "price_band_low", "lowerPrice", "issuePriceFrom", "priceRangeFrom")
    high = _pick(row, "priceBandHigh", "price_band_high", "upperPrice", "issuePriceTo", "priceRangeTo")
    price = _pick(row, "issuePrice", "price", "priceBand", "issuePriceRange")
    if isinstance(price, str):
        nums = re.findall(r"\d+(?:\.\d+)?", price.replace(",", ""))
        if len(nums) >= 2:
            low, high = low or nums[0], high or nums[-1]
        elif len(nums) == 1:
            high = high or nums[0]
    def num(v):
        try:
            return float(str(v).replace(",", "").replace("₹", "").strip())
        except (TypeError, ValueError):
            return None
    open_raw = _pick(row, "issueStartDate", "openDate", "open_date", "issueOpenDate", "bidStartDate")
    close_raw = _pick(row, "issueEndDate", "closeDate", "close_date", "issueCloseDate", "bidEndDate")
    lot = _pick(row, "lotSize", "lot_size", "minimumLot")
    doc = _pick(row, "drhpUrl", "rhpUrl", "offerDocument", "documentUrl", "document")
    return {
        "name": str(name).strip(),
        "source": source,
        "source_record": {k: v for k, v in row.items() if isinstance(v, (str, int, float, bool, type(None)))},
        "status_raw": str(_pick(row, "status", "issueStatus", "issue_status") or "UNKNOWN"),
        "open_date": _date(open_raw),
        "close_date": _date(close_raw),
        "price_band_low": num(low),
        "price_band_high": num(high),
        "lot_size": num(lot),
        "offer_document_url": str(doc) if doc and str(doc).startswith("https://") else None,
        "symbol": _pick(row, "symbol", "ticker"),
        "issue_size": _pick(row, "issueSize", "issue_size", "issueSizeInCrores"),
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "official_source_url": NSE_CURRENT if source == "NSE" else BSE_PUBLIC_ISSUES,
        "fields_not_confirmed_by_feed": ["GMP", "subscription_multiple", "final_issue_price", "listing_gain"],
    }


def _extract_rows(data: Any):
    if isinstance(data, list):
        return [x for x in data if isinstance(x, dict)]
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(value, list) and value and isinstance(value[0], dict):
                return value
        # Some APIs wrap the row list in data/results/issues.
        for key in ("data", "results", "issues", "ipo", "records"):
            value = data.get(key)
            if isinstance(value, list):
                return [x for x in value if isinstance(x, dict)]
    return []


def fetch_exchange_feed(force: bool = False):
    now = time.time()
    if not force and _cache["payload"] and now - _cache["at"] < CACHE_SECONDS:
        return {**_cache["payload"], "cache": "HIT"}
    all_rows, source_status = [], {}
    cookie = _nse_cookie()
    for label, url in (("NSE_CURRENT", NSE_CURRENT), ("NSE_UPCOMING", NSE_UPCOMING)):
        try:
            data = json.loads(_fetch(url, cookie).decode("utf-8-sig"))
            rows = _extract_rows(data)
            if not rows:
                raise ValueError("API response contained no recognizable issue records.")
            normalized = [_normalise(r, "NSE") for r in rows]
            all_rows.extend(r for r in normalized if r)
            source_status[label] = {"status": "OK", "records": len(rows), "url": url}
        except Exception as exc:
            source_status[label] = {"status": "UNAVAILABLE", "error": type(exc).__name__, "url": url}
    # BSE is an independently curated public source. Do not claim parser success
    # until a structured table can be reliably extracted; NSE success is enough
    # for availability, but the result records BSE's current status.
    try:
        body = _fetch(BSE_PUBLIC_ISSUES).decode("utf-8", "replace")
        from html.parser import HTMLParser
        class TableParser(HTMLParser):
            def __init__(self):
                super().__init__(); self.rows=[]; self.row=None; self.cell=None
            def handle_starttag(self, tag, attrs):
                if tag == "tr": self.row=[]
                if tag in ("td","th") and self.row is not None: self.cell=[]
            def handle_data(self, data):
                if self.cell is not None: self.cell.append(data.strip())
            def handle_endtag(self, tag):
                if tag in ("td","th") and self.cell is not None:
                    self.row.append(" ".join(x for x in self.cell if x)); self.cell=None
                if tag == "tr" and self.row:
                    self.rows.append(self.row); self.row=None
        parser=TableParser(); parser.feed(body)
        bse_rows=[]
        for values in parser.rows:
            if len(values) >= 3 and any("ipo" in v.lower() or "issue" in v.lower() for v in values):
                bse_rows.append({"companyName": values[0], "raw_cells": values})
        # Table layouts vary. Raw table candidates are explicitly unverified
        # until a known header schema maps all required fields.
        source_status["BSE_PUBLIC_ISSUES"]={"status":"FETCHED_SCHEMA_REVIEW_REQUIRED","candidate_rows":len(bse_rows),"url":BSE_PUBLIC_ISSUES}
    except Exception as exc:
        source_status["BSE_PUBLIC_ISSUES"]={"status":"UNAVAILABLE","error":type(exc).__name__,"url":BSE_PUBLIC_ISSUES}
    # Deduplicate on normalized issuer + issue dates; keep source lineage.
    merged={}
    for row in all_rows:
        key=(re.sub(r"\W","",row["name"].lower()),row["open_date"],row["close_date"])
        if key in merged:
            merged[key]["source"]="NSE (current + upcoming)"
        else:
            merged[key]=row
    records=list(merged.values())
    available=bool(records)
    payload={
        "feed":"MarketIntel Public Exchange IPO Feed",
        "status":"LIVE_PUBLIC_SOURCE" if available else "DEGRADED_NO_SOURCE",
        "as_of":datetime.now(timezone.utc).isoformat(),
        "record_count":len(records),
        "records":records,
        "source_health":source_status,
        "source_directory":SEBI_SOURCE_DIRECTORY,
        "policy":"Official public exchange endpoints only; no API key, paid vendor, CAPTCHA bypass, or unofficial GMP scrape. A fetched source is not automatically a verified underwriting dossier.",
        "cache":"MISS",
    }
    _cache.update(at=now,payload=payload)
    return payload


def get_feed_health():
    return fetch_exchange_feed(force=False)


@router.get("")
def public_ipo_feed():
    """Read and cache exchange-published IPO calendar records."""
    return get_feed_health()

@router.get("/health")
def public_ipo_feed_health():
    result = get_feed_health()
    return {"status": result["status"], "record_count": result["record_count"], "as_of": result["as_of"], "source_health": result["source_health"], "source_directory": result["source_directory"]}

@router.post("/refresh")
def refresh_public_ipo_feed():
    """Force a fresh public-source pull; protected by the app write middleware."""
    return fetch_exchange_feed(force=True)
