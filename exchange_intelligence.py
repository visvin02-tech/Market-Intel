"""Exchange evidence ingestion and point-in-time historical backtesting.

NSE EOD prices are read from the exchange's published full-bhavcopy archive.
BSE and corporate-filing feeds are configurable authorized HTTPS JSON adapters;
the module deliberately does not scrape exchange web pages or bypass access controls.
"""
from __future__ import annotations
import csv, hashlib, io, json, os, re, sqlite3, time, urllib.request, zipfile
from datetime import date, datetime, timedelta, timezone
from urllib.parse import urlparse
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, HttpUrl
from typing import Literal

router = APIRouter(prefix="/api/exchange-intelligence", tags=["Exchange Intelligence"])
BACKTEST = APIRouter(prefix="/api/backtest", tags=["Historical Backtesting"])
NSE_HOSTS = {"nsearchives.nseindia.com", "www.nseindia.com", "nseindia.com"}
BSE_HOSTS = {"www.bseindia.com", "bseindia.com"}
MAX_BYTES = 20_000_000

def now_utc():
    return datetime.now(timezone.utc)

def _db():
    url = os.getenv("DATABASE_URL", "").strip()
    if url:
        try:
            import psycopg
            from psycopg.rows import dict_row
            c = psycopg.connect(url, sslmode="require", row_factory=dict_row)
            return c, True
        except Exception as exc:
            raise HTTPException(503, "Durable database unavailable: " + type(exc).__name__)
    c = sqlite3.connect(os.getenv("MARKETINTEL_DB", "marketintel_v12.db"))
    c.row_factory = sqlite3.Row
    return c, False

def _sql(pg, statement):
    return statement.replace("?", "%s") if pg else statement

def _init(c, pg):
    c.execute("""CREATE TABLE IF NOT EXISTS mi_exchange_bars (
      exchange TEXT NOT NULL, symbol TEXT NOT NULL, trade_date TEXT NOT NULL,
      open REAL NOT NULL, high REAL NOT NULL, low REAL NOT NULL, close REAL NOT NULL,
      volume REAL NOT NULL, source_url TEXT NOT NULL, ingested_at TEXT NOT NULL,
      dataset_class TEXT NOT NULL DEFAULT 'historical_validation_dataset',
      adjustment_status TEXT NOT NULL DEFAULT 'RAW_UNADJUSTED',
      adjustment_manifest_sha256 TEXT NOT NULL DEFAULT '',
      adjusted_open REAL, adjusted_high REAL, adjusted_low REAL, adjusted_close REAL,
      PRIMARY KEY(exchange,symbol,trade_date))""")
    c.execute("""CREATE TABLE IF NOT EXISTS mi_exchange_evidence (
      exchange TEXT NOT NULL, symbol TEXT NOT NULL, event_id TEXT NOT NULL,
      category TEXT NOT NULL, headline TEXT NOT NULL, details TEXT NOT NULL,
      source_url TEXT NOT NULL, published_at TEXT NOT NULL, observed_at TEXT NOT NULL,
      source_class TEXT NOT NULL, primary_source INTEGER NOT NULL,
      payload_hash TEXT NOT NULL, ingested_at TEXT NOT NULL,
      PRIMARY KEY(exchange,event_id))""")
    c.execute("""CREATE TABLE IF NOT EXISTS mi_data_manifests (
      manifest_sha256 TEXT PRIMARY KEY, source TEXT NOT NULL, dataset_class TEXT NOT NULL,
      adjustment_status TEXT NOT NULL, validation_status TEXT NOT NULL,
      as_of_date TEXT NOT NULL, created_at TEXT NOT NULL, details TEXT NOT NULL)""")
    if pg:
        c.execute("""CREATE OR REPLACE FUNCTION mi_reject_manifest_mutation() RETURNS trigger
            LANGUAGE plpgsql AS $$ BEGIN RAISE EXCEPTION 'mi_data_manifests is append-only'; END; $$""")
        c.execute("DROP TRIGGER IF EXISTS mi_data_manifests_no_update ON mi_data_manifests")
        c.execute("DROP TRIGGER IF EXISTS mi_data_manifests_no_delete ON mi_data_manifests")
        c.execute("""CREATE TRIGGER mi_data_manifests_no_update BEFORE UPDATE ON mi_data_manifests
            FOR EACH ROW EXECUTE FUNCTION mi_reject_manifest_mutation()""")
        c.execute("""CREATE TRIGGER mi_data_manifests_no_delete BEFORE DELETE ON mi_data_manifests
            FOR EACH ROW EXECUTE FUNCTION mi_reject_manifest_mutation()""")
    else:
        c.execute("""CREATE TRIGGER IF NOT EXISTS mi_data_manifests_no_update
            BEFORE UPDATE ON mi_data_manifests BEGIN
            SELECT RAISE(ABORT, 'mi_data_manifests is append-only'); END""")
        c.execute("""CREATE TRIGGER IF NOT EXISTS mi_data_manifests_no_delete
            BEFORE DELETE ON mi_data_manifests BEGIN
            SELECT RAISE(ABORT, 'mi_data_manifests is append-only'); END""")
    if pg:
        existing = {r["column_name"] for r in c.execute(
            "SELECT column_name FROM information_schema.columns WHERE table_schema=current_schema() AND table_name='mi_exchange_bars'"
        ).fetchall()}
    else:
        existing = {r["name"] for r in c.execute("PRAGMA table_info(mi_exchange_bars)").fetchall()}
    additions = {
        "dataset_class": "TEXT NOT NULL DEFAULT 'historical_validation_dataset'",
        "adjustment_status": "TEXT NOT NULL DEFAULT 'RAW_UNADJUSTED'",
        "adjustment_manifest_sha256": "TEXT NOT NULL DEFAULT ''",
        "adjusted_open": "REAL",
        "adjusted_high": "REAL",
        "adjusted_low": "REAL",
        "adjusted_close": "REAL",
    }
    for name, ddl in additions.items():
        if name not in existing:
            c.execute(f"ALTER TABLE mi_exchange_bars ADD COLUMN {name} {ddl}")
    c.execute("""CREATE INDEX IF NOT EXISTS mi_bars_symbol_date ON mi_exchange_bars(exchange,symbol,trade_date)""")
    c.execute("""CREATE INDEX IF NOT EXISTS mi_bars_dataset_adjustment ON mi_exchange_bars(dataset_class,adjustment_status)""")
    c.execute("""CREATE INDEX IF NOT EXISTS mi_evidence_symbol_date ON mi_exchange_evidence(exchange,symbol,published_at)""")
    c.execute("CREATE TABLE IF NOT EXISTS schema_migrations (version INTEGER PRIMARY KEY, applied_at TEXT NOT NULL, description TEXT NOT NULL)")
    applied = c.execute("SELECT version FROM schema_migrations WHERE version=?", (4,)).fetchone()
    if applied is None:
        c.execute("INSERT INTO schema_migrations(version,applied_at,description) VALUES(?,?,?)",
                  (4, now_utc().isoformat(), "Exchange EOD dataset class and fail-closed adjustment metadata"))
    c.commit()

