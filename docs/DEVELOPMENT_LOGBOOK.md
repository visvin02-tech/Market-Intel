# MarketIntel development logbook

> Canonical record: production release PR #52, merged 2026-12-13.

## Canonical runtime record

The PostgreSQL table `development_logbook` is the canonical runtime development/deployment logbook. It is append-only at the database level and every application-level append mirrors a compact event to the existing `audit` table. The separate `programme_logbook` table was created during an earlier parallel implementation; it remains legacy/unverified and must not be deleted or treated as canonical.

**Latest verified production state (2026-12-13):**
- Main Render application: Oregon, live deployment `dep-dcf31mq9lscs73fjcr10`, release commit `18e44965cb195ba75f10bd3ecc11d63205eaa8dc`.
- Database: Neon Free PostgreSQL 16.16, Oregon (AWS us-west-2), same region as the main Render application.
- Schema migration: v3 applied; all required tables present; readiness reports no missing tables.
- Canonical `development_logbook`: 11 rows. PostgreSQL `recorded_at` is TIMESTAMPTZ; `details` is JSONB.
- PostgreSQL append-only trigger rejects UPDATE and DELETE; an UPDATE attempt against the latest row was rejected.
- Production smoke workflow #18 (`49073144919`) passed. It verified service health, readiness, Oregon database identity, migration v3, at least seven logbook rows, and unauthenticated admin GET/POST returning HTTP 401.
- Overall readiness remains NOT_PRODUCTION_READY because no market bars are stored, no live price feed is connected, full evidence ingestion and object archive are incomplete, and no predictive edge has been validated. Broker execution remains disabled.

## Schema and migration

- Migration v3 records the canonical append-only development/deployment logbook.
- Migration v2 is retained as the legacy hash-chained programme-logbook migration; do not rewrite it.
- Existing table: `development_logbook`.
- Fields: `id`, `recorded_at`, `event_type`, `actor`, `repository`, `branch`, `commit_sha`, `deployment_id`, `workflow_run_id`, `status`, `details`.
- PostgreSQL uses TIMESTAMPTZ for `recorded_at` and JSONB for `details`; isolated SQLite tests use TEXT for timestamps and JSON text.
- PostgreSQL trigger rejects UPDATE and DELETE; SQLite triggers enforce the same behavior in tests.
- Every application-level append also writes a compact event to the existing `audit` table.
- The API rejects secret-like detail keys/values and details payloads over 12 KB.
- The historical `programme_logbook` table remains in the database with its four legacy rows. No table or row has been deleted.

## Admin API

- GET `/api/admin/development-logbook?limit=100` — reads up to 500 latest entries.
- POST `/api/admin/development-logbook` — appends one entry.
- Both endpoints are protected by the existing bearer-token middleware for `/api/admin` paths.
- Production smoke verified unauthenticated GET and POST return HTTP 401.
- Unit tests verify append/read behavior, status validation, secret rejection, update/delete protection, and valid PostgreSQL trigger SQL.
- A successful authenticated production append/read has not yet been independently smoke-tested; do not claim that acceptance until an approved runtime identity is available. No token value may be exposed.

## Recovery copies and backup limitations

Two no-compute Neon Free child branches are retained:
- `backup-20261213-0535` — ID `br-autumn-star-ar4lhjyj`, created from the production branch at LSN `0/1B4A818`.
- `backup-20261213-v3` — ID `br-divine-shape-ar0nxmrn`, created from the production branch at LSN `0/1B4D578`, after schema v3 was applied. This captures the 9-row logbook state at 05:46:24Z; two later logbook events are present in the primary database but not this recovery copy.

Both branches are zero-compute, have no expiry, and remain in the same Neon project. They are point-in-time recovery copies, not independent offsite backups. Neon Free history retention is limited; an independent encrypted export and restore test remains open. Do not delete either branch.

## Required event fields

Record UTC timestamp, event type, actor, repository, branch, commit SHA, Render deploy ID, GitHub workflow/run ID, status (PASS/PARTIAL/BLOCKED/FAIL), and a concise details object with source/dataset hashes and test outcomes. Never store API tokens, database URLs, passwords, private keys, connection strings or user financial data.

## Acceptance and remaining work

