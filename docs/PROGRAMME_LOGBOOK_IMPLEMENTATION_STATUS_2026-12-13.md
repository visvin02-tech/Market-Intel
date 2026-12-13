# Development logbook implementation status — 2026-12-13

## Current canonical design
The existing PostgreSQL development_logbook table is the canonical runtime development/deployment logbook. The separate programme_logbook implementation was superseded to avoid duplicate tables. See docs/DEVELOPMENT_LOGBOOK.md.

## Verified database state
- Live production smoke #8 and #9 report database=postgres_configured and persistent_database CONNECTED.
- The app is configured with DATABASE_URL through Render environment configuration.
- The connected database is Neon Free in Oregon (AWS us-west-2), same region as the main Render application. The free plan remains the only permitted tier.
- Live readiness reports migration version 1 and both development_logbook and programme_logbook tables.
- The latest database audit recorded seven existing development_logbook entries and confirmed the append-only guard. The separate programme_logbook table is retained as legacy/unverified; do not drop it until row count and contents are inspected.
- The separate Render-managed PostgreSQL instance in Singapore is not the application's connected database. A read-only all-schema query found no non-system tables there; it is Free and expires 2027-01-01. Do not delete or migrate it without explicit preservation checks.

## Implementation in progress
- PR #47 (development-logbook-api-2026-12-13) reuses the existing development_logbook table, adds protected GET/POST admin endpoints, migration v2, PostgreSQL/SQLite append-only triggers, audit mirror writes, secret rejection and production smoke checks.
- PostgreSQL trigger SQL uses valid dollar quoting (AS $$ ... $$).
- Tests cover schema migration, append/read persistence, update/delete rejection, status validation, secret rejection and PostgreSQL SQL quoting.
- Fresh CI and production smoke acceptance are required before merge/deploy. Do not enable the superseded programme_logbook feature flag.

## Remaining acceptance
1. Pass all CI barriers and forecast integration checks for PR #47.
2. Deploy to the main Render service and verify startup, migration version 2 and existing row preservation.
3. Confirm unauthenticated GET /api/admin/development-logbook returns 401 or 503.
4. Verify authenticated read and append using the permitted runtime identity; confirm row count increments and persists after restart.
5. Verify append-only trigger in PostgreSQL and complete encrypted backup/restore test.
6. Keep GitHub's append-only development logbook as source-control record and PostgreSQL as runtime mirror.

No paid platform, paid tier, purchase, trade or broker action was used.