def _host_ok(url, exchange):
    u = urlparse(str(url))
    host = (u.hostname or "").lower()
    if u.scheme != "https":
        return False
    if exchange == "NSE":
        return host in NSE_HOSTS
    if exchange == "BSE":
        return host in BSE_HOSTS
    return False

def _fetch(url, exchange, max_bytes=MAX_BYTES):
    host = (urlparse(str(url)).hostname or "").lower()
    provider_hosts = {x.strip().lower() for x in os.getenv("MARKETINTEL_EXCHANGE_PROVIDER_HOSTS", "").split(",") if x.strip()}
    if not _host_ok(url, exchange) and not (urlparse(str(url)).scheme == "https" and host in provider_hosts):
        raise ValueError(f"URL host is not an approved {exchange} exchange or allowlisted provider host.")
    req = urllib.request.Request(str(url), headers={
        "User-Agent": "MarketIntel/13.0 (exchange published data integration)",
        "Accept": "text/csv,application/zip,application/json,*/*"
    })
    with urllib.request.urlopen(req, timeout=25) as response:
        body = response.read(max_bytes + 1)
    if len(body) > max_bytes:
        raise ValueError("Exchange response exceeded configured size limit.")
    return body

def _clean_symbol(value):
    return re.sub(r"[^A-Z0-9._-]", "", str(value or "").strip().upper())[:32]

def _parse_date(value):
    s = str(value or "").strip()
    for fmt in ("%Y-%m-%d", "%d-%b-%Y", "%d-%m-%Y", "%d/%m/%Y", "%Y%m%d"):
        try:
            return datetime.strptime(s, fmt).date().isoformat()
        except ValueError:
            pass
    try:
        return datetime.fromisoformat(s.replace("Z", "+00:00")).date().isoformat()
    except ValueError:
        raise ValueError("Invalid trade date; use ISO date.")

