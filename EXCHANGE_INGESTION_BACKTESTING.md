# Exchange Evidence Ingestion & Historical Backtesting

## API
- GET `/api/exchange-intelligence/health`
- POST `/api/exchange-intelligence/ingest/run` — daily automated ingestion
- POST `/api/exchange-intelligence/ingest/nse-history` — bounded historical NSE bhavcopy backfill (up to 30 weekday sessions per call; repeat using next_start_date)
- POST `/api/exchange-intelligence/ingest/bars` — authenticated normalized OHLCV batch
- POST `/api/exchange-intelligence/ingest/evidence` — authenticated official filing/evidence batch
- GET `/api/backtest/health`
- POST `/api/backtest/run` — authenticated historical baseline backtest

All POST routes inherit MarketIntel's Bearer-token middleware.

## Sources and access
- NSE daily equity prices use the exchange-published full bhavcopy archive at `nsearchives.nseindia.com/products/content/sec_bhavdata_full_DDMMYYYY.csv`.
- NSE and BSE corporate-filing adapters accept normalized JSON feeds configured through `MARKETINTEL_NSE_FILINGS_JSON_URL` and `MARKETINTEL_BSE_FILINGS_JSON_URL`. Records must link to the corresponding official exchange domain.
- BSE EOD data uses `MARKETINTEL_BSE_EOD_JSON_URL`, an authorized BSE or licensed-vendor normalized JSON endpoint. BSE information products and historical data are subscription products; no access control is bypassed. If a licensed provider hosts the normalized feed, explicitly allowlist its hostname in `MARKETINTEL_EXCHANGE_PROVIDER_HOSTS` (comma-separated); filing records must still link to the official exchange domain.
- Provider JSON schemas: `{"bars":[{"symbol":"ABC","trade_date":"YYYY-MM-DD","open":1,"high":1,"low":1,"close":1,"volume":100,"source_url":"https://www.bseindia.com/..."}]}`; filing schema is `{"items":[{"symbol":"ABC","event_id":"stable-id","category":"RESULTS","headline":"...","details":"...","source_url":"https://www.bseindia.com/...","published_at":"ISO-8601-with-zone","observed_at":"ISO-8601-with-zone","source_class":"EXCHANGE_FILING","primary_source":true}]}`.
- Configure only HTTPS URLs. The adapter validates the exchange host; it does not crawl arbitrary pages.

## Authentication and continuous incremental collection
- GitHub Actions calls the write endpoint with `Authorization: Bearer $MARKETINTEL_API_TOKEN`; the API's existing mutation middleware validates the token before the handler runs. Tokens are stored only as GitHub Actions secrets and Render environment variables, never in code or logs.
- The weekday workflow runs at 21:30 IST. Set the GitHub Actions variable `MARKETINTEL_API_BASE` to the explicitly approved research/staging HTTPS endpoint. The workflow intentionally has no production URL fallback.
- Each run checks service health, fetches the latest available weekday EOD file in a bounded seven-calendar-day lookback (weekends/exchange holidays are expected), validates OHLCV, and upserts by `(exchange,symbol,trade_date)`. Repeated runs are idempotent at that key; newly published sessions are appended as the series grows.
- Every automated run writes a receipt to `mi_ingestion_runs` with run ID, start/end timestamps, status and source-level outcome. Credentials and raw response bodies are not stored in the receipt.
- NSE collection fails closed unless Render has `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=true`. This is an operator attestation that applicable rights have been confirmed, not an automated legal determination. A public URL or successful HTTP response is not proof of data-use rights.
- BSE EOD and filing feeds remain disabled until their authorized HTTPS endpoints and host allowlists are configured. A run with blocked, missing or failed sources is reported as BLOCKED/PARTIAL and cannot be marked SUCCESS.
- Configure durable PostgreSQL before relying on continuity; SQLite on ephemeral hosting is not a durable collection store.

## Backtesting
The baseline momentum strategy uses prior close data for signals and next-session open for entry, with configurable lookback, threshold, holding period, transaction cost and slippage. It returns chronological out-of-sample statistics, drawdown, win rate, CAGR and trade log. The benchmark is optional.

## Material limitations
- NSE daily bhavcopy is EOD, not intraday.
- BSE and corporate filings do not ingest until authorized feed URLs and entitlements are configured.
- Historical BSE coverage and historical NSE data backfill are dependent on the configured provider; this first release ingests the current NSE bhavcopy per scheduled run.
- This baseline is not yet an institutionally validated backtest: adjusted total-return prices, point-in-time historical constituents, delisted companies, corporate actions, delisting returns, liquidity/impact modeling, and independently verified benchmarks remain necessary to claim survivorship-free validation.
- SQLite on Render Free is ephemeral. Use durable PostgreSQL before production ingestion; health explicitly reports the storage mode.
- Ingestion is not an investment recommendation. All signals remain evidence-gated and NO TRADE applies when required sources or checks are missing.


## Historical NSE EOD backfill (2020-01-01 to 2026-11-11)
The workflow `.github/workflows/nse-history-backfill.yml` calls the authenticated MarketIntel ingestion API; it never reads a direct database credential. It uses the existing `MARKETINTEL_API_TOKEN` GitHub Actions secret only. If the secret is absent, the workflow writes a `BLOCKED_MISSING_GITHUB_ACTIONS_SECRET` manifest and performs no ingestion. Configure the existing token directly in GitHub repository Settings → Secrets and variables → Actions; never paste it into chat or source control. The workflow records RAW_UNADJUSTED prices as research-only and does not change the frozen 2026-11-11 model cutoff.


## Research branch implementation status (18 Dec 2026)
The authenticated incremental collector changes are isolated on `research/authenticated-continuous-ingestion-2026-12-18`. They do not enable the NSE rights flag, merge to main, or deploy to Render. Before activation, configure the research endpoint, matching API token, durable database, and source-rights approval where applicable; then run the ingestion regression tests and one controlled end-to-end collection.
