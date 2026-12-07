"""Hierarchical, fail-closed live-market opening verification.

Sources are adapter endpoints configured by the operator. This module does not
scrape undocumented exchange endpoints or pretend unconfigured feeds are live.
Each adapter must return the documented normalized JSON contract.
"""
import asyncio
import json
import os
import socket
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from typing import Any

from fastapi import APIRouter

router = APIRouter(prefix="/api/market-open", tags=["market-open-verification"])
MAX_BODY = 1_000_000

# Route hierarchy: primary exchange, diagnostic web, broker, licensed vendor,
# independent terminal and public dashboard. Same host is not independent.
SOURCES = [
    ("NSE_OFFICIAL", "L1", "exchange_nse", "official_exchange"),
    ("BSE_OFFICIAL", "L1", "exchange_bse", "official_exchange"),
    ("NSE_BROWSER", "L2", "diagnostic_nse", "diagnostic"),
    ("BSE_BROWSER", "L2", "diagnostic_bse", "diagnostic"),
    ("BROKER_PRIMARY", "L3", "broker_primary", "broker"),
    ("BROKER_SECONDARY", "L3", "broker_secondary", "broker"),
    ("LICENSED_VENDOR", "L4", "licensed_vendor", "licensed_vendor"),
    ("MARKET_TERMINAL", "L5", "independent_terminal", "terminal"),
    ("PUBLIC_DASHBOARD", "L5", "public_dashboard", "context_only"),
]
SOURCE_ENV = "MI_OPEN_{}_URL"
TOKEN_ENV = "MI_OPEN_{}_TOKEN"

def utcnow():
    return datetime.now(timezone.utc)

def parse_timestamp(value):
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            return None
        return dt.astimezone(timezone.utc)
    except (ValueError, TypeError):
        return None

def configured_sources():
    result = []
    for name, level, group, role in SOURCES:
        url = os.getenv(SOURCE_ENV.format(name), "").strip()
        result.append({
            "name": name, "level": level, "group": group, "role": role,
            "configured": bool(url), "url_host": urllib.parse.urlparse(url).hostname if url else None,
            "status": "CONFIGURED_NOT_TESTED" if url else "NOT_CONFIGURED",
        })
    return result

def _safe_url(url):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or not parsed.hostname or parsed.username or parsed.password:
        raise ValueError("Adapter URL must be HTTPS with no embedded credentials.")
    host = parsed.hostname.lower().rstrip(".")
    allow = {h.strip().lower().rstrip(".") for h in os.getenv("MI_OPEN_ALLOWED_HOSTS", "").split(",") if h.strip()}
    if not allow or not any(host == h or host.endswith("." + h) for h in allow):
        raise ValueError("Host is not in MI_OPEN_ALLOWED_HOSTS allowlist.")
    # Block local/private literal IPs; DNS-based private resolution is also rejected.
    try:
        ip = __import__("ipaddress").ip_address(host)
        if not ip.is_global:
            raise ValueError("Private/reserved IP endpoints are forbidden.")
    except ValueError as exc:
        if "forbidden" in str(exc):
            raise
    else:
        pass
    try:
        for item in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM):
            if not __import__("ipaddress").ip_address(item[4][0]).is_global:
                raise ValueError("Endpoint resolves to a private/reserved address.")
    except socket.gaierror:
        raise ValueError("Endpoint hostname did not resolve.")
    return url

def _fetch_one(spec):
    name, level, group, role = spec
    url = os.getenv(SOURCE_ENV.format(name), "").strip()
    if not url:
        return {"name": name, "level": level, "group": group, "role": role,
                "configured": False, "status": "NOT_CONFIGURED"}
    try:
        url = _safe_url(url)
        headers = {"Accept": "application/json", "User-Agent": "MarketIntel-OpenVerify/1.0"}
        token = os.getenv(TOKEN_ENV.format(name), "")
        if token:
            headers["Authorization"] = "Bearer " + token
        req = urllib.request.Request(url, headers=headers)
        start = time.monotonic()
        with urllib.request.urlopen(req, timeout=8) as response:
            raw = response.read(MAX_BODY + 1)
            http_status = response.status
        latency_ms = int((time.monotonic() - start) * 1000)
        if len(raw) > MAX_BODY:
            raise ValueError("Response exceeded 1 MB limit.")
        payload = json.loads(raw)
        if isinstance(payload, dict) and isinstance(payload.get("data"), dict):
            payload = payload["data"]
        if not isinstance(payload, dict):
            raise ValueError("Adapter must return a JSON object.")
        ts = parse_timestamp(payload.get("exchange_timestamp") or payload.get("timestamp"))
        receive = utcnow()
        if ts is None:
            raise ValueError("Missing timezone-aware exchange_timestamp.")
        age = (receive - ts).total_seconds()
        freshness = int(os.getenv("MI_OPEN_MAX_AGE_SECONDS", "10"))
        if age < -60 or age > freshness:
            raise ValueError(f"Timestamp stale/out-of-range: age={int(age)}s, limit={freshness}s.")
        session = str(payload.get("session_date", ""))
        if session != receive.astimezone(__import__("zoneinfo").ZoneInfo("Asia/Kolkata")).date().isoformat():
            raise ValueError("Session date does not match current IST date.")
        state = str(payload.get("market_status", "UNKNOWN")).upper()
        if state not in {"PREOPEN", "OPEN", "CLOSED", "HALTED", "UNKNOWN"}:
            raise ValueError("market_status must be PREOPEN/OPEN/CLOSED/HALTED/UNKNOWN.")
        quotes = payload.get("quotes", {})
        if not isinstance(quotes, dict):
            raise ValueError("quotes must be an instrument-to-quote object.")
        normalized_quotes = {}
        for symbol, quote in quotes.items():
            if not isinstance(quote, dict):
                continue
            try:
                price = float(quote.get("ltp"))
                if price <= 0:
                    continue
            except (TypeError, ValueError):
                continue
            normalized_quotes[str(symbol).upper()] = {
                "ltp": price,
                "opening_price": quote.get("opening_price"),
                "volume": quote.get("volume"),
                "last_trade_timestamp": quote.get("last_trade_timestamp"),
            }
        return {
            "name": name, "level": level, "group": group, "role": role,
            "configured": True, "status": "FRESH", "http_status": http_status,
            "latency_ms": latency_ms, "exchange_timestamp": ts.isoformat(),
            "receive_timestamp": receive.isoformat(), "age_seconds": max(0, round(age, 2)),
            "market_status": state, "session_date": session,
            "opening_price_verified": bool(payload.get("opening_price_verified", False)),
            "quotes": normalized_quotes, "source_url": url,
        }
    except Exception as exc:
        return {"name": name, "level": level, "group": group, "role": role,
                "configured": True, "status": "FAILED", "error": str(exc)[:300]}