1. Production core integrity is verified: live deployment, same-region PostgreSQL, migration v3, required schema, append-only logbook, bearer-token guards and production smoke #18.
2. Independently test an authenticated append/read through the API without exposing or rotating credentials.
3. Complete an independent encrypted backup/export and restore test using genuinely free resources only. Same-project Neon branches are not an offsite backup.
4. Ingest permitted official NSE EOD history into the database only with provenance and explicit adjustment status. The current adapter is implemented but not ingested; `mi_exchange_bars` currently has zero rows.
5. Complete point-in-time total-return adjustment, ISIN/symbol history, corporate-action publication timestamps, BSE coverage, FII/DII, derivatives/OI and macro vintages before model promotion.
6. Run the free-only historical/model tournament; preserve raw observations, source rights, manifests, hashes, fold boundaries, costs and scorecards. The current tournament remains research-only until adjusted data and holdout evidence are accepted.
7. Review the broad Render network allowlist and complete the security/recovery runbook without weakening auth or changing credentials.
8. Keep all paid services, subscriptions, paid model endpoints and paid upgrades excluded. No broker orders, trades or IPO applications.

## Current production readiness status

- Persistent database: CONNECTED, Neon Oregon, migration v3.
- Canonical development logbook: CONNECTED, 11 rows, append-only.
- Market data adapter: IMPLEMENTED_NOT_INGESTED; zero stored bars.
- Full intelligence evidence ingestion: NOT_CONNECTED.
- Object archive: NOT_CONFIGURED.
- Historical predictive decisions: endpoint available, but stored decision for RELIANCE fails closed with `422 INSUFFICIENT_HISTORICAL_BARS` (zero bars; 600 required).
- End-to-end trading: BLOCKED_NO_TRADE; broker execution intentionally disabled.
- Overall platform: NOT_PRODUCTION_READY.

## Version-controlled record

Source code, migrations, tests, workflows and dated handoff documents remain in the GitHub repository. This document is the human-readable operational summary; the PostgreSQL table is the canonical runtime event record. Never publish raw exchange datasets or redistribute them without verified rights.

## Planned schema v4 — free NSE EOD ingestion and adjustment gate (PR54, not yet deployed)

- PR54 extends the exchange schema with per-row dataset class, raw/adjusted status, adjusted OHLC placeholders, adjustment manifest hash and a manifest registry.
- Initial backfill data is explicitly tagged `historical_validation_dataset` and cannot extend beyond 2026-11-11. Daily observations are tagged `post_cutoff_monitoring` and must start after the cutoff.
- Official NSE EOD rows are ingested as `RAW_UNADJUSTED`; adjusted values are never fabricated by the ingestion client.
- Stored historical decisions require adjusted OHLC, one consistent manifest hash, and a matching `mi_data_manifests` row marked `VERIFIED`. Backtests use only the historical validation class and enforce the same manifest gate.
- Until the adjustment pipeline and manifest verification are complete, stored decisions return an explicit 422 block and backtests return `BLOCKED_UNADJUSTED_DATA`. Trade permission remains NO_TRADE.
- The free-only GitHub Actions backfill uses the existing authenticated MarketIntel API and the existing `MARKETINTEL_API_TOKEN` GitHub secret if present. If absent, it safely skips; it never prints the token or connects directly to PostgreSQL.
- This is planned code only until PR54 passes CI, merges, deploys, and passes production smoke. Do not mark schema v4 or ingestion accepted before that evidence exists.

## 2026-12-13 — PR #61 free NSE EOD ingestion and adjustment gate

- Canonical PostgreSQL development_logbook row **12** records this implementation as PARTIAL; commit `0c199714aac6a5932368579b57560c3dd62d65a5`, workflow run `49074840113`.
- Three-barrier recovery CI: PASS. Forecast integration CI: PASS.
- Public-source model tournament: pending at the time of this entry.
- PR #61 is open and not yet merged or deployed. Schema v4 and the EOD backfill workflow are therefore not yet accepted in production.
- The backfill workflow waits for schema v4 and Oregon PostgreSQL readiness. It will use the existing GitHub Actions API-token secret if configured; otherwise it safely skips.
- Raw NSE bars will remain blocked from stored decisions and backtests until a single adjustment manifest is registered as VERIFIED. Trade permission remains NO_TRADE.

## 2026-12-13 — CI revalidation handoff

- PR #61's original three-barrier checks passed on its initial commit before the complete model-tournament scripts and final schema/manifest additions were copied into the branch.
- Subsequent commits were created by the connected repository app and did not produce fresh workflow runs for the latest head. The earlier passing checks are therefore not acceptance evidence for the final code.
- A new PR will be opened from the exact final branch head to trigger a fresh pull-request event and rerun all three barriers, forecast integration CI and the public-source model tournament. PR #61 will be closed as superseded; no code will be merged until the new head's checks complete.
