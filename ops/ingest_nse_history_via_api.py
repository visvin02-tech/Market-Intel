#!/usr/bin/env python3
"""Backfill official NSE EOD bars through the protected MarketIntel API.

No database credentials are read here. Prefer a fresh audience-bound GitHub Actions
OIDC token for each protected request; retain MARKETINTEL_API_TOKEN only as fallback.
"""
from __future__ import annotations

import json
import os
import sys
import time
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urlencode


DEFAULT_BASE_URL = "https://marketintel-v12-o4qc.onrender.com"
MODEL_CUTOFF = date(2026, 11, 11)


def _actions_oidc_available() -> bool:
    return bool(os.getenv("ACTIONS_ID_TOKEN_REQUEST_URL") and os.getenv("ACTIONS_ID_TOKEN_REQUEST_TOKEN"))


def _issue_actions_oidc_token() -> str:
    """Fetch a fresh short-lived audience-bound token without logging its value."""
    base = os.environ["ACTIONS_ID_TOKEN_REQUEST_URL"]
    request_token = os.environ["ACTIONS_ID_TOKEN_REQUEST_TOKEN"]
    url = base + ("&" if "?" in base else "?") + urlencode({"audience": "marketintel-nse-ingestion"})
    req = Request(url, headers={"Authorization": "Bearer " + request_token})
    with urlopen(req, timeout=20) as response:
        value = json.loads(response.read().decode("utf-8")).get("value", "")
    if not value or len(value) > 8192:
        raise RuntimeError("GitHub Actions OIDC token missing or invalid length")
    print("::add-mask::" + value)
    return value


def request_json(method: str, url: str, token: str, payload: dict | None = None, timeout: int = 600) -> dict:
    headers = {"Accept": "application/json"}
    bearer = token or (_issue_actions_oidc_token() if _actions_oidc_available() else "")
    if bearer:
        headers["Authorization"] = "Bearer " + bearer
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
        end = datetime.now(ZoneInfo("Asia/Kolkata")).date()
        start = max(end - timedelta(days=7), MODEL_CUTOFF + timedelta(days=1))
        return start, end, 10, "post_cutoff_monitoring"
    start = date.fromisoformat(start_text or "2020-01-01")
    end = date.fromisoformat(end_text or MODEL_CUTOFF.isoformat())
    if end > MODEL_CUTOFF:
        raise ValueError(f"Historical model backfill must not exceed cutoff {MODEL_CUTOFF.isoformat()}. Use daily mode for post-cutoff monitoring.")
    if start >= end:
        raise ValueError("start_date must be earlier than end_date")
    return start, end, 30, "historical_validation_dataset"


