"""Read-only production readiness checks; never exposes secret values."""
import os
import sqlite3
from pathlib import Path
from urllib.parse import urlparse
from fastapi import APIRouter

router = APIRouter(prefix="/api/system", tags=["system-readiness"])
REQUIRED_TABLES = {"direction_ledger", "audit", "schema_migrations", "development_logbook", "mi_exchange_bars", "mi_exchange_evidence", "mi_data_manifests"}


def database_identity(url):
    host = (urlparse(url).hostname or "").lower()
    provider = "PostgreSQL-compatible"
    detected_region = ""
    if host.endswith(".neon.tech"):
        provider = "Neon"
        region_map = {
            "us-west-2": "oregon", "us-east-2": "ohio",
            "eu-central-1": "frankfurt", "ap-southeast-1": "singapore",
            "us-east-1": "virginia", "eu-west-1": "ireland",
        }
        for marker, region in region_map.items():
            if marker in host:
                detected_region = region
                break
    elif host.endswith(".supabase.co"):
        provider = "Supabase"
    elif host.endswith(".render.com"):
        provider = "Render"
        for region in ("oregon", "singapore", "frankfurt", "ohio", "virginia"):
            if region in host:
                detected_region = region
                break
    elif "prisma-data.net" in host:
        provider = "Prisma Postgres"
    elif "aivencloud.com" in host:
        provider = "Aiven"
    override = os.getenv("MARKETINTEL_DATABASE_REGION", "").strip().lower()
    region = override or detected_region or "UNKNOWN"
    return {
        "provider": provider,
        "region": region,
        "region_source": "environment_override" if override else ("hostname" if detected_region else "not_exposed_by_provider_hostname"),
    }

