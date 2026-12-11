"""Optional Cloudflare R2 archive for reproducible historical market data.

The relational PostgreSQL database remains the system of record. R2 stores immutable
Parquet snapshots; missing credentials never trigger a local-file fallback.
"""
from __future__ import annotations

import hashlib
import os
import re
import tempfile
from datetime import date, datetime, timezone
from pathlib import Path

from fastapi import APIRouter, HTTPException, Query

router = APIRouter(prefix="/api/storage", tags=["storage-architecture"])


def r2_config():
    account = os.getenv("R2_ACCOUNT_ID", "").strip()
    access = os.getenv("R2_ACCESS_KEY_ID", "").strip()
    secret = os.getenv("R2_SECRET_ACCESS_KEY", "").strip()
    bucket = os.getenv("R2_BUCKET", "").strip()
    missing = [name for name, value in (
        ("R2_ACCOUNT_ID", account), ("R2_ACCESS_KEY_ID", access),
        ("R2_SECRET_ACCESS_KEY", secret), ("R2_BUCKET", bucket),
    ) if not value]
    return {
        "configured": not missing,
        "missing": missing,
        "bucket": bucket if bucket else None,
        "endpoint": f"https://{account}.r2.cloudflarestorage.com" if account else None,
    }


def storage_status():
    db_configured = bool(os.getenv("DATABASE_URL", "").strip())
    r2 = r2_config()
    return {
        "architecture": "PostgreSQL system-of-record + Cloudflare R2 immutable Parquet archive",
        "database": "CONFIGURED" if db_configured else "NOT_CONFIGURED",
        "object_archive": "CONFIGURED" if r2["configured"] else "NOT_CONFIGURED",
        "r2_missing_variables": r2["missing"],
        "archive_format": "Parquet/ZSTD",
        "local_fallback": False,
        "policy": "No silent SQLite or local-disk fallback for production archive operations.",
    }


@router.get("/health")
def storage_health():
    return storage_status()


@router.post("/verify")
def verify_storage_connections():
    """Perform live, read-only connectivity checks without exposing credentials."""
    result = {
        "database": {"configured": False, "connected": False, "schema_ready": False},
        "r2": {"configured": False, "connected": False, "bucket_accessible": False},
        "overall": "NOT_CONNECTED",
        "checked_at": datetime.now(timezone.utc).isoformat(),
    }

    database_url = os.getenv("DATABASE_URL", "").strip()
    result["database"]["configured"] = bool(database_url)
    if database_url:
        try:
            import psycopg
            with psycopg.connect(database_url, connect_timeout=8, sslmode="require") as conn:
                with conn.cursor() as cur:
                    cur.execute("SELECT 1")
                    cur.fetchone()
                    cur.execute(
                        "SELECT table_name FROM information_schema.tables "
                        "WHERE table_schema = current_schema() AND table_name = 'mi_exchange_bars'"
                    )
                    result["database"]["schema_ready"] = cur.fetchone() is not None
            result["database"]["connected"] = True
        except Exception as exc:
            result["database"]["error_class"] = type(exc).__name__

    cfg = r2_config()
    result["r2"]["configured"] = cfg["configured"]
    if cfg["configured"]:
        try:
            import boto3
            client = boto3.client(
                "s3", endpoint_url=cfg["endpoint"],
                aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
                aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
                region_name="auto",
            )
            client.head_bucket(Bucket=os.environ["R2_BUCKET"])
            result["r2"]["connected"] = True
            result["r2"]["bucket_accessible"] = True
        except Exception as exc:
            result["r2"]["error_class"] = type(exc).__name__

    ready = (
        result["database"]["connected"] and result["database"]["schema_ready"]
        and result["r2"]["connected"] and result["r2"]["bucket_accessible"]
    )
    result["overall"] = "CONNECTED" if ready else "NOT_CONNECTED"
    result["policy"] = "Read-only connectivity check; no migration, writes, or production cutover performed."
    return result


@router.get("/archive/verify")
def verify_archive_object(object_key: str = Query(..., min_length=1, max_length=1024),
                          expected_sha256: str = Query(..., min_length=64, max_length=64)):
    """Verify existence and SHA-256 metadata of a previously archived object."""
    if not re.fullmatch(r"[a-fA-F0-9]{64}", expected_sha256):
        raise HTTPException(422, "expected_sha256 must be a 64-character hexadecimal digest.")
    if not object_key.startswith("marketintel/exchange-bars/") or ".." in object_key.split("/"):
        raise HTTPException(422, "Object key is outside the approved MarketIntel archive prefix.")
    cfg = r2_config()
    if not cfg["configured"]:
        raise HTTPException(503, {"detail": "R2 archive is not configured", "missing": cfg["missing"]})
    try:
        import boto3
        client = boto3.client(
            "s3", endpoint_url=cfg["endpoint"],
            aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
            aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
            region_name="auto",
        )
        meta = client.head_object(Bucket=os.environ["R2_BUCKET"], Key=object_key)
    except Exception as exc:
        raise HTTPException(502, "R2 object verification failed: " + type(exc).__name__)
    actual = (meta.get("Metadata") or {}).get("sha256", "")
    matches = actual.lower() == expected_sha256.lower()
    return {
        "exists": True, "sha256_metadata_present": bool(actual),
        "sha256_matches": matches, "expected_sha256": expected_sha256.lower(),
        "object_size_bytes": meta.get("ContentLength"),
        "content_type": meta.get("ContentType"),
        "verified_at": datetime.now(timezone.utc).isoformat(),
        "status": "VERIFIED" if matches else "CHECKSUM_MISMATCH",
    }


