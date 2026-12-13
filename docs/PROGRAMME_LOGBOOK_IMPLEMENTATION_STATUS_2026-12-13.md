# Programme logbook implementation status — 2026-12-13

## Implementation prepared
- PR #39 introduced schema migration v2 for programme_logbook, PostgreSQL/SQLite append-only triggers, SHA-256 hash chaining, protected POST append, read-only health/verify routes and secret-key field rejection.
- New tests cover idempotent migration, append/hash chaining, update/delete rejection, secret-like detail keys and tamper detection.
- Initial three-barrier run #174 executed the new tests successfully, but one existing readiness test failed because it expected schema migration versions to equal only [(1,)]. The failure was an outdated test expectation caused by the intentional new migration, not a logbook test failure.
- The readiness test was updated to expect migrations 1 and 2 and to assert the programme_logbook table and append-only triggers. The corrected code and tests are preserved in PR #41. A fresh successful CI run is still required before merge.
- The logbook schema and operational acceptance guide are in docs/PROGRAMME_LOGBOOK_SCHEMA.md.

## Production status
- No database migration has been applied to production.
- Existing Render PostgreSQL is Singapore, Free, expires 2027-01-01, and the all-schema read-only query returned no non-system tables.
- The app's /api/health endpoint reports postgres_configured only when DATABASE_URL is set; otherwise it reports sqlite_ephemeral. Direct environment-key inspection did not show DATABASE_URL, but linked groups remain uninspected.
- Neon Free Oregon is the preferred same-region candidate, but the Neon connector has only been suggested and is not connected. No project was provisioned and no payment method was added.
- The programme logbook is currently version-controlled in GitHub. Runtime database persistence is BLOCKED until a durable PostgreSQL connection is established and restart/backup/restore tests pass.

## Acceptance gate
Do not merge or deploy the logbook feature until a fresh CI run passes all tests. Do not claim it is database-backed until the live health endpoint reports postgres_configured and append/verify survives restart and backup/restore on the free Oregon database.