def database_probe():
    url = os.getenv("DATABASE_URL", "").strip()
    if url:
        try:
            import psycopg
            with psycopg.connect(url, connect_timeout=5, sslmode="require") as conn:
                with conn.cursor() as cur:
                    cur.execute("SELECT 1")
                    cur.fetchone()
                    cur.execute(
                        "SELECT table_name FROM information_schema.tables "
                        "WHERE table_schema = current_schema() AND table_type = 'BASE TABLE'"
                    )
                    tables = sorted(row[0] for row in cur.fetchall())
                    missing = sorted(REQUIRED_TABLES - set(tables))
                    migration_version = 0
                    market_data_bar_rows = 0
                    market_data_evidence_rows = 0
                    raw_unadjusted_rows = 0
                    adjusted_total_return_rows = 0
                    historical_validation_rows = 0
                    post_cutoff_monitoring_rows = 0
                    if "schema_migrations" in tables:
                        cur.execute("SELECT COALESCE(MAX(version), 0) FROM schema_migrations")
                        migration_version = int(cur.fetchone()[0])
                    if "mi_exchange_bars" in tables:
                        cur.execute("SELECT COUNT(*) FROM mi_exchange_bars")
                        market_data_bar_rows = int(cur.fetchone()[0])
                        cur.execute("""SELECT
                            COALESCE(SUM(CASE WHEN b.adjustment_status!='ADJUSTED_TOTAL_RETURN'
                                OR b.adjusted_close IS NULL OR m.manifest_sha256 IS NULL
                                OR m.adjustment_status!='ADJUSTED_TOTAL_RETURN'
                                OR m.validation_status!='VERIFIED' THEN 1 ELSE 0 END),0),
                            COALESCE(SUM(CASE WHEN b.adjustment_status='ADJUSTED_TOTAL_RETURN'
                                AND b.adjusted_close IS NOT NULL AND m.manifest_sha256 IS NOT NULL
                                AND m.adjustment_status='ADJUSTED_TOTAL_RETURN'
                                AND m.validation_status='VERIFIED' THEN 1 ELSE 0 END),0),
                            COALESCE(SUM(CASE WHEN b.dataset_class='historical_validation_dataset' THEN 1 ELSE 0 END),0),
                            COALESCE(SUM(CASE WHEN b.dataset_class='post_cutoff_monitoring' THEN 1 ELSE 0 END),0)
                            FROM mi_exchange_bars b LEFT JOIN mi_data_manifests m
                            ON b.adjustment_manifest_sha256=m.manifest_sha256""")
                        quality = cur.fetchone()
                        raw_unadjusted_rows, adjusted_total_return_rows, historical_validation_rows, post_cutoff_monitoring_rows = map(int, quality)
                    if "mi_exchange_evidence" in tables:
                        cur.execute("SELECT COUNT(*) FROM mi_exchange_evidence")
                        market_data_evidence_rows = int(cur.fetchone()[0])
            logbook_info = {}
            for table_name in ("development_logbook", "programme_logbook"):
                if table_name in tables:
                    with psycopg.connect(url, connect_timeout=5, sslmode="require") as log_conn:
                        with log_conn.cursor() as log_cur:
                            log_cur.execute(f"SELECT COUNT(*) FROM {table_name}")
                            row_count = int(log_cur.fetchone()[0])
                            log_cur.execute(
                                "SELECT column_name, data_type FROM information_schema.columns "
                                "WHERE table_schema = current_schema() AND table_name = %s "
                                "ORDER BY ordinal_position", (table_name,)
                            )
                            columns = [{"name": row[0], "type": row[1]} for row in log_cur.fetchall()]
                    logbook_info[table_name] = {"rows": row_count, "columns": columns}
            return {
                "configured": True, "reachable": True, "engine": "postgresql",
                "persistence": "database", "schema_ready": not missing,
                "provider_region": database_identity(url),
                "tables": tables, "missing_tables": missing,
                "migration_version": migration_version,
                "logbook_tables": logbook_info,
                "market_data_bar_rows": market_data_bar_rows,
                "market_data_evidence_rows": market_data_evidence_rows,
                "raw_unadjusted_rows": raw_unadjusted_rows,
                "adjusted_total_return_rows": adjusted_total_return_rows,
                "historical_validation_rows": historical_validation_rows,
                "post_cutoff_monitoring_rows": post_cutoff_monitoring_rows,
            }
        except Exception as exc:
            return {
                "configured": True, "reachable": False, "engine": "postgresql",
                "persistence": "unknown", "schema_ready": False,
                "error_class": type(exc).__name__,
            }

    path = Path(os.getenv("MARKETINTEL_DB", "marketintel_v12.db"))
    if not path.exists():
        return {
            "configured": False, "reachable": False, "engine": "sqlite",
            "persistence": "ephemeral_on_render", "schema_ready": False,
            "path_exists": False,
            "warning": "DATABASE_URL is not configured; Render filesystem is ephemeral.",
        }
    try:
        conn = sqlite3.connect(str(path))
        try:
            rows = conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%'"
            ).fetchall()
            tables = sorted(row[0] for row in rows)
            market_data_bar_rows = conn.execute("SELECT COUNT(*) FROM mi_exchange_bars").fetchone()[0] if "mi_exchange_bars" in tables else 0
            market_data_evidence_rows = conn.execute("SELECT COUNT(*) FROM mi_exchange_evidence").fetchone()[0] if "mi_exchange_evidence" in tables else 0
            raw_unadjusted_rows = adjusted_total_return_rows = historical_validation_rows = post_cutoff_monitoring_rows = 0
            if "mi_exchange_bars" in tables:
                quality = conn.execute("""SELECT
                    COALESCE(SUM(CASE WHEN b.adjustment_status!='ADJUSTED_TOTAL_RETURN'
                        OR b.adjusted_close IS NULL OR m.manifest_sha256 IS NULL
                        OR m.adjustment_status!='ADJUSTED_TOTAL_RETURN'
                        OR m.validation_status!='VERIFIED' THEN 1 ELSE 0 END),0),
                    COALESCE(SUM(CASE WHEN b.adjustment_status='ADJUSTED_TOTAL_RETURN'
                        AND b.adjusted_close IS NOT NULL AND m.manifest_sha256 IS NOT NULL
                        AND m.adjustment_status='ADJUSTED_TOTAL_RETURN'
                        AND m.validation_status='VERIFIED' THEN 1 ELSE 0 END),0),
                    COALESCE(SUM(CASE WHEN b.dataset_class='historical_validation_dataset' THEN 1 ELSE 0 END),0),
                    COALESCE(SUM(CASE WHEN b.dataset_class='post_cutoff_monitoring' THEN 1 ELSE 0 END),0)
                    FROM mi_exchange_bars b LEFT JOIN mi_data_manifests m
                    ON b.adjustment_manifest_sha256=m.manifest_sha256""").fetchone()
                raw_unadjusted_rows, adjusted_total_return_rows, historical_validation_rows, post_cutoff_monitoring_rows = map(int, quality)
        finally:
            conn.close()
        missing = sorted(REQUIRED_TABLES - set(tables))
        return {
            "configured": False, "reachable": True, "engine": "sqlite",
            "persistence": "ephemeral_on_render", "schema_ready": not missing,
            "path_exists": True, "tables": tables, "missing_tables": missing,
            "market_data_bar_rows": market_data_bar_rows,
            "market_data_evidence_rows": market_data_evidence_rows,
            "raw_unadjusted_rows": raw_unadjusted_rows,
            "adjusted_total_return_rows": adjusted_total_return_rows,
            "historical_validation_rows": historical_validation_rows,
            "post_cutoff_monitoring_rows": post_cutoff_monitoring_rows,
            "warning": "DATABASE_URL is not configured; Render filesystem is ephemeral.",
        }
    except Exception as exc:
        return {
            "configured": False, "reachable": False, "engine": "sqlite",
            "persistence": "unknown", "schema_ready": False,
            "error_class": type(exc).__name__,
        }

