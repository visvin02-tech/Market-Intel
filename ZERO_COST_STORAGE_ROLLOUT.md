# Zero-cost storage rollout (Neon PostgreSQL + Cloudflare R2)

## Architecture
- Neon PostgreSQL is the relational system of record. The existing application already
  uses psycopg and PostgreSQL-compatible SQL; no data migration is performed by deploy.
- Cloudflare R2 is an optional immutable archive for bounded Parquet/ZSTD snapshots.
- DuckDB writes Parquet locally in a temporary directory; the object is uploaded to R2
  and the temporary directory is discarded. The database remains authoritative.
- Render remains the application host. No paid Render database or persistent disk is
  provisioned by this change.

## Required operator configuration
Create a Neon project in AWS Oregon (`aws-us-west-2`) and a Cloudflare R2 bucket.
Add these secrets to the Render web service environment (never commit values):
- `DATABASE_URL`: Neon pooled or direct PostgreSQL connection string with SSL.
- `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY`, `R2_BUCKET`.
Keep `MARKETINTEL_API_TOKEN` configured. Use least-privilege R2 credentials limited
to the archive bucket. Do not expose connection strings in logs or support requests.

## Safe activation order
1. Provision Neon and R2 manually; select Oregon for Neon to minimize app/database
   network distance. Do not delete or modify the existing Render database.
2. Take a logical backup of the existing database and record its table counts/checksum.
3. Set Neon `DATABASE_URL` on a staging service first. Run schema migrations and
   verify required tables and row counts. This repository does not automatically
   copy records from the existing Render database.
4. Validate read/write round trips, restart persistence, and restore from a backup.
5. Only then change the production Render `DATABASE_URL`; keep the old database
   untouched through the rollback window.
6. Configure the R2 variables and call `POST /api/storage/archive/exchange-bars`
   with an authenticated request and a bounded date range. Verify object metadata,
   SHA-256 and row counts before scheduling archive jobs.
7. Confirm free-tier quotas and alerts in both provider dashboards. Quota exhaustion,
   missing data, or failed archive operations must be visible and must never cause
   a fallback to ephemeral SQLite or a fabricated successful archive.

### Guarded database migration utility
The repository includes `scripts/migrate_render_to_neon.py`. Run it from a trusted
operator workstation after creating an empty Neon database and taking a separate
backup of the Render source. Install PostgreSQL client utilities (`pg_dump`,
`pg_restore`) and the repository Python requirements. Set the following in the
local shell or a secure one-off secret manager, never in Git:
- `SOURCE_DATABASE_URL`: existing Render PostgreSQL connection string.
- `TARGET_DATABASE_URL`: new Neon PostgreSQL connection string.
- `MIGRATION_CONFIRM_TARGET_EMPTY=YES`: explicit guard; the script refuses a
  non-empty target and never drops target objects.

The script creates a custom-format dump, restores without owner/ACL changes, and
compares every non-system table's row count. A matching row count is a migration
gate, not a complete semantic checksum; run application-level read/write tests and
a separate restore test before production cutover. Keep the source untouched.

## API
- Archive snapshots are immutable/content-addressed; configure an R2 lifecycle policy separately if retention costs need a hard cap.
- `GET /api/storage/health`: reports configured/missing state without secret values.
- `POST /api/storage/verify`: read-only live connection checks for PostgreSQL schema and R2 bucket access; requires the Bearer token.
- `GET /api/storage/archive/verify?object_key=...&expected_sha256=...`: checks archived object existence and stored SHA-256 metadata.
- `POST /api/storage/archive/exchange-bars?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&exchange=NSE`:
  writes at most 50,000 PostgreSQL rows to a content-addressed Parquet object in R2.
  Requires the existing Bearer-token middleware. Narrow the date range if the limit
  is exceeded. Repeated identical exports produce the same object key.

## Rollout status
Code integration only. External accounts, credentials, backup, migration, live R2
upload, production cutover, and recovery test remain operator-gated and are not
claimed complete. Market data freshness and licensing remain separate production
readiness gates; missing/conflicting live data continues to mean NO TRADE.