def evaluate_sources(sources):
    fresh = [s for s in sources if s.get("status") == "FRESH"]
    official_open = [s for s in fresh if s.get("role") == "official_exchange" and s.get("market_status") == "OPEN"]
    quote_sources = [s for s in fresh if s.get("quotes") and s.get("role") in {"broker", "licensed_vendor", "terminal"}]
    # Validate same-symbol quotes across distinct source groups. Tolerance is
    # intentionally conservative and configurable; missing overlap is not proof.
    tolerance = float(os.getenv("MI_OPEN_PRICE_TOLERANCE_PCT", "0.75"))
    matched = []
    for i, a in enumerate(quote_sources):
        for b in quote_sources[i + 1:]:
            if a["group"] == b["group"]:
                continue
            for symbol in set(a["quotes"]) & set(b["quotes"]):
                pa, pb = a["quotes"][symbol]["ltp"], b["quotes"][symbol]["ltp"]
                diff = abs(pa - pb) / max(pa, pb) * 100
                matched.append({"symbol": symbol, "source_a": a["name"], "source_b": b["name"],
                             "difference_pct": round(diff, 4), "within_tolerance": diff <= tolerance})
    cross_ok = any(m["within_tolerance"] for m in matched)
    is_open = bool(official_open)
    live_confirmed = is_open and len({s["group"] for s in quote_sources}) >= 2 and cross_ok
    if live_confirmed:
        status, gate = "VERIFIED_LIVE_OPEN", "OPENING_VERIFICATION_PASS"
    elif is_open:
        status, gate = "EXCHANGE_OPEN_BUT_FEED_CONFIRMATION_INCOMPLETE", "NO TRADE"
    elif any(s.get("market_status") == "PREOPEN" for s in fresh):
        status, gate = "PREOPEN_INDICATIVE_ONLY", "NO TRADE"
    elif not any(s.get("configured") for s in sources):
        status, gate = "NO_SOURCES_CONFIGURED", "NO TRADE"
    elif not fresh:
        status, gate = "ALL_CONFIGURED_SOURCES_FAILED_OR_STALE", "NO TRADE"
    else:
        status, gate = "OPENING_NOT_VERIFIED_OR_SOURCE_CONFLICT", "NO TRADE"
    return {
        "status": status, "decision_gate": gate, "official_exchange_open_confirmations": len(official_open),
        "fresh_sources": len(fresh), "independent_live_quote_groups": len({s["group"] for s in quote_sources}),
        "cross_source_matches": matched, "cross_source_price_check": "PASS" if cross_ok else "INSUFFICIENT",
        "source_results": sources,
        "policy": "Fail closed. No broker order execution. Indicative pre-open values are not verified regular-session opening prices.",
    }

@router.get("/sources")
def sources_status():
    return {"generated_at": utcnow().isoformat(), "hierarchy": configured_sources(),
            "adapter_contract": "Each configured HTTPS endpoint must return normalized JSON: exchange_timestamp (timezone-aware), session_date (IST YYYY-MM-DD), market_status (PREOPEN/OPEN/CLOSED/HALTED/UNKNOWN), quotes {SYMBOL:{ltp,opening_price,volume,last_trade_timestamp}}, and optional opening_price_verified. Allowlist hosts via MI_OPEN_ALLOWED_HOSTS.",
            "status": "CONFIGURATION_ONLY; no endpoint is presumed connected until tested"}

@router.get("/verify")
async def verify_opening():
    configured = [s for s in SOURCES if os.getenv(SOURCE_ENV.format(s[0]), "").strip()]
    results = await asyncio.gather(*(asyncio.to_thread(_fetch_one, s) for s in configured))
    by_name = {r["name"]: r for r in results}
    complete = [by_name.get(s[0], {"name": s[0], "level": s[1], "group": s[2], "role": s[3],
                                  "configured": False, "status": "NOT_CONFIGURED"}) for s in SOURCES]
    return {"generated_at": utcnow().isoformat(), **evaluate_sources(complete)}
