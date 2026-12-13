# MarketIntel development logbook

> Acceptance branch: PR #52 (2026-12-13).

## Canonical record
Use the existing PostgreSQL table development_logbook as the canonical runtime development/deployment logbook. Do not create a second application logbook table. The separate programme_logbook table observed in the database is treated as legacy/unverified; do not delete it until its row count and contents are inspected.

A live production audit reported PostgreSQL connected, migration version 1, development_logbook present and seven existing entries. The table has an append-only guard. The new API exposes the existing entries without changing or deleting them.

## Schema and migration
- Migration version: 3 (canonical development logbook). Version 2 remains the legacy hash-chained programme logbook migration.
- Existing table: development_logbook.
- Fields: recorded_at, event_type, actor, repository, branch, commit_sha, deployment_id, workflow_run_id, status, details.
- PostgreSQL details use JSONB; SQLite is used only for isolated tests.
- PostgreSQL trigger rejects UPDATE and DELETE; SQLite triggers enforce the same behavior in tests.
- Every append also writes a compact event to the existing audit table.
- The API rejects secret-like detail keys/values and details payloads over 12 KB.

## Admin API
- GET /api/admin/development-logbook?limit=100 — reads up to 500 latest entries.
- POST /api/admin/development-logbook — appends one entry.
- Both endpoints are protected by the existing bearer-token middleware for /api/admin paths.
- Unauthenticated GET must return 401 or 503, never 200 or 404.
- A successful append returns the row ID and event metadata; it does not expose credentials.

## Required event fields
Record UTC timestamp, event type, actor, repository, branch, commit SHA, Render deploy ID, GitHub workflow/run ID, status (PASS/PARTIAL/BLOCKED/FAIL), and a concise details object with source/dataset hashes and test outcomes. Never store API tokens, database URLs, passwords, private keys, connection strings or user financial data.

## Acceptance
1. Unit tests verify schema idempotency, append/read persistence, update/delete rejection, status validation, secret rejection and valid PostgreSQL trigger quoting.
2. Production deploy must run migration v2 against the already connected Neon Free Oregon PostgreSQL database without changing existing rows.
3. Extended production smoke verifies unauthenticated admin GET rejection.
4. Authenticated read and append must be verified through the permitted automation/runtime identity; verify the row persists after application restart.
5. Confirm the hash/append-only trigger in PostgreSQL, export an encrypted backup, restore into a separate free PostgreSQL database and verify row counts.
6. The GitHub append-only logbook remains the version-controlled source record. The PostgreSQL table is its runtime audit mirror.
