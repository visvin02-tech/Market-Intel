#!/usr/bin/env python3
"""Backfill official NSE EOD bars into MarketIntel through its authenticated ingestion API.

No database credentials are read here. The Render API writes to its already configured
PostgreSQL database. The only credential required is the existing API token supplied
through the GitHub Actions secret MARKETINTEL_API_TOKEN.
"""
from __future__ import annotations

import json
import os
import sys
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


DEFAULT_BASE_URL = "https://marketintel-v12-o4qc.onrender.com"
MODEL_CUTOFF = date(2026, 11, 11)


def request_json(method: str, url: str, token: str, payload: dict | None = None, timeout: int = 600) -> dict:
    headers = {"Accept": "application/json"}
    if token:
        headers["Authorization"] = "Bearer " + token
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload, separators=(",", ":")).encode("utf-8")
    req = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(req, timeout=timeout) as response:
            raw = response.read().decode("utf-8")
            return json.loads(raw) if raw else {}
    except HTTPError as exc:
        body = exc.read().decode("utf-8", errors="replace")
        raise RuntimeError(f"{method} {url.split('?')[0]} returned HTTP {exc.code}: {body[:500]}") from exc
    except URLError as exc:
        raise RuntimeError(f"{method} {url.split('?')[0]} network error: {exc.reason}") from exc


def choose_window(mode: str, start_text: str, end_text: str) -> tuple[date, date, int, str]:
    if mode == "daily":
        end = datetime.now(timezone.utc).date() - timedelta(days=1)
        start = end - timedelta(days=7)
        return start, end, 10, "post_cutoff_monitoring"
    start = date.fromisoformat(start_text or "2020-01-01")
    end = date.fromisoformat(end_text or MODEL_CUTOFF.isoformat())
    if end > MODEL_CUTOFF:
        raise ValueError(f"Historical model backfill must not exceed cutoff {MODEL_CUTOFF.isoformat()}. Use daily mode for post-cutoff monitoring.")
    if start >= end:
        raise ValueError("start_date must be earlier than end_date")
    return start, end, 30, "historical_validation_dataset"


def wait_for_api(base: str, token: str, requester=request_json, attempts: int = 20, delay_seconds: int = 15):
    last_error = None
    for attempt in range(attempts):
        try:
            admin = requester("GET", base + "/api/admin/development-logbook?limit=1", token)
            health = requester("GET", base + "/api/exchange-intelligence/health", "")
            if isinstance(admin, dict) and "items" in admin and health.get("database_size_bytes") is not None:
                return admin, health
            last_error = RuntimeError("Required authenticated logbook or database-size readiness field is not available yet.")
        except RuntimeError as exc:
            if "HTTP 401" in str(exc):
                raise
            last_error = exc
        if attempt + 1 < attempts:
            time.sleep(delay_seconds)
    raise RuntimeError(f"Production API did not become ready for safe ingestion: {last_error}")


