# MarketIntel validation addendum — 2026-12-13

**Parent logbook:** `docs/COMPLETION_PROGRAMME_LOGBOOK.md`  
**Research source branch:** `research/public-market-data-tournament-2026`  
**Research commit:** `0900130cdd4b5b213bea92af5e496bd653868d2b`  
**Workflow run:** `49012836046` (run #15)  
**Artifact:** `marketintel-public-data-tournament-2026-11-11` (ID `16646300009`)  
**Artifact SHA-256:** `d65f7099d3cdefb532da647ba371185c1d94a52924aa79bbaf3b6cd9114c5c2c`  
**Artifact size:** 34,576,321 bytes; temporary GitHub retention through 2026-12-26.

## 1. Production deployment reconciliation

- Main service deployment `dep-dcf2cenf3r2c73fg7il0` is now **LIVE** at commit `4857ec635d0357cb12da1de866cc3fcdb609fd87`.
- Render logs show `Application startup complete`, `Your service is live`, and multiple `GET /api/health` responses with HTTP 200 after the deployment.
- The prior live deployment at `fb276c4018d0255b4832cfcfb3952f47953a3927` was deactivated after the new deployment went live.
- GitHub recovery checks #133 and production route smoke #3 on the historical-intelligence commit completed successfully. The recorded smoke workflow checks core routes but does not include the new historical route family.
- The live endpoint inspection channel could not fetch API bodies directly, and no post-deploy request to `/api/historical/health`, `/api/historical/decision` or `/api/historical/decision/{symbol}` was observed in Render logs.
- Therefore: **deployment drift is closed; application startup and base health are verified; complete route-level production integrity remains PARTIAL** until the historical routes, readiness, storage and authenticated-write matrix are exercised against the live SHA.

## 2. Dataset collection result

The core public-source workflow completed its dataset collection and baseline scoring step before the later advanced-model step was cancelled.

| Measure | Observed |
|---|---:|
| Period | 2024-01-01 to 2026-11-11 |
| NSE equity EOD rows | 1,521,671 |
| NSE symbols | 3,151 |
| Nifty index rows | 95,808 |
| Distinct index names | 176 |
| Distinct index dates | 705 |
| Duplicate symbol/date keys | 0 |
| Null OHLCV values | 0 |
| Collection failures | 54 (mostly Nifty snapshot CSV parsing failures) |
| Macro factor columns | 0 usable series |

### Additional public-source observations
- Corporate-action JSON: 5,938 records, 2,118 symbols, 2,117 ISIN values; ex-dates span 2024-07-08 to 2026-11-11. The captured `caBroadcastDate` field is null for all 5,938 rows, so this feed is not yet safe as a publication-time point-in-time event source.
- Legacy financial-results JSON: 11,374 records, 2,138 symbols, 14 financial-year labels; exchange broadcast timestamps span 2024-07-08 to 2026-11-03. Financial periods in the records include older periods, so period-end date must not be confused with publication time.
- Integrated financial-results JSON: 20 records across 11 symbols, broadcast on 2026-11-11.
- NSE FII/DII snapshot: two records dated 2026-12-11 (DII and FII/FPI). This is a recent snapshot only, not a historical flow series.
- NSDL FPI archive page and RBI reference-rate archive page were fetched as HTML, but the captured tables were search/form shells rather than a usable historical dataset.
- FRED macro collection produced a date-only CSV with no macro series. The model's factor labels therefore overstate macro availability; do not describe this run as a validated macro-enhanced forecast.

## 3. Existing model tournament scorecard

The stored `model_factor_scorecard.csv` contains 3,228 out-of-sample score rows across 12 models, 51 series, and 5/21-session horizons.

Aggregate averages (not portfolio returns):

| Horizon | Rows | Mean MAE | Mean RMSE | Mean direction accuracy | Mean Brier |
|---|---:|---:|---:|---:|---:|
| 5 sessions | 1,836 | 1.99% | 2.63% | 51.27% | 0.267 |
| 21 sessions | 1,392 | 3.89% | 5.17% | 56.11% | 0.259 |

Scored models: Logistic/Ridge, Random Forest, HistGradientBoosting, Extra Trees, Gradient Boosting, XGBoost, LightGBM, CatBoost, AutoARIMA, AutoETS, Theta and GARCH. ARIMA(1,0,0) and EGARCH produced no valid scorecard rows.

### Material defects found
1. The top-five stock universe was selected using raw price winners from 2026-01-01 to 2026-11-11, then used in the same historical scoring. This is look-ahead universe selection and invalidates those stock results as an unbiased prospective test.
2. Top-five returns are raw close-price returns, not total returns adjusted for splits, dividends, delistings and symbol changes.
3. Macro data is empty. The `TECHNICAL_PLUS_MARKET_AND_MACRO` group duplicates the technical-plus-market group; it is not a real macro experiment.
4. ARIMA/AutoARIMA/AutoETS/Theta/GARCH/EGARCH paths use training-period positive-return prevalence as the direction probability. That is a constant base-rate probability, not a model-specific calibrated probability. Direction accuracy/Brier for these models must be labelled accordingly.
5. No transaction costs, taxes, spread, market impact, turnover, capacity or execution-price simulation are included in this scorecard.
6. Only 5- and 21-session horizons are scored. The run explicitly notes that 252-session labels are not matured; there is no certified mid/long-horizon evidence.
7. The 54 index parsing failures and empty macro file mean factor coverage is incomplete. Missing data must not be silently treated as available.
8. The workflow's advanced step was cancelled. No completed Chronos/NeuralForecast scorecard was present in the artifact.

**Conclusion:** This is a successful large EOD data-collection and baseline-execution attempt, not a validated predictive edge. No model is promoted. RESEARCH ONLY / NO TRADE remains mandatory.

## 4. Independent fixed-universe 2026 holdout diagnostic

A separate local diagnostic was run on the downloaded artifact, with no network access or external platform calls.

- Universe selection: top 20 symbols by 2024 median volume, requiring at least 120 observations during 2024.
- 18 symbols had matching 2026 symbol records. ZOMATO and GMRINFRA had no 2026 rows under those tickers; symbol change/delisting mapping remains unresolved and they were not silently replaced.
- Training: 2024 through 2025, with training labels required to mature by 2025-12-31.
- Test: 2026-01-01 through 2026-11-11, sampled non-overlapping at the forecast horizon.
- Execution target: next-session open entry to close at the 5th or 21st session.
- Models: logistic + ridge, random forest, extra trees, histogram gradient boosting; baselines: zero-return and training-period historical mean.
- Samples: 746 five-session test observations and 177 twenty-one-session test observations across 18 symbols.

Mean per-symbol model metrics:

| Horizon | Model | MAE | Direction accuracy | Brier |
|---|---|---:|---:|---:|
| 5 | Historical-mean baseline | 4.0% | 57.2% | 0.242 |
| 5 | Extra Trees | 4.0% | 55.5% | 0.249 |
| 5 | Random Forest | 4.2% | 55.7% | 0.260 |
| 5 | Logistic + Ridge | 4.2% | 54.5% | 0.257 |
| 21 | Historical-mean baseline | 8.3% | 61.0% | 0.242 |
| 21 | Extra Trees | 8.6% | 55.6% | 0.246 |
| 21 | Random Forest | 8.9% | 61.3% | 0.253 |
| 21 | Logistic + Ridge | 9.2% | 53.4% | 0.270 |

An illustrative classifier threshold of probability >=0.55 produced the following gross mean trade returns, weighted by trade count:

| Horizon | Model | Trades | Gross mean | Net at 20 bps cost | Net at 40 bps | Net at 60 bps |
|---|---|---:|---:|---:|---:|---:|
| 5 | Extra Trees | 159 | 0.40% | 0.20% | 0.00% | -0.20% |
| 5 | Random Forest | 246 | 0.42% | 0.22% | 0.02% | -0.18% |
| 5 | HistGradientBoosting | 269 | 0.26% | 0.06% | -0.14% | -0.34% |
| 21 | Extra Trees | 47 | 1.31% | 1.11% | 0.91% | 0.71% |
| 21 | HistGradientBoosting | 57 | 0.81% | 0.61% | 0.41% | 0.21% |
| 21 | Random Forest | 51 | 0.69% | 0.49% | 0.29% | 0.09% |

Cost rows are **sensitivity assumptions**, not verified brokerage or market-impact costs. This small test is not an untouched multi-year institutional holdout; it still uses raw/unadjusted OHLCV, an incomplete point-in-time universe and only a small fixed liquid-stock sample. It is useful for detecting weak/unstable results, not for recommending trades or promoting a model.

## 5. Free-only model execution policy correction

The current PR #30 research workflow contains:
- a conditional hosted TimeGPT 2.1 API call if `TIMEGPT_API_KEY` is present;
- TimesFM 3.0 local weights, whose published license restricts use to non-commercial/non-production purposes;
- a Yahoo Finance hourly fallback, which is unofficial and not equivalent to an authorised exchange feed.

These paths must be removed or disabled before rerunning under the user's free/open-source-only policy. Keep:
- scikit-learn, statsmodels, ARCH, XGBoost, LightGBM and CatBoost (subject to their individual open-source licenses);
- Chronos-3 open weights (Apache 2.0);
- NeuralForecast training from scratch (Apache 2.0);
- official NSE EOD, Nifty index and regulator/exchange filings where public and permitted.

Do not access TimeGPT, BigQuery/Vertex hosted model services, paid APIs, TimesFM 3.0 restricted weights, or any paid provider. Intraday HAR-RV remains blocked until an already-authorised public/open intraday dataset is validated.

## 6. Next acceptance work

1. Fix the research branch's future-return universe selection to use a date-frozen liquidity universe, with symbol/ISIN mapping and delisted names explicitly accounted for.
2. Make macro and index source failures visible; do not label absent macro data as present.
3. Separate model-generated probabilities from historical-prevalence baselines.
4. Remove hosted/paid and non-commercial-only model paths; remove Yahoo hourly data as an authoritative input.
5. Add realistic cost and next-session execution simulation, and a final untouched holdout.
6. Extend EOD history before claiming 1–5 year model validation; evaluate the TejHQ Parquet source against official NSE samples and its dataset terms.
7. Run the free-only workflow and preserve raw data manifest, hashes, model scorecards and execution status in a durable versioned location.
8. Verify the live historical endpoints and authenticated-write behavior on deployment SHA `4857ec635d0357cb12da1de866cc3fcdb609fd87`.

**Disposition:** Production deploy is live; route-level production acceptance remains partial. Historical model evaluation remains exploratory; no actionable signal is authorised.
