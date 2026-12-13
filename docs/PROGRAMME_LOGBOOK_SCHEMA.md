# Programme logbook database schema

## Purpose
Provide a durable, append-only record of development, validation and deployment events. The GitHub logbook remains the version-controlled source record; this database table is its runtime audit mirror after a durable PostgreSQL connection is configured.

## Migration
- Schema migration version: 2.\n- Migration is gated by MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK=true. The API append/verify endpoints also require DATABASE_URL to be configured; ephemeral SQLite is not accepted for runtime logbook persistence.
- Table: programme_logbook.
- Fields: id, created_at, event_type, summary, status, repo_branch, commit_sha, deploy_id, workflow_run_id, source_manifest_sha256, details, previous_hash, entry_hash.
- PostgreSQL uses BIGSERIAL; SQLite test fallback uses INTEGER PRIMARY KEY AUTOINCREMENT.
- PostgreSQL trigger and SQLite triggers reject UPDATE and DELETE.
- Entry hash is SHA-256 of the previous entry hash, a newline separator and canonical JSON payload (sorted keys, compact separators, UTF-8).
- First entry links to GENESIS.
- The verify endpoint recomputes the entire chain and reports count and integrity status.

## API
- GET /api/programme/logbook/health — reports backend type, count and latest timestamp.
- GET /api/programme/logbook/verify — read-only full hash-chain verification.
- POST /api/programme/logbook — append one entry. Protected by the existing bearer-token mutation middleware.
- Secret-like field names are rejected in details; details payload is capped at 12 KB.

## Operational acceptance
1. Run tests on SQLite to verify migration idempotency, append, chain linkage, update/delete rejection, and tamper detection.
2. Run the same migration and append/verify tests against an isolated PostgreSQL database.
3. Confirm the live health endpoint reports postgres_configured, not sqlite_ephemeral.
4. Restart the application and confirm entry count and latest hash persist.
5. Export an encrypted backup, restore to a separate database, and verify the hash chain.
6. Only after all checks pass may the database be used as the runtime logbook. Do not use the expiring Singapore Render Free database as the production system of record.