def _float(row, aliases, required=True):
    for key in aliases:
        value = row.get(key)
        if value is not None and str(value).strip() not in ("", "-", "NA", "N/A"):
            return float(str(value).replace(",", "").strip())
    if required:
        raise ValueError("Required numeric field missing: " + "/".join(aliases))
    return 0.0

def _nse_bhavcopy(day):
    ymd = day.strftime("%d%m%Y")
    url = f"https://nsearchives.nseindia.com/products/content/sec_bhavdata_full_{ymd}.csv"
    raw = _fetch(url, "NSE")
    text = raw.decode("utf-8-sig", errors="replace")
    reader = csv.DictReader(io.StringIO(text))
    if not reader.fieldnames:
        raise ValueError("NSE bhavcopy has no CSV header.")
    rows, errors = [], 0
    for item in reader:
        row = {str(k).strip().upper(): (v.strip() if isinstance(v, str) else v) for k, v in item.items() if k}
        symbol = _clean_symbol(row.get("SYMBOL") or row.get("TCKRSYMB"))
        series = str(row.get("SERIES") or row.get("SCTYSRS") or "EQ").strip().upper()
        if not symbol or series not in {"EQ", "BE", "BZ"}:
            continue
        try:
            rows.append({
                "exchange": "NSE", "symbol": symbol,
                "trade_date": _parse_date(row.get("TIMESTAMP") or row.get("DATE1") or row.get("TRADDT") or day.isoformat()),
                "open": _float(row, ["OPEN", "OPEN_PRICE", "OPNPRIC"]),
                "high": _float(row, ["HIGH", "HIGH_PRICE", "HGPRIC"]),
                "low": _float(row, ["LOW", "LOW_PRICE", "LWPRIC"]),
                "close": _float(row, ["CLOSE", "CLOSE_PRICE", "CLSPRIC"]),
                "volume": _float(row, ["TOTTRDQTY", "TTLTRDQTY", "TTL_TRD_QNTY", "TOTALTRADEDQUANTITY"]),
                "source_url": url
            })
        except Exception:
            errors += 1
    if not rows:
        raise ValueError(f"No usable NSE EQ/BE/BZ rows found; rejected rows={errors}.")
    return rows, {"source": "NSE official full bhavcopy", "url": url, "rows": len(rows), "rejected_rows": errors}

def verify_adjustment_manifest(manifest_sha256):
    if not isinstance(manifest_sha256, str) or not re.fullmatch(r"[0-9a-f]{64}", manifest_sha256):
        return False
    c, pg = _db()
    try:
        _init(c, pg)
        q = _sql(pg, "SELECT adjustment_status,validation_status FROM mi_data_manifests WHERE manifest_sha256=?")
        row = c.execute(q, (manifest_sha256,)).fetchone()
        return bool(row and row["adjustment_status"] == "ADJUSTED_TOTAL_RETURN"
                    and row["validation_status"] == "VERIFIED")
    finally:
        c.close()


def _upsert_bars(rows, dataset_class="historical_validation_dataset"):
    c, pg = _db()
    inserted = 0
    allowed_classes = {"historical_validation_dataset", "post_cutoff_monitoring"}
    try:
        _init(c, pg)
        stamp = now_utc().isoformat()
        q = _sql(pg, """INSERT INTO mi_exchange_bars
          (exchange,symbol,trade_date,open,high,low,close,volume,source_url,ingested_at,
           dataset_class,adjustment_status,adjustment_manifest_sha256,
           adjusted_open,adjusted_high,adjusted_low,adjusted_close)
          VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
          ON CONFLICT(exchange,symbol,trade_date) DO UPDATE SET
          open=excluded.open,high=excluded.high,low=excluded.low,close=excluded.close,
          volume=excluded.volume,source_url=excluded.source_url,ingested_at=excluded.ingested_at,
          dataset_class=excluded.dataset_class,adjustment_status='RAW_UNADJUSTED',
          adjustment_manifest_sha256='',adjusted_open=NULL,adjusted_high=NULL,
          adjusted_low=NULL,adjusted_close=NULL""")
        for r in rows:
            row_class = r.get("dataset_class") or dataset_class
            if row_class not in allowed_classes:
                raise ValueError("unsupported dataset_class")
            if not (r["open"] > 0 and r["high"] >= max(r["open"], r["close"], r["low"])
                    and r["low"] <= min(r["open"], r["close"]) and r["close"] > 0 and r["volume"] >= 0):
                continue
            c.execute(q, (r["exchange"], _clean_symbol(r["symbol"]), _parse_date(r["trade_date"]),
                          r["open"], r["high"], r["low"], r["close"], r["volume"],
                          str(r["source_url"]), stamp, row_class, "RAW_UNADJUSTED", "", None, None, None, None))
            inserted += 1
        c.commit()
        return {"accepted_rows": inserted, "persistence": "PostgreSQL" if pg else "SQLite (ephemeral on Render)",
                "dataset_class": dataset_class, "adjustment_status": "RAW_UNADJUSTED"}
    finally:
        c.close()

