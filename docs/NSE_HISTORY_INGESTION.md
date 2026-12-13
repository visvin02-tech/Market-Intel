# Official NSE EOD ingestion into MarketIntel

## Scope
This workflow uses the existing MarketIntel ingestion API to load official NSE daily full-bhavcopy data into the already connected PostgreSQL database. It does not connect to a paid provider or require a direct database credential in GitHub Actions.

- Historical validation dataset: 2020-01-01 through 2026-11-11.
- Daily monitoring mode: the most recent seven calendar days, ending yesterday.
- Source: official NSE EOD full-bhavcopy endpoint used by the application adapter.
- Stored fields include exchange, symbol, trade date, OHLC, volume, source URL and ingestion timestamp.
- Data is RAW_UNADJUSTED. It must not be treated as total-return adjusted or promoted to a live trading signal until corporate-action adjustments and point-in-time checks are complete.

## Workflow
File: .github/workflows/nse-history-backfill.yml

- Push to main after merge starts the historical backfill.
- Manual workflow dispatch supports backfill or daily mode.
- Weekday schedule runs daily monitoring at 16:30 UTC.
- Each API request is bounded to at most 365 calendar days and 30 weekday sessions.
- The API uses idempotent upserts; rerunning a date range is safe.
- The runner reads PostgreSQL database_size_bytes and stops at an 800 MB soft limit, preserving headroom under the Neon Free 1 GiB logical storage cap. It fails closed if the health endpoint cannot report database size.
- The workflow writes a run summary to artifacts/nse_history_backfill.json and appends one authenticated event to development_logbook.
- Concurrency is non-cancelling so a later run cannot interrupt an active historical backfill.

## Credential
The workflow reads the existing Render API token only from the GitHub Actions secret named MARKETINTEL_API_TOKEN. The value is never stored in source control or printed. If the secret is absent, the workflow safely skips ingestion and logs a warning. Add the existing token value directly in GitHub repository Settings -> Secrets and variables -> Actions; do not paste it into ChatGPT or commit it.

## Model cutoff and monitoring
Historical backfill rejects end dates after 2026-11-11. Daily mode stores post-cutoff observations separately as monitoring data; it must not silently enter the historical validation set. Model validation remains RESEARCH ONLY until point-in-time universe membership, corporate actions, transaction costs, independent holdout and statistical edge tests pass.

## Acceptance
1. Workflow reports successful authenticated preflight.
2. NSE bars are stored in PostgreSQL; /api/exchange-intelligence/health shows bar_rows increasing.
3. /api/historical/decision/RELIANCE can access sufficient bars; if it still returns insufficient history, the dataset gap is recorded.
4. The final development_logbook append is present and persists after restart.
5. The artifact records rows, date coverage, errors, source and raw-adjustment status.
