"""One-off, guarded PostgreSQL migration from Render Postgres to Neon.

Run from a trusted operator workstation with pg_dump/pg_restore installed.
Never put database URLs in source control or paste them into chat.
"""
from __future__ import annotations

import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
from urllib.parse import urlparse

import psycopg
from psycopg import sql


def _table_counts(dsn: str) -> dict[str, int]:
    counts: dict[str, int] = {}
    with psycopg.connect(dsn, connect_timeout=10, sslmode="require") as conn:
        with conn.cursor() as cur:
            cur.execute("""
                SELECT schemaname, tablename
                FROM pg_tables
                WHERE schemaname NOT IN ('pg_catalog', 'information_schema')
                ORDER BY schemaname, tablename
            """)
            for schema, table in cur.fetchall():
                cur.execute(sql.SQL("SELECT COUNT(*) FROM {}.{}").format(
                    sql.Identifier(schema), sql.Identifier(table)))
                counts[f"{schema}.{table}"] = int(cur.fetchone()[0])
    return counts


def _require_tool(name: str) -> str:
    path = shutil.which(name)
    if not path:
        raise RuntimeError(f"Required PostgreSQL utility not found on PATH: {name}")
    return path


def migrate() -> dict:
    source = os.getenv("SOURCE_DATABASE_URL", "").strip()
    target = os.getenv("TARGET_DATABASE_URL", "").strip()
    if not source or not target:
        raise RuntimeError("Set SOURCE_DATABASE_URL and TARGET_DATABASE_URL securely.")
    if source == target:
        raise RuntimeError("Source and target database URLs must be different.")
    if os.getenv("MIGRATION_CONFIRM_TARGET_EMPTY") != "YES":
        raise RuntimeError("Set MIGRATION_CONFIRM_TARGET_EMPTY=YES only after confirming target is empty.")

    source_info, target_info = urlparse(source), urlparse(target)
    if source_info.scheme not in ("postgres", "postgresql") or target_info.scheme not in ("postgres", "postgresql"):
        raise RuntimeError("Both URLs must be PostgreSQL connection strings.")
    if not source_info.hostname or not target_info.hostname:
        raise RuntimeError("Both PostgreSQL URLs must include a hostname.")

    pg_dump, pg_restore = _require_tool("pg_dump"), _require_tool("pg_restore")
    source_counts = _table_counts(source)
    if _table_counts(target):
        raise RuntimeError("Target is not empty; refusing to overwrite existing tables.")

    with tempfile.TemporaryDirectory(prefix="marketintel-pg-migration-") as temp:
        dump_path = os.path.join(temp, "marketintel.dump")
        dumped = subprocess.run([
            pg_dump, "--format=custom", "--no-owner", "--no-acl",
            "--file", dump_path, "--dbname", source,
        ], capture_output=True, text=True)
        if dumped.returncode:
            raise RuntimeError("pg_dump failed: " + dumped.stderr[-2000:])

        digest = hashlib.sha256()
        with open(dump_path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1024 * 1024), b""):
                digest.update(chunk)
        dump_sha256 = digest.hexdigest()

        restored = subprocess.run([
            pg_restore, "--no-owner", "--no-privileges", "--exit-on-error",
            "--dbname", target, dump_path,
        ], capture_output=True, text=True)
        if restored.returncode:
            raise RuntimeError("pg_restore failed: " + restored.stderr[-3000:])

    target_counts = _table_counts(target)
    missing = sorted(set(source_counts) - set(target_counts))
    extra = sorted(set(target_counts) - set(source_counts))
    mismatches = {
        table: {"source": count, "target": target_counts.get(table)}
        for table, count in source_counts.items()
        if count != target_counts.get(table)
    }
    if missing or extra or mismatches:
        raise RuntimeError(
            f"Reconciliation FAILED: missing={missing}, extra={extra}, "
            f"row_count_mismatches={mismatches}"
        )
    return {
        "status": "MIGRATED_AND_ROW_COUNTS_RECONCILED",
        "tables": len(source_counts),
        "total_rows": sum(source_counts.values()),
        "dump_sha256": dump_sha256,
        "row_counts_match": True,
        "source_host": source_info.hostname,
        "target_host": target_info.hostname,
        "note": "Keep source database unchanged until application smoke tests and restore validation pass.",
    }


if __name__ == "__main__":
    try:
        print(migrate())
    except Exception as exc:
        print(f"MIGRATION_ABORTED: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(1)