class Bar(BaseModel):
    exchange: Literal["NSE", "BSE"]
    symbol: str = Field(min_length=1, max_length=32)
    trade_date: str
    open: float = Field(gt=0); high: float = Field(gt=0); low: float = Field(gt=0)
    close: float = Field(gt=0); volume: float = Field(ge=0)
    source_url: HttpUrl
    dataset_class: Literal["historical_validation_dataset", "post_cutoff_monitoring"] = "historical_validation_dataset"
class BarBatch(BaseModel):
    bars: list[Bar] = Field(min_length=1, max_length=10000)
class EvidenceItem(BaseModel):
    exchange: Literal["NSE", "BSE"]
    symbol: str = Field(min_length=1, max_length=32)
    event_id: str = Field(min_length=4, max_length=180)
    category: str = Field(min_length=2, max_length=80)
    headline: str = Field(min_length=5, max_length=1000)
    details: str = Field(default="", max_length=12000)
    source_url: HttpUrl
    published_at: str
    observed_at: str
    source_class: Literal["EXCHANGE_FILING", "REGULATOR", "ISSUER_FILING", "OTHER"]
    primary_source: bool = False
class EvidenceBatch(BaseModel):
    items: list[EvidenceItem] = Field(min_length=1, max_length=5000)

def _ingest_evidence(items):
    c, pg = _db()
    accepted = rejected = 0
    try:
        _init(c, pg)
        stamp = now_utc().isoformat()
        q = _sql(pg, """INSERT INTO mi_exchange_evidence
          (exchange,symbol,event_id,category,headline,details,source_url,published_at,observed_at,
           source_class,primary_source,payload_hash,ingested_at) VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)
          ON CONFLICT(exchange,event_id) DO NOTHING""")
        for item in items:
            x = item if isinstance(item, dict) else item.model_dump(mode="json")
            ex = x["exchange"]
            if not _host_ok(x["source_url"], ex):
                rejected += 1
                continue
            try:
                pub = datetime.fromisoformat(x["published_at"].replace("Z", "+00:00"))
                obs = datetime.fromisoformat(x["observed_at"].replace("Z", "+00:00"))
                if pub.tzinfo is None or obs.tzinfo is None or pub > now_utc() or obs > now_utc() or obs < pub:
                    rejected += 1
                    continue
            except Exception:
                rejected += 1
                continue
            digest = hashlib.sha256(json.dumps(x, sort_keys=True).encode()).hexdigest()
            cur = c.execute(q, (ex, _clean_symbol(x["symbol"]), x["event_id"], x["category"],
                x["headline"], x.get("details", ""), x["source_url"], pub.isoformat(),
                obs.isoformat(), x["source_class"], int(bool(x.get("primary_source"))), digest, stamp))
            accepted += max(0, cur.rowcount)
        c.commit()
        return {"inserted": accepted, "rejected": rejected, "persistence": "PostgreSQL" if pg else "SQLite (ephemeral on Render)"}
    finally:
        c.close()

@router.post("/ingest/bars")
def ingest_bars(batch: BarBatch):
    rows = [x.model_dump(mode="json") for x in batch.bars]
    for r in rows:
        if not _host_ok(r["source_url"], r["exchange"]):
            raise HTTPException(422, f"Unapproved source host for {r['exchange']}.")
    try:
        result = _upsert_bars(rows)
        return {"status": "INGESTED", **result}
    except Exception as exc:
        raise HTTPException(422, "Bar ingestion failed: " + str(exc))

@router.post("/ingest/evidence")
def ingest_evidence(batch: EvidenceBatch):
    result = _ingest_evidence(batch.items)
    return {"status": "INGESTED_WITH_VALIDATION", **result}