def run_backfill(start: date, end: date, mode: str, api_base: str, token: str, requester=request_json, max_sessions: int = 30, soft_limit_bytes: int = 800_000_000) -> dict:
    if not token:
        raise RuntimeError("MARKETINTEL_API_TOKEN is required; no unauthenticated ingest will be attempted.")
    base = api_base.rstrip("/")
    admin, before = wait_for_api(base, token, requester=requester)
    before_rows = int(before.get("bar_rows", 0))
    before_size = before.get("database_size_bytes")
    if before_size is None:
        raise RuntimeError("Health endpoint did not report database_size_bytes; free-tier storage safety cannot be established.")
    before_size = int(before_size)
    if before_size >= soft_limit_bytes:
        raise RuntimeError(f"Database size {before_size} is already at or above the configured soft limit {soft_limit_bytes}; stopping before ingestion.")
    summary = {
        "mode": mode, "start_date": start.isoformat(), "end_date": end.isoformat(),
        "cutoff": MODEL_CUTOFF.isoformat(), "dataset_class": "post_cutoff_monitoring" if mode == "daily" else "historical_validation_dataset",
        "source": "Official NSE EOD full-bhavcopy API", "price_adjustment": "RAW_UNADJUSTED",
        "bar_rows_before": before_rows, "database_size_before_bytes": before_size,
        "database_size_soft_limit_bytes": soft_limit_bytes,
        "rows_ingested": 0, "sessions_attempted": 0,
        "errors": [], "batches": [], "storage_limit_reached": False,
    }
    cursor = start
    while cursor <= end:
        window_end = min(cursor + timedelta(days=364), end)
        while cursor <= window_end:
            payload = {"start_date": cursor.isoformat(), "end_date": window_end.isoformat(), "max_sessions": max_sessions}
            result = requester("POST", base + "/api/exchange-intelligence/ingest/nse-history", token, payload)
            batch = {
                "requested_start": result.get("requested_start", cursor.isoformat()),
                "requested_end": result.get("requested_end", window_end.isoformat()),
                "trading_days_attempted": int(result.get("trading_days_attempted", 0)),
                "rows_ingested": int(result.get("rows_ingested", 0)),
                "status": result.get("status", "UNKNOWN"),
                "errors": result.get("errors", []),
                "next_start_date": result.get("next_start_date"),
            }
            summary["batches"].append(batch)
            summary["rows_ingested"] += batch["rows_ingested"]
            summary["sessions_attempted"] += batch["trading_days_attempted"]
            summary["errors"].extend(batch["errors"])
            next_text = batch["next_start_date"]
            if next_text:
                next_date = date.fromisoformat(next_text)
                if next_date <= cursor:
                    raise RuntimeError("NSE ingestion API returned a non-advancing next_start_date.")
                cursor = next_date
            else:
                cursor = window_end + timedelta(days=1)
            size_check = requester("GET", base + "/api/exchange-intelligence/health", "")
            current_size = size_check.get("database_size_bytes")
            if current_size is None:
                raise RuntimeError("Health endpoint stopped reporting database_size_bytes during ingestion.")
            if int(current_size) >= soft_limit_bytes:
                summary["storage_limit_reached"] = True
                summary["database_size_at_stop_bytes"] = int(current_size)
                break
            time.sleep(0.25)
        if summary["storage_limit_reached"]:
            break
        # Next 365-day window begins at the day after the completed window.
    after = requester("GET", base + "/api/exchange-intelligence/health", "")
    summary["bar_rows_after"] = int(after.get("bar_rows", 0))
    summary["database_size_after_bytes"] = after.get("database_size_bytes")
    summary["evidence_rows_after"] = int(after.get("evidence_rows", 0))
    summary["database"] = after.get("database", "UNKNOWN")
    error_rate = len(summary["errors"]) / max(summary["sessions_attempted"], 1)
    summary["error_rate"] = round(error_rate, 4)
    if summary["rows_ingested"] <= 0:
        status = "FAIL"
    elif summary["storage_limit_reached"]:
        status = "PARTIAL"
    elif error_rate > 0.25:
        status = "PARTIAL"
    elif summary["errors"]:
        status = "PARTIAL"
    else:
        status = "PASS"
    summary["status"] = status
    summary["completed_at_utc"] = datetime.now(timezone.utc).isoformat()
    event_type = "NSE_EOD_DAILY_INGEST" if mode == "daily" else "NSE_EOD_HISTORICAL_BACKFILL"
    log_entry = {
        "event_type": event_type,
        "actor": "MarketIntel GitHub Actions",
        "repository": os.getenv("GITHUB_REPOSITORY", "visvin02-tech/Market-Intel"),
        "branch": os.getenv("GITHUB_REF_NAME", ""),
        "commit_sha": os.getenv("GITHUB_SHA", ""),
        "workflow_run_id": os.getenv("GITHUB_RUN_ID", ""),
        "status": status,
        "details": {
            "mode": mode, "start_date": summary["start_date"], "end_date": summary["end_date"],
            "rows_ingested": summary["rows_ingested"], "bar_rows_after": summary["bar_rows_after"],
            "database_size_before_bytes": summary["database_size_before_bytes"],
            "database_size_after_bytes": summary["database_size_after_bytes"],
            "database_size_soft_limit_bytes": summary["database_size_soft_limit_bytes"],
            "storage_limit_reached": summary["storage_limit_reached"],
            "sessions_attempted": summary["sessions_attempted"], "error_count": len(summary["errors"]),
            "error_rate": summary["error_rate"], "source": summary["source"],
            "price_adjustment": summary["price_adjustment"], "dataset_class": summary["dataset_class"],
            "model_cutoff": MODEL_CUTOFF.isoformat(), "database": summary["database"],
        },
    }
    summary["logbook_append"] = requester("POST", base + "/api/admin/development-logbook", token, log_entry)
    return summary


def main() -> int:
    token = os.getenv("MARKETINTEL_API_TOKEN", "")
    api_base = os.getenv("MARKETINTEL_API_BASE_URL", DEFAULT_BASE_URL)
    event_name = os.getenv("GITHUB_EVENT_NAME", "")
    mode = os.getenv("MODE", "daily" if event_name == "schedule" else "backfill").strip().lower()
    if mode not in {"backfill", "daily"}:
        raise SystemExit("MODE must be backfill or daily")
    start, end, max_sessions, dataset_class = choose_window(mode, os.getenv("START_DATE", ""), os.getenv("END_DATE", ""))
    soft_limit = int(os.getenv("MARKETINTEL_DB_SIZE_SOFT_LIMIT_BYTES", "800000000"))
    result = run_backfill(start, end, mode, api_base, token, max_sessions=max_sessions, soft_limit_bytes=soft_limit)
    result["dataset_class"] = dataset_class
    out = Path("artifacts")
    out.mkdir(parents=True, exist_ok=True)
    (out / "nse_history_backfill.json").write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k not in {"errors", "batches"}}, indent=2))
    return 0 if result["status"] in {"PASS", "PARTIAL"} else 1


if __name__ == "__main__":
    sys.exit(main())
