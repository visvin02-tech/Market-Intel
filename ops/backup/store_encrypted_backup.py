#!/usr/bin/env python3
"""Persist age-encrypted PostgreSQL backups in the private Oregon Neon backup project.

Only ciphertext and an encrypted verification manifest are stored. The plaintext dump
is restored into the ephemeral GitHub Actions PostgreSQL service and deleted at job end.
No connection string or key material is printed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
from urllib.parse import urlparse

MAX_DATABASE_BYTES = 900 * 1024 * 1024


def sha256_bytes(value: bytes) -> str:
    return hashlib.sha256(value).hexdigest()


def parse_backup_store_url(dsn: str) -> tuple[str, str]:
    parsed = urlparse(dsn)
    if parsed.scheme not in {"postgres", "postgresql"}:
        raise ValueError("Backup store URL must use PostgreSQL")
    host = parsed.hostname or ""
    database = parsed.path.lstrip("/")
    if "us-west-2" not in host:
        raise ValueError("Backup store must be in the same Oregon region (us-west-2)")
    if database != "marketintel_backup":
        raise ValueError("Backup store database must be marketintel_backup")
    return host, database


def store_encrypted_backup(ciphertext_path: Path, manifest_path: Path, manifest_ciphertext_path: Path) -> dict:
    dsn = os.environ.get("MARKETINTEL_BACKUP_STORE_URL", "")
    if not dsn:
        raise RuntimeError("MARKETINTEL_BACKUP_STORE_URL is required; no public fallback is allowed")
    parse_backup_store_url(dsn)

    ciphertext = ciphertext_path.read_bytes()
    manifest_ciphertext = manifest_ciphertext_path.read_bytes()
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if not ciphertext.startswith(b"age-encryption.org/v1\n") or not manifest_ciphertext.startswith(b"age-encryption.org/v1\n"):
        raise RuntimeError("Backup payloads must be age-encrypted before persistence")
    if manifest.get("status") != "PASS" or manifest.get("restore_test") is None:
        raise RuntimeError("An independently verified restore manifest is required")
    src = manifest.get("source_inventory") or {}
    dst = manifest.get("restored_inventory") or {}
    if src.get("table_rows") != dst.get("table_rows") or src.get("migration_version") != dst.get("migration_version"):
        raise RuntimeError("Source and restored inventory do not match")
    schema_version = int(src.get("migration_version") or 0)
    if schema_version < 3:
        raise RuntimeError("Refusing to persist a backup without canonical logbook schema v3 or later")

    source_project = os.environ.get("MARKETINTEL_BACKUP_SOURCE_PROJECT_ID", "")
    source_branch = os.environ.get("MARKETINTEL_BACKUP_SOURCE_BRANCH_ID", "")
    source_database = os.environ.get("MARKETINTEL_BACKUP_SOURCE_DATABASE", "")
    destination_project = os.environ.get("MARKETINTEL_BACKUP_DESTINATION_PROJECT_ID", "")
    destination_branch = os.environ.get("MARKETINTEL_BACKUP_DESTINATION_BRANCH_ID", "")
    if manifest.get("source_project_id") != source_project or manifest.get("source_branch_id") != source_branch:
        raise RuntimeError("Backup manifest source identity does not match the configured production database")
    if manifest.get("destination_project_id") != destination_project or manifest.get("destination_branch_id") != destination_branch:
        raise RuntimeError("Backup manifest destination identity does not match the private backup project")
    backup_id = str(manifest.get("backup_id") or "")
    if not backup_id.startswith("marketintel-"):
        raise RuntimeError("Backup manifest is missing a stable backup_id")

    ciphertext_sha = sha256_bytes(ciphertext)
    manifest_ciphertext_sha = sha256_bytes(manifest_ciphertext)
    plaintext_sha = str(manifest.get("backup_sha256") or "")
    if len(plaintext_sha) != 64:
        raise RuntimeError("Plaintext dump checksum is missing from the restore manifest")

    import psycopg

    ddl_statements = [
        "CREATE SCHEMA IF NOT EXISTS backup_store",
        """CREATE TABLE IF NOT EXISTS backup_store.encrypted_backups (
          backup_id TEXT PRIMARY KEY,
          created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
          source_project_id TEXT NOT NULL,
          source_branch_id TEXT NOT NULL,
          source_database_name TEXT NOT NULL,
          destination_project_id TEXT NOT NULL,
          destination_branch_id TEXT NOT NULL,
          schema_version INTEGER NOT NULL,
          plaintext_sha256 TEXT NOT NULL,
          ciphertext_sha256 TEXT NOT NULL,
          manifest_ciphertext_sha256 TEXT NOT NULL,
          ciphertext_bytes BIGINT NOT NULL,
          manifest_ciphertext_bytes BIGINT NOT NULL,
          ciphertext BYTEA NOT NULL,
          manifest_ciphertext BYTEA NOT NULL,
          CHECK (octet_length(ciphertext) = ciphertext_bytes),
          CHECK (octet_length(manifest_ciphertext) = manifest_ciphertext_bytes)
        )""",
        """CREATE OR REPLACE FUNCTION backup_store.reject_mutation()
        RETURNS trigger LANGUAGE plpgsql AS $$
        BEGIN
          RAISE EXCEPTION 'encrypted backup records are append-only';
        END;
        $$""",
        """DO $$
        BEGIN
          IF NOT EXISTS (
            SELECT 1 FROM pg_trigger
            WHERE tgname = 'encrypted_backups_no_update_delete'
              AND NOT tgisinternal
          ) THEN
            CREATE TRIGGER encrypted_backups_no_update_delete
            BEFORE UPDATE OR DELETE ON backup_store.encrypted_backups
            FOR EACH ROW EXECUTE FUNCTION backup_store.reject_mutation();
          END IF;
        END;
        $$"""
    ]

    with psycopg.connect(dsn, connect_timeout=20) as conn:
        with conn.cursor() as cur:
            for statement in ddl_statements:
                cur.execute(statement)
            cur.execute("SELECT pg_database_size(current_database())")
            current_size = int(cur.fetchone()[0])
            projected = current_size + len(ciphertext) + len(manifest_ciphertext)
            if projected > MAX_DATABASE_BYTES:
                raise RuntimeError("Private backup project is approaching its 1 GiB free-tier limit; no old backups will be deleted automatically")
            cur.execute(
                """
                INSERT INTO backup_store.encrypted_backups (
                  backup_id, source_project_id, source_branch_id, source_database_name,
                  destination_project_id, destination_branch_id, schema_version,
                  plaintext_sha256, ciphertext_sha256, manifest_ciphertext_sha256,
                  ciphertext_bytes, manifest_ciphertext_bytes, ciphertext, manifest_ciphertext
                ) VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
                ON CONFLICT (backup_id) DO NOTHING
                """,
                (
                    backup_id, source_project, source_branch, source_database,
                    destination_project, destination_branch, schema_version,
                    plaintext_sha, ciphertext_sha, manifest_ciphertext_sha,
                    len(ciphertext), len(manifest_ciphertext), ciphertext, manifest_ciphertext,
                ),
            )
            cur.execute(
                """
                SELECT ciphertext, manifest_ciphertext, ciphertext_sha256, manifest_ciphertext_sha256
                FROM backup_store.encrypted_backups WHERE backup_id = %s
                """,
                (backup_id,),
            )
            row = cur.fetchone()
            if not row:
                raise RuntimeError("Encrypted backup row was not persisted")
            if sha256_bytes(bytes(row[0])) != ciphertext_sha or row[2] != ciphertext_sha:
                raise RuntimeError("Persisted encrypted dump checksum mismatch")
            if sha256_bytes(bytes(row[1])) != manifest_ciphertext_sha or row[3] != manifest_ciphertext_sha:
                raise RuntimeError("Persisted encrypted manifest checksum mismatch")

        for statement in (
            "UPDATE backup_store.encrypted_backups SET plaintext_sha256 = plaintext_sha256 WHERE backup_id = %s",
            "DELETE FROM backup_store.encrypted_backups WHERE backup_id = %s",
        ):
            try:
                with conn.transaction():
                    with conn.cursor() as cur:
                        cur.execute(statement, (backup_id,))
            except psycopg.Error:
                pass
            else:
                raise RuntimeError("Append-only backup guard did not reject mutation")

        with conn.cursor() as cur:
            cur.execute("SELECT count(*) FROM backup_store.encrypted_backups WHERE backup_id = %s", (backup_id,))
            if int(cur.fetchone()[0]) != 1:
                raise RuntimeError("Backup row changed during immutability verification")
            cur.execute("SELECT pg_database_size(current_database())")
            stored_database_bytes = int(cur.fetchone()[0])

    return {
        "status": "PASS",
        "backup_id": backup_id,
        "destination_project_id": destination_project,
        "destination_branch_id": destination_branch,
        "schema_version": schema_version,
        "ciphertext_bytes": len(ciphertext),
        "ciphertext_sha256": ciphertext_sha,
        "manifest_ciphertext_sha256": manifest_ciphertext_sha,
        "backup_store_database_bytes": stored_database_bytes,
        "append_only": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--ciphertext", type=Path, required=True)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--manifest-ciphertext", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(store_encrypted_backup(args.ciphertext, args.manifest, args.manifest_ciphertext), sort_keys=True))


if __name__ == "__main__":
    main()