@router.post("/ingest/run")
def run_ingestion():
    """Daily job: fetch NSE official EOD bhavcopy and configured BSE/filings feeds."""
    day = date.today()
    output = {"started_at": now_utc().isoformat(), "sources": [], "errors": []}
    try:
        rows, meta = _nse_bhavcopy(day)
        meta.update(_upsert_bars(rows, dataset_class="post_cutoff_monitoring"))
        output["sources"].append(meta)
    except Exception as exc:
        output["errors"].append({"source": "NSE_BHAVCOPY", "error": str(exc)})
    # BSE and filing adapters require authorized, normalized JSON URLs; never scrape HTML.
    for env_name, exchange, kind in [
        ("MARKETINTEL_BSE_EOD_JSON_URL", "BSE", "bars"),
        ("MARKETINTEL_NSE_FILINGS_JSON_URL", "NSE", "evidence"),
        ("MARKETINTEL_BSE_FILINGS_JSON_URL", "BSE", "evidence")
    ]:
        url = os.getenv(env_name, "").strip()
        if not url:
            output["sources"].append({"source": env_name, "status": "NOT_CONFIGURED"})
            continue
        try:
            raw = json.loads(_fetch(url, exchange, max_bytes=MAX_BYTES))
            if kind == "bars":
                records = raw.get("bars", [])
                for x in records:
                    x["exchange"] = exchange
                    x["source_url"] = x.get("source_url") or url
                output["sources"].append({"source": env_name, **_upsert_bars(records, dataset_class="post_cutoff_monitoring")})
            else:
                records = raw.get("items", [])
                for x in records:
                    x["exchange"] = exchange
                output["sources"].append({"source": env_name, **_ingest_evidence(records)})
        except Exception as exc:
            output["errors"].append({"source": env_name, "error": str(exc)})
    output["finished_at"] = now_utc().isoformat()
    output["status"] = "PARTIAL" if output["errors"] or any(x.get("status") == "NOT_CONFIGURED" for x in output["sources"]) else "SUCCESS"
    output["trade_gate"] = "NO TRADE" if output["status"] != "SUCCESS" else "DATA_INGESTED_REQUIRES_EVIDENCE_VERIFICATION"
    return output

class NSEHistoryRequest(BaseModel):
    start_date: str
    end_date: str
    max_sessions: int = Field(default=10, ge=1, le=30)
    dataset_class: Literal["historical_validation_dataset", "post_cutoff_monitoring"] = "historical_validation_dataset"

@router.post("/ingest/nse-history")
def ingest_nse_history(req: NSEHistoryRequest):
    """Bounded historical bhavcopy backfill; repeat with the next date window."""
    start, end = date.fromisoformat(_parse_date(req.start_date)), date.fromisoformat(_parse_date(req.end_date))
    cutoff = date(2026, 11, 11)
    if start > end or (end-start).days > 365:
        raise HTTPException(422, "Choose an ordered date range no longer than 366 calendar days.")
    if end > date.today():
        raise HTTPException(422, "Historical backfill end_date cannot be in the future.")
    if req.dataset_class == "historical_validation_dataset" and end > cutoff:
        raise HTTPException(422, "Historical validation backfill must end on or before 2026-11-11.")
    if req.dataset_class == "post_cutoff_monitoring" and start <= cutoff:
        raise HTTPException(422, "Post-cutoff monitoring must start after 2026-11-11.")
    output = {"exchange": "NSE", "requested_start": start.isoformat(),
              "requested_end": end.isoformat(), "dataset_class": req.dataset_class,
              "adjustment_status": "RAW_UNADJUSTED", "days_checked": 0,
              "trading_days_attempted": 0, "rows_ingested": 0, "errors": []}
    day = start
    while day <= end and output["trading_days_attempted"] < req.max_sessions:
        if day.weekday() < 5:
            output["trading_days_attempted"] += 1
            try:
                rows, meta = _nse_bhavcopy(day)
                saved = _upsert_bars(rows, dataset_class=req.dataset_class)
                output["rows_ingested"] += saved["accepted_rows"]
            except Exception as exc:
                output["errors"].append({"date": day.isoformat(), "reason": str(exc)})
        output["days_checked"] += 1
        day += timedelta(days=1)
    output["next_start_date"] = day.isoformat() if day <= end else None
    output["status"] = "PARTIAL" if output["errors"] else "SUCCESS"
    output["persistence"] = "PostgreSQL" if os.getenv("DATABASE_URL") else "SQLite (ephemeral on Render)"
    return output