@router.get("/readiness")
def readiness():
    db = database_probe()
    provider = bool(os.getenv("MARKET_DATA_JSON_URL", "").strip())
    token = bool(os.getenv("MARKETINTEL_API_TOKEN", "").strip())
    research = bool(os.getenv("MARKETINTEL_RESEARCH_API_URL", "").strip())
    research_token = bool(os.getenv("MARKETINTEL_RESEARCH_API_TOKEN", "").strip())
    from storage_architecture import storage_status
    storage = storage_status()
    persistent_db_connected = bool(db.get("configured") and db.get("reachable") and db.get("schema_ready"))
    logbook_info = db.get("logbook_tables", {}).get("development_logbook", {})
    development_logbook_rows = int(logbook_info.get("rows", 0) or 0)
    development_logbook_ready = bool(persistent_db_connected and development_logbook_rows >= 1)
    stored_market_bars = int(db.get("market_data_bar_rows", 0) or 0)
    stored_market_evidence = int(db.get("market_data_evidence_rows", 0) or 0)
    raw_unadjusted_rows = int(db.get("raw_unadjusted_rows", 0) or 0)
    adjusted_total_return_rows = int(db.get("adjusted_total_return_rows", 0) or 0)
    historical_validation_rows = int(db.get("historical_validation_rows", 0) or 0)
    post_cutoff_monitoring_rows = int(db.get("post_cutoff_monitoring_rows", 0) or 0)
    checks = {
        "object_archive": {"code": "optional_r2_parquet_archive", "connected": storage["object_archive"] == "CONFIGURED", "status": storage["object_archive"], "details": {"missing_variables": storage["r2_missing_variables"], "format": storage["archive_format"]}},
        "market_data_adapter": {
            "code": "official_eod_connector_v1",
            "connected": provider or stored_market_bars > 0,
            "status": ("RAW_EOD_INGESTED_NOT_ADJUSTED" if stored_market_bars > 0 and adjusted_total_return_rows == 0 else
                       ("ADJUSTED_DATA_PRESENT_REQUIRES_REVIEW" if adjusted_total_return_rows > 0 else
                        ("CONFIGURED" if provider else "IMPLEMENTED_NOT_INGESTED"))),
            "details": {
                "external_provider_url_configured": provider,
                "official_nse_eod_backfill": "AVAILABLE",
                "stored_bar_rows": stored_market_bars,
                "stored_evidence_rows": stored_market_evidence,
                "raw_unadjusted_rows": raw_unadjusted_rows,
                "adjusted_total_return_rows": adjusted_total_return_rows,
                "historical_validation_rows": historical_validation_rows,
                "post_cutoff_monitoring_rows": post_cutoff_monitoring_rows,
                "adjusted_history_threshold_met": adjusted_total_return_rows >= 600,
                "note": "Raw NSE EOD observations are never accepted for stored decisions/backtests; point-in-time total-return adjustment and a manifest are required."
            }
        },
        "persistent_database": {
            "code": "implemented_v2", "connected": persistent_db_connected,
            "status": "CONNECTED" if persistent_db_connected else "NOT_CONNECTED",
            "details": db,
        },
        "development_logbook": {
            "code": "append_only_v2",
            "connected": development_logbook_ready,
            "status": "CONNECTED" if development_logbook_ready else "MISSING_OR_EMPTY",
            "details": {"rows": development_logbook_rows, "append_only": True}
        },
        "api_token": {"code": "implemented", "configured_on_render": token, "status": "CONFIGURED" if token else "MISSING"},
        "historical_predictive_decisions": {
            "code": "historical_only_v2",
            "connected": adjusted_total_return_rows >= 600,
            "status": ("BLOCKED_UNADJUSTED_DATA" if raw_unadjusted_rows > 0 and adjusted_total_return_rows == 0 else
                       ("INSUFFICIENT_ADJUSTED_HISTORY" if adjusted_total_return_rows < 600 else "ADJUSTED_DATA_PRESENT_REQUIRES_VALIDATION")),
            "path": "/api/historical/decision",
            "live_market_feed_required": False,
            "execution_eligible": False,
            "note": "Stored historical decisions fail closed unless all bars have adjusted total-return OHLC and a consistent 64-character manifest hash. No trade permission."
        },
        "scenario_decision_engine": {"code": "implemented_v1", "connected": True, "status": "AVAILABLE", "path": "/api/decision/scenarios", "note": "Probability-weighted BEAR/BASE/BULL Apply-or-Buy vs Wait/Avoid, risk limits, expected rupee outcomes and evidence fail-closed gate. Requires analyst-entered, sourced scenario assumptions."},
        "full_intelligence": {"code": "partial_api_foundation", "connected": research and research_token, "status": "CONNECTED" if research and research_token else "NOT_CONNECTED", "missing": [] if research and research_token else ["authorized research/evidence provider", "automated filings and source ingestion", "independent evidence verification", "historical comparable-outcome probability calibration"]},
        "dashboard": {"code": "deployed_builtin_dashboard", "connected": True, "status": "AVAILABLE", "path": "/dashboard", "features": ["readiness", "scenario decision lab"]},
        "end_to_end_trade": {
            "code": "fail_closed_preflight", "connected": False, "status": "BLOCKED_NO_TRADE",
            "missing": (["fresh licensed price feed"] if not provider else [])
                      + (["full research engine"] if not (research and research_token) else [])
                      + (["durable database"] if not persistent_db_connected else [])
                      + (["development logbook"] if not development_logbook_ready else [])
                      + (["adjusted total-return history and manifest"] if adjusted_total_return_rows < 600 else [])
                      + ["validated risk policy", "broker integration is intentionally disabled"]
        },
        "github_actions_secret": {"status": "OPERATOR_CHECK_REQUIRED", "note": "This service cannot read GitHub repository secret values. Verify current Actions secret configuration."}
    }
    critical_not_ready = (
        not persistent_db_connected or not development_logbook_ready or not provider or not token or
        not (research and research_token) or adjusted_total_return_rows < 600
    )
    return {
        "service": "MarketIntel",
        "overall": "NOT_PRODUCTION_READY" if critical_not_ready else "READY_FOR_REVIEW",
        "checks": checks,
        "storage_architecture": storage,
        "policy": "Scenario outputs are calculated from supplied assumptions. This readiness endpoint does not issue a standalone recommendation or place orders; missing/conflicting evidence means NO ACTION."
    }