def run_backfill(start: date, end: date, mode: str, api_base: str, token: str, requester=request_json, max_sessions: int = 30, dataset_class: str | None = None) -> dict:
    if not token and not _actions_oidc_available():
        raise RuntimeError("MARKETINTEL_API_TOKEN or GitHub Actions OIDC identity is required; no unauthenticated ingest will be attempted.")
    base = api_base.rstrip("/")
    dataset_class = dataset_class or ("post_cutoff_monitoring" if mode == "daily" else "historical_validation_dataset")
    if dataset_class not in {"historical_validation_dataset", "post_cutoff_monitoring"}:
        raise ValueError("unsupported dataset class")
    admin = requester("GET", base + "/api/admin/development-logbook?limit=1", token)
    if not isinstance(admin, dict) or "items" not in admin:
        raise RuntimeError("Authenticated development logbook preflight did not return the expected response.")
    before = requester("GET", base + "/api/exchange-intelligence/health", "")
    if int(before.get("schema_version", 0)) < 4:
        raise RuntimeError("Production exchange schema v4 is not deployed; refusing ingestion.")
    if before.get("database") != "PostgreSQL":
        raise RuntimeError("MarketIntel ingestion target is not durable PostgreSQL.")
    before_rows = int(before.get("bar_rows", 0))
    summary = {
        "mode": mode, "start_date": start.isoformat(), "end_date": end.isoformat(),
        "cutoff": MODEL_CUTOFF.isoformat(), "dataset_class": dataset_class,
        "source": "Official NSE EOD full-bhavcopy API", "price_adjustment": "RAW_UNADJUSTED",
        "bar_rows_before": before_rows, "rows_ingested": 0, "sessions_attempted": 0,
        "errors": [], "batches": [],
    }
    cursor = start
    while cursor <= end:
        window_end = min(cursor + timedelta(days=364), end)
        while cursor <= window_end:
            payload = {"start_date": cursor.isoformat(), "end_date": window_end.isoformat(), "max_sessions": max_sessions, "dataset_class": dataset_class}
            result = requester("POST", base + "/api/exchange-intelligence/ingest/nse-history", token, payload)
            batch = {
                "requested_start": result.get("requested_start", cursor.isoformat()),
                "requested_end": result.get("requested_end", window_end.isoformat()),
                "trading_days_attempted": int(result.get("trading_days_attempted", 0)),
                "rows_ingested": int(result.get("rows_ingested", 0)),
                "status": result.get("status", "UNKNOWN"),
                "dataset_class": result.get("dataset_class"),
                "adjustment_status": result.get("adjustment_status"),
                "errors": result.get("errors", []),
                "next_start_date": result.get("next_start_date"),
            }
            if batch["status"] not in {"SUCCESS", "PARTIAL"}:
                raise RuntimeError("NSE ingestion API returned an unsuccessful batch status.")
            if batch["dataset_class"] != dataset_class or batch["adjustment_status"] != "RAW_UNADJUSTED":
                raise RuntimeError("NSE ingestion API returned unexpected dataset or adjustment metadata.")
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
            time.sleep(0.25)
        # Next 365-day window begins at the day after the completed window.
    after = requester("GET", base + "/api/exchange-intelligence/health", "")
    summary["bar_rows_after"] = int(after.get("bar_rows", 0))
    summary["evidence_rows_after"] = int(after.get("evidence_rows", 0))
    summary["database"] = after.get("database", "UNKNOWN")
    summary["data_quality_after"] = after.get("data_quality", {})
    if summary["database"] != "PostgreSQL":
        raise RuntimeError("Post-ingestion verification did not confirm PostgreSQL persistence.")
    if summary["bar_rows_after"] < before_rows or summary["bar_rows_after"] <= 0:
        raise RuntimeError("Post-ingestion bar count did not verify durable persistence.")
    error_rate = len(summary["errors"]) / max(summary["sessions_attempted"], 1)
    summary["error_rate"] = round(error_rate, 4)
    if summary["rows_ingested"] <= 0:
        status = "FAIL"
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
            "sessions_attempted": summary["sessions_attempted"], "error_count": len(summary["errors"]),
            "error_rate": summary["error_rate"], "source": summary["source"],
            "price_adjustment": summary["price_adjustment"], "dataset_class": summary["dataset_class"],
            "model_cutoff": MODEL_CUTOFF.isoformat(), "database": summary["database"],
        },
    }
    summary["logbook_append"] = requester("POST", base + "/api/admin/development-logbook", token, log_entry)
    if not isinstance(summary["logbook_append"], dict) or not summary["logbook_append"].get("id"):
        raise RuntimeError("Development logbook append did not return a persisted record ID.")
    return summary


def main() -> int:
    token = os.getenv("MARKETINTEL_API_TOKEN", "")
    api_base = os.getenv("MARKETINTEL_API_BASE_URL", DEFAULT_BASE_URL)
    event_name = os.getenv("GITHUB_EVENT_NAME", "")
    mode = os.getenv("MODE", "daily" if event_name == "schedule" else "backfill").strip().lower()
    if mode not in {"backfill", "daily"}:
        raise SystemExit("MODE must be backfill or daily")
    start, end, max_sessions, dataset_class = choose_window(mode, os.getenv("START_DATE", ""), os.getenv("END_DATE", ""))
    result = run_backfill(start, end, mode, api_base, token, max_sessions=max_sessions, dataset_class=dataset_class)
    out = Path("artifacts")
    out.mkdir(parents=True, exist_ok=True)
    (out / "nse_history_backfill.json").write_text(json.dumps(result, indent=2, sort_keys=True), encoding="utf-8")
    print(json.dumps({k: v for k, v in result.items() if k not in {"errors", "batches"}}, indent=2))
    return 0 if result["status"] in {"PASS", "PARTIAL"} else 1


if __name__ == "__main__":
    sys.exit(main())