@router.get("/health")
def exchange_health():
    c, pg = _db()
    try:
        _init(c, pg)
        bars = c.execute("SELECT COUNT(*) AS n FROM mi_exchange_bars").fetchone()["n"]
        ev = c.execute("SELECT COUNT(*) AS n FROM mi_exchange_evidence").fetchone()["n"]
        quality = c.execute("""SELECT
            COALESCE(SUM(CASE WHEN adjustment_status='RAW_UNADJUSTED' THEN 1 ELSE 0 END),0) AS raw_unadjusted_rows,
            COALESCE(SUM(CASE WHEN adjustment_status='ADJUSTED_TOTAL_RETURN'
                AND adjusted_close IS NOT NULL AND length(adjustment_manifest_sha256)=64 THEN 1 ELSE 0 END),0) AS adjusted_total_return_candidate_rows,
            COALESCE(SUM(CASE WHEN dataset_class='historical_validation_dataset' THEN 1 ELSE 0 END),0) AS historical_validation_rows,
            COALESCE(SUM(CASE WHEN dataset_class='post_cutoff_monitoring' THEN 1 ELSE 0 END),0) AS post_cutoff_monitoring_rows
            FROM mi_exchange_bars""").fetchone()
        verified = c.execute("""SELECT COUNT(*) AS n FROM mi_exchange_bars b
            JOIN mi_data_manifests m ON b.adjustment_manifest_sha256=m.manifest_sha256
            WHERE b.adjustment_status='ADJUSTED_TOTAL_RETURN' AND b.adjusted_close IS NOT NULL
            AND m.adjustment_status='ADJUSTED_TOTAL_RETURN' AND m.validation_status='VERIFIED'""").fetchone()["n"]
        quality = dict(quality)
        quality["adjusted_total_return_rows"] = int(verified)
        quality["raw_unadjusted_rows"] = max(0, int(bars) - int(verified))
        quality["verified_manifest_count"] = c.execute(
            "SELECT COUNT(*) AS n FROM mi_data_manifests WHERE adjustment_status='ADJUSTED_TOTAL_RETURN' AND validation_status='VERIFIED'"
        ).fetchone()["n"]
        return {"status": "implemented", "bar_rows": bars, "evidence_rows": ev,
                "data_quality": quality, "schema_version": 4,
                "database": "PostgreSQL" if pg else "SQLite_EPHEMERAL_NOT_PRODUCTION_SAFE",
                "nse_bhavcopy": "official EOD full-bhavcopy connector",
                "bse_feed": "authorized JSON adapter " + ("configured" if os.getenv("MARKETINTEL_BSE_EOD_JSON_URL") else "NOT_CONFIGURED"),
                "filing_feeds": {"nse": bool(os.getenv("MARKETINTEL_NSE_FILINGS_JSON_URL")),
                                 "bse": bool(os.getenv("MARKETINTEL_BSE_FILINGS_JSON_URL"))},
                "limitations": ["BSE and filings require authorized feed URLs/entitlements.",
                                "Exchange data ingestion does not by itself establish source independence."]}
    finally:
        c.close()

class BacktestRequest(BaseModel):
    symbols: list[str] = Field(min_length=1, max_length=100)
    exchange: Literal["NSE", "BSE"] = "NSE"
    start_date: str
    end_date: str
    lookback_days: int = Field(default=20, ge=5, le=250)
    entry_return_pct: float = Field(default=5.0, ge=0, le=100)
    exit_return_pct: float = Field(default=0.0, ge=-50, le=50)
    holding_days: int = Field(default=20, ge=1, le=250)
    cost_bps: float = Field(default=20, ge=0, le=500)
    slippage_bps: float = Field(default=10, ge=0, le=500)
    test_fraction: float = Field(default=0.3, gt=0.1, lt=0.5)
    benchmark_symbol: str | None = None

def _bars(exchange, symbol, start, end):
    c, pg = _db()
    try:
        _init(c, pg)
        q = _sql(pg, """SELECT trade_date,open,high,low,close,volume,source_url,dataset_class,
            adjustment_status,adjustment_manifest_sha256,adjusted_open,adjusted_high,adjusted_low,adjusted_close
            FROM mi_exchange_bars WHERE exchange=? AND symbol=? AND trade_date>=? AND trade_date<=?
            ORDER BY trade_date""")
        return [dict(r) for r in c.execute(q, (exchange, symbol, start, end)).fetchall()]
    finally:
        c.close()

