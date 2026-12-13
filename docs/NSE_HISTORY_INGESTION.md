# Official NSE EOD ingestion into MarketIntel

## Scope
This workflow uses the existing MarketIntel ingestion API to load official NSE daily full-bhavcopy data into the already connected PostgreSQL database. It does not connect to a paid provider or expose a direct database credential to GitHub Actions.

- Historical validation dataset: 2020-01-01 through 2026-11-11.
- Daily monitoring mode: the most recent seven calendar days, ending yesterday.
- Source: official NSE EOD full-bhavcopy endpoint used by the application adapter.
- Stored bars retain source URL and ingestion timestamp.
- Data is RAW_UNADJUSTED. It is not total-return adjusted and cannot be promoted to live trading signals until corporate-action and point-in-time checks pass.

## Workflow
File: .github/workflows/nse-history-backfill.yml
Runner: ops/ingest_nse_history_via_api.py

- Push to main after merge starts the historical backfill.
- Manual workflow dispatch supports backfill or daily mode.
- Weekday schedule runs daily monitoring at 16:30 UTC.
- Each API request is bounded to at most 365 calendar days and 30 weekday sessions.
- The API uses idempotent upserts; rerunning a date range is safe.
- The workflow writes a JSON artifact and appends one authenticated event to development_logbook.
- Concurrency is non-cancelling so later runs cannot interrupt an active backfill.

## Credential
The workflow reads the existing Render API token only from the GitHub Actions secret MARKETINTEL_API_TOKEN. The value is never stored in source control or printed. If the secret is absent, the workflow safely skips ingestion. Add the existing token value directly in GitHub repository Settings -> Secrets and variables -> Actions; do not paste it into ChatGPT or commit it.

## Model cutoff
Historical backfill rejects end dates after 2026-11-11. Daily mode stores post-cutoff observations as monitoring data and does not silently include them in the historical validation dataset.

## Acceptance
1. Authenticated logbook preflight succeeds.
2. NSE bars are stored in PostgreSQL and /api/exchange-intelligence/health shows bar_rows increasing.
3. Historical decision endpoints can access sufficient stored bars; otherwise record the remaining coverage gap.
4. The final development_logbook append persists after restart.
5. The artifact records rows, date coverage, errors, source and raw-adjustment status.
