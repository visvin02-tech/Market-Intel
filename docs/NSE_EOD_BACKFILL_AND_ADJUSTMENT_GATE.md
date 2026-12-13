# NSE EOD backfill and adjustment gate

## Source and cost policy

- Source: official public NSE full-bhavcopy EOD archive through the existing MarketIntel exchange adapter.
- No paid market-data API, paid platform, subscription, trial, model endpoint or purchase is used.
- Treat exchange observations as internal research/operational data only; do not redistribute raw files or claim a commercial redistribution right.
- The GitHub Actions workflow calls the existing authenticated MarketIntel API. It does not connect directly to PostgreSQL and does not contain a database URL.
- It requires the already-existing GitHub Actions secret `MARKETINTEL_API_TOKEN`. If the secret is absent, the workflow exits with a safe skip; it does not create or reveal credentials.

## Dataset separation

The fixed historical validation cutoff is **2026-11-11**.

- `historical_validation_dataset`: backfill may end on or before 2026-11-11.
- `post_cutoff_monitoring`: daily monitoring must start after 2026-11-11.
- The API rejects requests that mix the two date classes.
- Initial backfill runs from 2020-01-01 through 2026-11-11 in bounded calendar windows and at most 30 weekday sessions per API request.
- Daily monitoring is scheduled weekdays at 16:30 UTC (22:00 India time), and uses the India local date rather than UTC yesterday.

The `mi_exchange_bars` table stores the dataset class on every row, so monitoring observations cannot silently be treated as part of the frozen historical validation dataset.

## Raw versus adjusted prices

Official NSE EOD bars are stored as:
- `adjustment_status = RAW_UNADJUSTED`
- adjusted OHLC fields = NULL
- adjustment manifest hash = empty

This is intentional. The ingestion workflow does **not** manufacture adjusted prices or infer corporate-action adjustments.

Schema migration v4 adds:
- dataset class
- adjustment status
- adjustment manifest SHA-256
- nullable adjusted OHLC fields
- `mi_data_manifests` registry

A row is eligible for adjusted-history research only when:
1. its adjustment status is `ADJUSTED_TOTAL_RETURN`;
2. adjusted OHLC values are present;
3. it references one consistent 64-character SHA-256 manifest;
4. that manifest exists in `mi_data_manifests` with both `adjustment_status=ADJUSTED_TOTAL_RETURN` and `validation_status=VERIFIED`.

Until all four conditions hold, stored historical decisions return an explicit HTTP 422 block and backtests return `BLOCKED_UNADJUSTED_DATA`. No order or trade permission is generated. Raw EOD observations are useful for data collection and reconciliation, not for a certified predictive decision.

## Persistence and logbook checks

The ingestion client:
- checks the authenticated admin logbook before starting;
- confirms the target is PostgreSQL, not ephemeral SQLite;
- checks each API batch's dataset class and raw adjustment status;
- checks the post-ingestion database bar count;
- appends a development_logbook event with the date range, batch outcomes, row counts, source and status;
- requires the API to return a persisted logbook record ID.

The workflow artifact contains the run summary and batch errors for 30 days. API tokens are never printed or written to artifacts.

## Workflow

- `.github/workflows/nse-history-backfill.yml` — initial backfill on merge to main, weekday scheduled post-cutoff monitoring, and manual dispatch.
- `.github/workflows/public-data-tournament.yml` — concurrency no longer cancels an earlier research run when a separate PR updates the workflow.

## Current limitations

- The NSE archive adapter does not provide a verified point-in-time total-return adjustment by itself.
- Corporate-action announcement timestamps, symbol/ISIN history, BSE EOD coverage, macro vintages, and source reconciliation still require validation.
- The manifest registry is intentionally empty until a complete adjustment pipeline passes those checks.
- No historical decision or backtest is accepted from raw/unverified data.
- The backfill workflow may skip if the existing GitHub secret is unavailable; this is a configuration dependency, not a reason to bypass authentication.

## Free-source forecasting research tournament

The repository now includes:
- `scripts/public_data_tournament.py`: NSE EOD and public Nifty index history, public FRED macro series, chronological rolling evaluation and baseline models including logistic/ridge, random forest, histogram gradient boosting, extra trees, gradient boosting, XGBoost, LightGBM, CatBoost, ARIMA, AutoARIMA, AutoETS, Theta, GARCH and EGARCH.
- `scripts/marketintel_advanced_research.py`: official NSE derivatives/company/regulator archive collection, local Chronos-3 Tiny and NeuralForecast NBEATS/NHITS/TFT/TCN experiments.
- `tests/test_public_data_tournament.py` and `tests/test_advanced_research_sources.py`: parser fallback and fail-closed intraday source tests.

TimeGPT hosted inference is excluded because it is paid. TimesFM 3.0 weights are excluded because the applicable model licence is not suitable for the intended use. HAR-RV remains blocked because no authorised open intraday dataset has passed provenance and terms review.

These experiments are research diagnostics only. The source scripts explicitly mark prices RAW_UNADJUSTED, set promotion eligibility to BLOCKED, and keep trade permission at NO_TRADE. A model being executed or scored is not evidence of predictive edge or production acceptance. The tournament must still complete point-in-time total-return adjustment, symbol/ISIN history, delisted coverage, source reconciliation, realistic costs, and untouched holdout/statistical acceptance before any model can be promoted.