def _run_symbol(rows, req, costs):
    n = len(rows)
    if n < max(80, req.lookback_days + req.holding_days + 10):
        return {"status": "INSUFFICIENT_HISTORY", "bars": n, "minimum_bars": max(80, req.lookback_days + req.holding_days + 10)}
    split = int(n * (1 - req.test_fraction))
    # Signals are generated from the close known at t; entry occurs at t+1 open.
    trades, equity, peak, max_dd = [], 1.0, 1.0, 0.0
    i = max(req.lookback_days, split)
    while i < n - 1:
        past = rows[i-req.lookback_days:i]
        ref = past[0]["close"]
        momentum = (rows[i]["close"] / ref - 1) * 100
        if momentum < req.entry_return_pct:
            i += 1
            continue
        entry_i = i + 1
        exit_i = min(n - 1, entry_i + req.holding_days - 1)
        for j in range(entry_i, min(n - 1, entry_i + req.holding_days)):
            if rows[j]["close"] / rows[entry_i]["open"] - 1 <= req.exit_return_pct / 100:
                exit_i = j
                break
        entry = rows[entry_i]["open"]
        exit_price = rows[exit_i]["close"]
        gross = (exit_price / entry - 1) * 100
        net = gross - costs
        trades.append({"entry_date": rows[entry_i]["trade_date"], "exit_date": rows[exit_i]["trade_date"],
                       "gross_return_pct": round(gross, 4), "net_return_pct": round(net, 4),
                       "holding_sessions": exit_i-entry_i+1})
        equity *= 1 + net/100
        peak = max(peak, equity)
        max_dd = max(max_dd, (peak-equity)/peak*100)
        i = exit_i + 1
    if not trades:
        return {"status": "NO_TRADES", "bars": n, "test_start": rows[split]["trade_date"], "trades": []}
    rets = [x["net_return_pct"] for x in trades]
    avg = sum(rets)/len(rets)
    variance = sum((x-avg)**2 for x in rets)/len(rets)
    sharpe = (avg / (variance**0.5) * (252/req.holding_days)**0.5) if variance > 1e-12 else None
    first = datetime.fromisoformat(rows[split]["trade_date"])
    last = datetime.fromisoformat(rows[-1]["trade_date"])
    years = max((last-first).days/365.25, 1/252)
    cagr = (equity ** (1/years)-1)*100 if equity > 0 else -100
    return {"status": "BACKTESTED", "bars": n, "train_bars": split,
            "out_of_sample_bars": n-split, "test_start": rows[split]["trade_date"],
            "trades": len(trades), "win_rate_pct": round(sum(x>0 for x in rets)/len(rets)*100,2),
            "average_trade_return_pct": round(avg,3), "total_return_pct": round((equity-1)*100,3),
            "cagr_pct": round(cagr,3), "max_drawdown_pct": round(max_dd,3),
            "trade_sharpe_annualized": round(sharpe,3) if sharpe is not None else None,
            "costs_pct_per_round_trip": round(costs,4),
            "trade_log": trades[-100:]}

