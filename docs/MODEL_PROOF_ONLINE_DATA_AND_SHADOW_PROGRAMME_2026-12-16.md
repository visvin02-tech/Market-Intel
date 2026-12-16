# MarketIntel historical data and prospective shadow programme — 16 Dec 2026

## Purpose and boundary

This is a private personal research programme, not a production data integration or trading authorisation. All decisions remain NO_TRADE. No raw market bars or parquet files may be committed to this public repository or attached as workflow artifacts.

## Source inventory

### TejHQ Indian markets dataset and API

- Dataset: https://huggingface.co/datasets/tejhq/indian-markets
- Data terms: https://tejhq.dev/data-terms
- API status: https://api.tejhq.dev/v1/status
- Public pipeline: https://github.com/tejhq/tej-bazaar
- Dataset revision is resolved at run time and pinned in each manifest.
- Coverage described by the dataset card: NSE equity EOD from 2010-01-04; BSE equity from 2024-07-08; approximately 7.33 million rows and 1.25 GB across seven parquet trees.
- Trees include raw OHLCV, corporate actions, back-adjusted prices, symbol history, metrics, point-in-time monthly liquidity universe and delivery data.
- The liquidity universe ranks instruments by trailing 63-session turnover on the first trading day of each month; delisted names remain in months in which they qualified.
- Adjusted close includes split, bonus and dividend factors. Rights, buybacks, demergers, mergers and unclassified actions are not scaled by the published adjustment series.
- The free keyless API provides raw OHLCV, snapshots, actions and pipeline status. Adjusted-price API endpoints require a free key; this programme does not request or create a key.

**Rights classification:** TejHQ permits private personal research/backtesting and paper trading, but says it holds no NSE/BSE exchange licence and cannot grant exchange rights. The dataset is therefore PERSONAL_RESEARCH_ONLY; exchange-level reuse rights remain unconfirmed. Do not integrate into a user-facing, multi-user or commercial MarketIntel product, and do not redistribute raw data. Derived predictions, aggregate metrics and hashes only are retained.

### Other sources screened

- Nifty Indices official historical CSV page: the data exists, including price and total-return index histories, but the site's terms limit use to personal, non-commercial purposes and prohibit automated collection and copying/aggregation without written permission. Not ingested into the automated tournament. <https://www.niftyindices.com/reports/historical-data> · <https://www.niftyindices.com/terms-of-use>
- BSE Historical Data download utility: terms describe individual manual research use; underlying rights remain with BSE and automated high-volume requests are prohibited. Not ingested into the automated tournament. <https://bse.nsehistoricaldata.co.in/terms>
- NSE website: terms prohibit systematic/automated data collection and expressly prohibit use of site content for virtual trading or simulation. No automated NSE website extraction is performed. <https://www.nse.in/static/nse-terms-of-use>
- RBI DBIE: the RBI handbook confirms long historical series and reusable download formats, but a sufficiently clear reuse licence and machine-readable release-vintage contract have not yet been verified. Candidate only; not ingested. <https://www.rbi.org.in/SCRIPTs/PublicationsView.aspx?id=24094>

- Aswin Indian market historical data: non-commercial research licence only; not used as an authoritative product data feed.
- Yahoo Finance: automated scraping is not an acceptable ingestion route under its access terms; not used.
- Official NSE/BSE archives: public visibility is not a blanket reuse grant. User has deferred additional NSE authorisation; no restricted or chargeable bulk datasets are accessed.
- SEC EDGAR: free public US company filing/XBRL data, useful for US fundamentals only; not a substitute for Indian price history.
- RBI/OGD/FRED: candidate macro series only after each dataset's licence, vintage and release timestamp are verified.

## First prospective shadow run

- Workflow run: https://github.com/visvin02-tech/Market-Intel/actions/runs/49820148663
- Result: workflow SUCCESS; exact live forecast engine commit pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Source trading date: 2026-12-16.
- 10 predeclared NSE symbols loaded; 60 immutable forecast events recorded across 1, 5, 21, 60, 126 and 252 sessions.
- No raw market bars persisted; the ledger stores only forecasts, input hashes, source metadata and gate results.
- No outcomes had matured at the first run; settlement count is zero.
- Official engine gate: all 1- and 5-session outputs ABSTAIN because chronological research gates did not all pass; 21- and 60-session calls were rejected because the hard-coded 80-row test fold produces fewer than five test origins; 126/252 are unsupported by the deployed API.
- Every event is marked NO_TRADE. Ungated diagnostic probabilities are recorded only to score the underlying model prospectively; they do not override official abstention.
- The runner now appends versioned GATE_AUDIT events for existing forecasts after reconstructing their exact input history by hash. It records detailed official validation metrics and structured rejection details without rewriting the original FORECAST event. A separate candidate validation uses test_size=max(80, 5*horizon), four folds through 126 sessions and two folds at 252 sessions; fewer than 30 out-of-sample forecasts is labelled LOW_POWER_NOT_PROVEN. This candidate gate is research-only and does not change the deployed engine or its NO_TRADE decision.

### Official deployed-engine gate audit — first 10-symbol sample