@router.post("/archive/exchange-bars")
def archive_exchange_bars(
    start_date: date = Query(...),
    end_date: date = Query(...),
    exchange: str = Query("NSE", pattern="^(NSE|BSE)$"),
    max_rows: int = Query(50000, ge=1, le=50000),
):
    """Export a bounded date slice from PostgreSQL to content-addressed R2 Parquet."""
    if end_date < start_date:
        raise HTTPException(422, "end_date must be on or after start_date")
    if not os.getenv("DATABASE_URL", "").strip():
        raise HTTPException(503, "PostgreSQL DATABASE_URL is required; archive not attempted.")
    cfg = r2_config()
    if not cfg["configured"]:
        raise HTTPException(503, {"detail": "R2 archive is not configured", "missing": cfg["missing"]})

    try:
        import boto3
        import duckdb
        import psycopg
        from psycopg.rows import dict_row
    except ImportError as exc:
        raise HTTPException(503, "Archive dependencies unavailable: " + type(exc).__name__)

    query = """
        SELECT exchange, symbol, trade_date, open, high, low, close, volume,
               source_url, ingested_at
        FROM mi_exchange_bars
        WHERE exchange = %s AND trade_date >= %s AND trade_date <= %s
        ORDER BY symbol, trade_date
        LIMIT %s
    """
    try:
        with psycopg.connect(os.environ["DATABASE_URL"], connect_timeout=8,
                             sslmode="require", row_factory=dict_row) as conn:
            rows = conn.execute(query, (exchange, start_date.isoformat(),
                                        end_date.isoformat(), max_rows + 1)).fetchall()
    except Exception as exc:
        raise HTTPException(503, "PostgreSQL archive read failed: " + type(exc).__name__)

    if len(rows) > max_rows:
        raise HTTPException(413, f"Slice exceeds max_rows={max_rows}; narrow the date range.")
    if not rows:
        return {"status": "no_data", "rows": 0, "archived": False}

    columns = ["exchange", "symbol", "trade_date", "open", "high", "low", "close",
               "volume", "source_url", "ingested_at"]
    values = [tuple(row[column] for column in columns) for row in rows]
    with tempfile.TemporaryDirectory(prefix="marketintel-archive-") as temp_dir:
        output = Path(temp_dir) / "exchange-bars.parquet"
        db = duckdb.connect(":memory:")
        try:
            db.execute("""CREATE TABLE bars (
                exchange VARCHAR, symbol VARCHAR, trade_date DATE,
                open DOUBLE, high DOUBLE, low DOUBLE, close DOUBLE, volume DOUBLE,
                source_url VARCHAR, ingested_at VARCHAR
            )""")
            db.executemany("INSERT INTO bars VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", values)
            safe_output = str(output).replace("'", "''")
            db.execute(f"COPY bars TO '{safe_output}' (FORMAT PARQUET, COMPRESSION ZSTD)")
        finally:
            db.close()

        digest = hashlib.sha256(output.read_bytes()).hexdigest()
        key = (f"marketintel/exchange-bars/{exchange}/"
               f"{start_date.isoformat()}_{end_date.isoformat()}/{digest}.parquet")
        try:
            client = boto3.client(
                "s3",
                endpoint_url=cfg["endpoint"],
                aws_access_key_id=os.environ["R2_ACCESS_KEY_ID"],
                aws_secret_access_key=os.environ["R2_SECRET_ACCESS_KEY"],
                region_name="auto",
            )
            client.upload_file(str(output), os.environ["R2_BUCKET"], key,
                              ExtraArgs={"ContentType": "application/vnd.apache.parquet",
                                         "Metadata": {"sha256": digest}})
        except Exception as exc:
            raise HTTPException(502, "R2 upload failed: " + type(exc).__name__)

    return {
        "status": "archived", "archived": True, "rows": len(rows),
        "exchange": exchange, "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(), "object_key": key,
        "sha256": digest, "format": "Parquet/ZSTD",
        "system_of_record": "PostgreSQL",
        "archived_at": datetime.now(timezone.utc).isoformat(),
    }