@BACKTEST.post("/run")
def run_backtest(req: BacktestRequest):
    start, end = _parse_date(req.start_date), _parse_date(req.end_date)
    if start >= end:
        raise HTTPException(422, "start_date must precede end_date.")
    cost = (req.cost_bps + req.slippage_bps) * 2 / 100
    results = {}
    for raw in req.symbols:
        symbol = _clean_symbol(raw)
        if not symbol:
            continue
        rows = [r for r in _bars(req.exchange, symbol, start, end)
                if r.get("dataset_class") == "historical_validation_dataset"]
        manifest_hashes = {str(r.get("adjustment_manifest_sha256") or "") for r in rows}
        verified_manifests = {h: verify_adjustment_manifest(h) for h in manifest_hashes if h}
        raw_rows = [r for r in rows if r.get("adjustment_status") != "ADJUSTED_TOTAL_RETURN"
                    or not r.get("adjustment_manifest_sha256")
                    or len(str(r.get("adjustment_manifest_sha256"))) != 64
                    or not verified_manifests.get(str(r.get("adjustment_manifest_sha256")))
                    or any(r.get(k) is None for k in ("adjusted_open","adjusted_high","adjusted_low","adjusted_close"))]
        if raw_rows:
            results[symbol] = {"status": "BLOCKED_UNADJUSTED_DATA", "bars": len(rows),
                               "unadjusted_rows": len(raw_rows),
                               "required_adjustment": "ADJUSTED_TOTAL_RETURN",
                               "required_manifest": "SHA-256 manifest hash",
                               "trade_execution": False}
        else:
            adjusted = [{**r, "open":r["adjusted_open"], "high":r["adjusted_high"],
                         "low":r["adjusted_low"], "close":r["adjusted_close"]} for r in rows]
            results[symbol] = _run_symbol(adjusted, req, cost)
    benchmark = None
    if req.benchmark_symbol:
        b = [r for r in _bars(req.exchange, _clean_symbol(req.benchmark_symbol), start, end)
             if r.get("dataset_class") == "historical_validation_dataset"]
        benchmark_hashes = {str(r.get("adjustment_manifest_sha256") or "") for r in b}
        verified_benchmark_manifests = {h: verify_adjustment_manifest(h) for h in benchmark_hashes if h}
        bad_benchmark = [r for r in b if r.get("adjustment_status") != "ADJUSTED_TOTAL_RETURN"
                         or not r.get("adjustment_manifest_sha256")
                         or len(str(r.get("adjustment_manifest_sha256"))) != 64
                         or not verified_benchmark_manifests.get(str(r.get("adjustment_manifest_sha256")))
                         or r.get("adjusted_close") is None]
        if bad_benchmark:
            benchmark = {"symbol": _clean_symbol(req.benchmark_symbol),
                         "status": "BLOCKED_UNADJUSTED_DATA", "bars": len(b),
                         "unadjusted_rows": len(bad_benchmark)}
        elif len(b) >= 2:
            benchmark = {"symbol": _clean_symbol(req.benchmark_symbol),
                         "status": "ADJUSTED_TOTAL_RETURN",
                         "buy_hold_return_pct": round((b[-1]["adjusted_close"]/b[0]["adjusted_close"]-1)*100,3),
                         "bars": len(b)}
    return {"generated_at": now_utc().isoformat(), "exchange": req.exchange,
            "period": {"start": start, "end": end}, "strategy": "lookback momentum threshold; next-session open entry; threshold/holding exit",
            "cost_model": {"brokerage_taxes_and_fees_bps_per_side": req.cost_bps,
                           "slippage_bps_per_side": req.slippage_bps},
            "results": results, "benchmark": benchmark,
            "bias_controls": {"signal_uses_only_prior_and_current_close": True,
              "execution_at_next_session_open": True, "chronological_out_of_sample_split": True,
              "survivorship_bias_free_universe": False, "corporate_action_adjustment": "REQUIRED_ADJUSTED_TOTAL_RETURN; RAW_UNADJUSTED_BLOCKED",
              "delisted_symbols": "include explicitly where historical data exists"},
            "limitations": ["This is a baseline research backtest, not a validated investment model.",
              "Historical universe membership and corporate-action adjusted total-return series are required for robust survivorship/dividend control.",
              "Costs are user assumptions; taxes, liquidity impact and market-specific circuit/auction constraints need calibration.",
              "No order is placed and no result is a forecast."]}

@BACKTEST.get("/health")
def backtest_health():
    c, pg = _db()
    try:
        _init(c, pg)
        count = c.execute("SELECT COUNT(*) AS n FROM mi_exchange_bars").fetchone()["n"]
        quality = c.execute("""SELECT
            COALESCE(SUM(CASE WHEN adjustment_status='ADJUSTED_TOTAL_RETURN'
                AND adjusted_close IS NOT NULL AND adjustment_manifest_sha256<>'' THEN 1 ELSE 0 END),0) AS adjusted_candidates
            FROM mi_exchange_bars""").fetchone()
        verified = c.execute("""SELECT COUNT(*) AS n FROM mi_exchange_bars b
            JOIN mi_data_manifests m ON b.adjustment_manifest_sha256=m.manifest_sha256
            WHERE b.adjustment_status='ADJUSTED_TOTAL_RETURN' AND b.adjusted_close IS NOT NULL
            AND m.adjustment_status='ADJUSTED_TOTAL_RETURN' AND m.validation_status='VERIFIED'""").fetchone()["n"]
        quality = {"raw_unadjusted_rows": max(0, int(count)-int(verified)),
                   "adjusted_total_return_candidate_rows": int(quality["adjusted_candidates"] or 0),
                   "adjusted_total_return_rows": int(verified)}
        return {"status": "implemented", "available_bars": count,
                "data_quality": quality,
                "database": "PostgreSQL" if pg else "SQLite_EPHEMERAL_NOT_PRODUCTION_SAFE",
                "minimum_history": "80+ daily bars per symbol; longer is preferable",
                "model_validation": "not certified; run walk-forward/out-of-sample and benchmark tests",
                "trade_execution": False}
    finally:
        c.close()