A separate, hash-matched re-execution of the official validation gate was appended as immutable GATE_AUDIT events. These are per-symbol historical validation diagnostics, not matured prospective outcomes and not a market-wide statistical proof.

| Horizon | Gate result | Mean ROC-AUC | Mean Brier | Mean Brier skill vs 0.25 | Mean return skill vs zero |
|---|---:|---:|---:|---:|---:|
| 1 session | 10/10 ABSTAIN | 0.502 | 0.261 | -0.044 | -0.047 |
| 5 sessions | 10/10 ABSTAIN | 0.488 | 0.280 | -0.101 | -0.240 |
| 21 sessions | 10/10 input rejected | Not scored | Not scored | Not scored | Not scored |
| 60 sessions | 10/10 input rejected | Not scored | Not scored | Not scored | Not scored |

The 1- and 5-session results show no demonstrated predictive edge in this initial sample: average ROC-AUC is near 0.50 and Brier skill is negative. The official gate correctly abstained. The 21/60-session failures are an implementation issue: test_size=80 creates fewer than five test origins per fold. The 126/252-session API calls are unsupported. Do not convert these failures into a BUY signal.

The action-history API returned HTTP 429 for five symbols during one run. The runner now uses a 2.5-second minimum interval and bounded Retry-After/exponential backoff. No settlement is allowed where the corporate-action history is unavailable.

## Historical tournament design

- Engine source pinned to the live Render forecast-engine commit: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Cohort: top 50 by trailing turnover at the first universe rebalance on/after 2022-01-01; fixed before the holdout and never selected using later returns.
- Historical data is downloaded to ephemeral workflow storage. Only source hashes, derived forecast rows and aggregate scorecards are retained.
- Features are computed from adjusted close and adjusted high/low; volume remains raw. The model feature function is taken from the pinned forecast engine.
- Forecast origins are non-overlapping per symbol and horizon. Training labels are purged so their target windows end before each test block.
- Horizons: 1, 5, 21, 63, 126 and 252 sessions.
- Baselines: zero return, expanding historical mean and 20-session momentum.
- Metrics: MAE, RMSE, MASE proxy, direction/balanced accuracy, MCC, Brier, log loss, calibration, date-cluster circular block-bootstrap intervals, approximate p-values with Holm correction and cost sensitivities.
- Target windows containing rights, buybacks, demergers, mergers or unclassified actions are excluded. The dataset's published adjustment factors handle splits, bonuses and dividends.
- Forecast origins are assumed to occur at 08:30 IST on the session after the last EOD bar; the dataset does not expose per-row publication timestamps.
- The fixed cohort is a 2022-start sample, not a full historical universe. Official index and verified sector baselines are not present in this source and remain NOT TESTED.
- Per-forecast cost sensitivity is not a full portfolio simulator; taxes, spread, market impact, capacity, intraday execution and portfolio-level risk are not yet certified.

## Prospective shadow design

- Uses the exact live deployed engine source commit, not the newer research branch head.
- Captures 1, 5, 21, 60, 126 and 252-session diagnostic probabilities for a predeclared 10-stock sample.
- For horizons 1–60, the official engine gate output or abstention is recorded separately. The diagnostic probability is retained for research scoring only; it does not override the gate.
- 126/252-session outputs are research extensions of the same feature/model family and are not supported by the deployed API.
- Each forecast is immutable and records model-code hash, input-history hash, source date, creation time, horizon, source rights status and NO_TRADE disposition.
- Settlements are separate immutable events. A settlement is scored only when the price history and corporate-action feed are both available and no action falls within the target window. Failed action-feed requests are retried, never treated as no-action evidence.
- Raw bars are never stored in the ledger.

## Known engine defects and acceptance limits

1. The deployed API caps horizons at 60 sessions. The 126/252 shadow horizons are not production engine outputs.
2. The deployed validation route hard-codes `test_size=80`; with 21/60-session horizons it creates fewer than five test origins per fold and rejects the input. Do not weaken the five-observation minimum; fix test sizing in a separate reviewed engine patch.
3. The API's user-supplied data provenance is not independently authenticated. The shadow pipeline records external source hashes, but this does not make the deployed endpoint independently authenticated.
4. Source publication timestamps, sector classifications and official index histories are incomplete.
5. TejHQ exchange-level rights remain unconfirmed for product use.
6. The independent audit is a separate computational recomputation, not an external human, regulatory or investment audit.
7. Prospective 21/63/126/252-session outcomes cannot all mature by 28 Dec 2026. Any immature horizon remains NOT PROVEN.

## Workflows and evidence

- Prospective workflow: `.github/workflows/model-shadow-validation.yml`.
- Historical tournament: `.github/workflows/model-proof-historical-tournament.yml`.
- Immutable ledger: `data/shadow/shadow_predictions.jsonl`.
- Latest run status: `data/shadow/latest_run.json`.
- Independent recomputation: `scripts/independent_model_proof_audit.py` for the historical scorecard and `scripts/independent_shadow_ledger_audit.py` for prospective event-ledger integrity. Both are separate computations; neither is an external human review.
- All changes remain in research PR #155; no merge, production deployment, database mutation or trading action is performed.
