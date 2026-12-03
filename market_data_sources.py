"""Market data and news ingestion with provenance and fail-closed freshness checks."""
import json, os, time, urllib.request, urllib.error, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/market-data", tags=["market-data"])
MAX_BYTES = 2_000_000
DEFAULT_MAX_AGE = 900

def utcnow():
    return datetime.now(timezone.utc)

def parse_time(value):
    if not value:
        return None
    try:
        dt = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt.astimezone(timezone.utc)
    except (ValueError, TypeError):
        return None

def fetch_url(url, token=None):
    if not url or not url.startswith("https://"):
        raise ValueError("Only configured HTTPS source URLs are accepted.")
    headers = {"User-Agent": "MarketIntel/12.4 (configured provider integration)", "Accept": "application/json, application/rss+xml, application/xml"}
    if token:
        headers["Authorization"] = "Bearer " + token
    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=12) as response:
        data = response.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError("Provider response exceeds the 2 MB safety limit.")
    return data

class MarketPrice(BaseModel):
    symbol: str = Field(min_length=1, max_length=32)
    price: float = Field(gt=0)
    timestamp: str
    source: str = Field(min_length=1, max_length=120)
    source_url: str = ""
    currency: str = "INR"

class PriceBatch(BaseModel):
    source: str
    source_url: str
    as_of: str
    prices: list[MarketPrice]

def validate_batch(batch):
    if not batch.source_url.startswith("https://"):
        raise ValueError("Source URL must be HTTPS and traceable.")
    ts = parse_time(batch.as_of)
    if ts is None:
        raise ValueError("Provider as_of timestamp is missing or invalid.")
    age = (utcnow() - ts).total_seconds()
    max_age = int(os.getenv("MARKET_DATA_MAX_AGE_SECONDS", str(DEFAULT_MAX_AGE)))
    if age < -60:
        raise ValueError("Provider timestamp is in the future.")
    if age > max_age:
        raise ValueError(f"Provider batch is stale ({int(age)} seconds; limit {max_age}).")
    if not batch.prices:
        raise ValueError("Provider returned no prices.")
    seen = {}
    for p in batch.prices:
        if p.symbol in seen and seen[p.symbol] != p.price:
            raise ValueError(f"Conflicting duplicate prices for {p.symbol}; fail closed.")
        seen[p.symbol] = p.price
        pt = parse_time(p.timestamp)
        if pt is None or (utcnow() - pt).total_seconds() > max_age or (utcnow() - pt).total_seconds() < -60:
            raise ValueError(f"Price timestamp invalid or stale for {p.symbol}.")
        if p.source != batch.source:
            raise ValueError("Per-price source does not match batch source.")
    return {"source": batch.source, "source_url": batch.source_url, "as_of": ts.isoformat(),
            "age_seconds": max(0, int(age)), "fresh": True, "prices": [p.model_dump() for p in batch.prices]}

def configured_prices():
    url = os.getenv("MARKET_DATA_JSON_URL", "").strip()
    if not url:
        return {"connected": False, "status": "NO TRADE — price provider URL not configured", "prices": []}
    token = os.getenv("MARKET_DATA_PROVIDER_TOKEN", "")
    try:
        raw = json.loads(fetch_url(url, token))
        batch = PriceBatch.model_validate(raw)
        return {"connected": True, **validate_batch(batch)}
    except Exception as exc:
        return {"connected": False, "status": "NO TRADE — provider validation/fetch failed", "error": str(exc), "prices": []}

def configured_news():
    urls = [u.strip() for u in os.getenv("MARKETINTEL_NEWS_RSS_URLS", "").split(",") if u.strip()]
    if not urls:
        return {"connected": False, "status": "No permitted RSS feeds configured", "items": []}
    items, errors = [], []
    for url in urls[:10]:
        try:
            root = ET.fromstring(fetch_url(url))
            for item in root.findall(".//item")[:50]:
                title = (item.findtext("title") or "").strip()
                link = (item.findtext("link") or "").strip()
                published = (item.findtext("pubDate") or "").strip()
                if title and link.startswith("https://"):
                    items.append({"title": title[:500], "url": link, "published": published, "source_feed": url})
        except Exception as exc:
            errors.append({"feed": url, "error": str(exc)})
    return {"connected": bool(items), "items": items[:100], "errors": errors,
            "warning": "News is context only; it cannot independently justify a trade."}

@router.get("/status")
def status():
    return {"service": "MarketIntel source monitor", "provider_configured": bool(os.getenv("MARKET_DATA_JSON_URL")),
            "news_feeds_configured": bool(os.getenv("MARKETINTEL_NEWS_RSS_URLS")),
            "price_source": "licensed/authorized HTTPS JSON adapter only",
            "price_max_age_seconds": int(os.getenv("MARKET_DATA_MAX_AGE_SECONDS", str(DEFAULT_MAX_AGE))),
            "price_status": "NOT CONNECTED" if not os.getenv("MARKET_DATA_JSON_URL") else "CONFIGURED — validate on refresh",
            "policy": "No automated NSE/ET Markets/Moneycontrol scraping; use licensed feeds or permitted RSS/API."}

@router.get("/snapshot")
def snapshot():
    data = configured_prices()
    return {"generated_at": utcnow().isoformat(), "market_data": data,
            "decision_gate": "PASS" if data.get("fresh") else "NO TRADE"}

@router.get("/news")
def news():
    return {"generated_at": utcnow().isoformat(), **configured_news()}

@router.post("/refresh")
def refresh():
    prices = configured_prices()
    news_data = configured_news()
    return {"refreshed_at": utcnow().isoformat(), "market_data": prices, "news": news_data,
            "decision_gate": "PASS" if prices.get("fresh") else "NO TRADE",
            "note": "News remains contextual; a valid fresh price batch is necessary but not sufficient for a recommendation."}
