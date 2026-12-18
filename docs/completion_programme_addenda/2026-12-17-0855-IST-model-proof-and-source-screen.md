# 2026-12-17 08:55 IST — model-proof reanalysis, bootstrap correction and source-rights screen

## Run identity and safe state

- PR #155 remains OPEN and unmerged: `https://github.com/visvin02-tech/Market-Intel/pull/155`.
- Research branch head: `9aaf0f980619d96a6f2e36e66795fc1811206b87`. Main remains `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Live forecast-engine deployment remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main MarketIntel API remains `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. No deployment, merge, migration, secret or environment change was made.
- Current API health returned HTTP 200; PostgreSQL is configured, but `market_data=NOT CONNECTED`. The authenticated source-refresh workflow skipped because `MARKETINTEL_API_TOKEN` is absent from GitHub Actions; no secret was read or changed.
- All decisions remain `NO_TRADE`; research/shadow only. No broker orders or IPO applications.

## Historical artifact and independent recomputation

- Historical workflow `49961014215` completed SUCCESS on 2026-12-17. Exact artifact: `https://github.com/visvin02-tech/Market-Intel/actions/runs/49961014215/artifacts/17075330811`.
- Artifact ZIP SHA-256: `130e33706374a5fe7728916fea37f056d7385cf06bb4d98a2a3965f6700bd48b`. Scorecard SHA-256: `ef4d0ae40bd3bc5fea4c2d0c056b18c6288197b3b9275a15c928340c8e763dac`. Derived forecasts CSV SHA-256: `55b70bb5e75dab7088787576c7a235290112414d35ac6284d8f2ef940fa17931`. Manifest SHA-256: `91a0dc6e44b8bdf48facdd7715c6806e597ef7cb770c0954b3687409098f5b58`.
- Dataset revision: `30ddb6488a6fe41309ac0d78d7f346a3281f2a2b`; fetched at `2026-12-17T02:40:22.690074Z`. Source manifest contains per-file SHA-256 hashes. Raw parquet cache was deleted before artifact publication; artifact contains only derived forecast rows, scorecard, manifest and audit.
- Coverage: 50-symbol frozen top-50 liquidity cohort as of 2022-01-03; 49 symbols scored; 213,057 paired derived forecast rows; horizons 1, 5, 21, 63, 126 and 252 sessions; 18 horizon/benchmark groups. ZOMATO lacked minimum history; IRCTC had insufficient training rows; unadjusted rights/buyback/demerger/merger/other action windows were excluded.
- Workflow's independent audit passed mechanical chronology/uniqueness/source-hash checks: 213,057 rows, 18 groups, zero reported errors. It explicitly states this is not a model-accuracy certificate and external human review was NOT PERFORMED.
- A separate ephemeral recomputation of the derived CSV checked MAE, RMSE, Brier, benchmark Brier, direction accuracy, log loss, calibration ECE, MASE and the old scorecard date-cluster bootstrap across all 18 groups; no numeric mismatches were found. The secondary tournament's date-cluster bootstrap and DM-HAC values were also independently recomputed; no mismatches were found for scored groups. Holm values matched for all nine groups with sufficient date clusters. This ad hoc recomputation is not yet a committed reproducible audit artifact; do not treat the independent-acceptance gate as complete. Ephemeral recomputation script hashes: `3a60f548cc3798331b6f3fa05360b09b040efa49b1f7d5aa18f755533391e695` and `e7d6a29bee6211746460f0f051151f1715ea82b4ed8f0cb075378a98404ec1af`.

## What the historical scorecard says (exploratory, not accepted proof)

- Against the zero-return benchmark, model Brier scores were worse at every horizon: 1-session 0.250367 vs 0.250000; 5-session 0.251651 vs 0.250000; 21-session 0.257894 vs 0.250000; 63-session 0.264174 vs 0.250000; 126-session 0.261654 vs 0.250000; 252-session 0.278723 vs 0.250000.
- Model MAE and RMSE were also worse than zero-return at every horizon. Direction accuracy was 50.56%, 49.96%, 48.79%, 46.26%, 46.93% and 35.80%, respectively. MCC was near zero or negative.
- The reported MASE values below 1 do not override the out-of-sample zero-return comparison: the MASE denominator is a training-only historical scale, not the test-set zero-return benchmark loss.
- In the secondary 40-bps per-forecast economic proxy, mean net return was negative at every horizon; this is not a full portfolio backtest. The scorecard explicitly marks full portfolio simulation, verified sector classification and official index benchmarks NOT TESTED.
- The old primary scorecard's `approx_two_sided_p` was zero for seven of nine scored groups because its bootstrap-sign calculation was uncentred and had no plus-one correction. Those zero values were not valid exact p-values. This is a statistical implementation defect, not evidence of a positive edge.

## Engineering correction now in the research branch

- Updated `model_proof.py` to report a two-sided absolute-tail p-value from the null-centred date-cluster bootstrap with plus-one Monte Carlo correction, while retaining the empirical bootstrap probability of positive improvement as a separate field.
- Updated `scripts/run_historical_model_proof.py` to use the tested null-centred helper rather than the old uncentred sign fraction for the scorecard's Holm family.
- Added a negative-skill regression test so the two-sided p-value cannot collapse to zero merely because the estimated effect is negative.
- Exact current-head test workflow `49967262349` completed SUCCESS at `9aaf0f980619d96a6f2e36e66795fc1811206b87`.
- Corrected historical tournament workflow `49967244466` was still IN_PROGRESS at this record. It is not counted as a completed rerun until its final artifact and audit are available. Its trigger head is `e289f78bdcabb97aae9d576bf472f75e22b1a811`; runner correction is in `916f8911e904b019f928990b242f889938887804`.

## Prospective shadow ledger

- `data/shadow/latest_run.json` still reports latest trading date `2026-12-16`; source terms `https://tejhq.dev/data-terms`; deployed forecast engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Ledger remains 220 append-only events: 60 FORECAST + 160 GATE_AUDIT; zero settlements. Independent ledger audit reports PASS_LEDGER_INTEGRITY, zero input reconstruction mismatches, ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. This is integrity, not accuracy certification.
- Current-run direct request to `https://api.tejhq.dev/v1/status` failed at DNS resolution in the execution environment. Action-feed lookup was therefore not established. No new trading date was inferred; `data/shadow/trigger.txt` remains unchanged; no new workflow was triggered. Do not settle the 1-session outcome without complete prices and corporate-action evidence. 21/60/126/252 outcomes remain immature or unsupported; long-horizon outcomes cannot be proven by 2026-12-28.
- Official engine gates continue to ABSTAIN/REJECT or report NOT_SUPPORTED_BY_DEPLOYED_ENGINE for horizons beyond the deployed support. The deployed API's 80-row test size remains inadequate for the five-origin minimum at 21/60 sessions; 126/252 are diagnostic extensions only.

## Source-rights and timestamp screen

- TejHQ data terms, updated 2026-11-26: `https://tejhq.dev/data-terms`. They explicitly allow free personal research/backtesting/paper shadow and private dashboards; they prohibit raw-data redistribution and state TejHQ has no NSE/BSE/NSE Indices licence and cannot grant exchange rights. The HF dataset's `exchange-public-data` tag is not a grant of exchange rights. All use remains `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; no raw bars/parquet are persisted in repository or workflow artifacts.
- NSE Terms of Use, updated 2026-12-15: `https://www.nseindia.in/static/nse-terms-of-use`. They prohibit systematic/automated data collection and virtual trading/simulation use of website content. NSE Data Sharing & Usage Policy: `https://www.nseindia.in/static/market-data/nse-data-policy`; market-data usage is agreement-bound and redistribution restricted. No NSE scraping, restricted access or authorization request was made.
- OGD Platform India Government Open Data License: `https://data.gov.in/Godl`. It permits royalty-free commercial and non-commercial derivative use only for eligible shareable, non-sensitive public-funded data with attribution; exclusions and dataset/provider authority still require per-dataset review. Potentially suitable for selected macro datasets, not a blanket equity-price licence.
- RBI disclaimer: `https://rbi.org.in/scripts/Disclaimer.aspx` permits accurate reproduction with acknowledgement except third-party copyrighted material. DBIE provides reusable downloadable time-series formats, but series-specific rights and release timestamps still require validation before point-in-time features or product use. Official DBIE reference: `https://data.rbi.org.in`.
- FRED terms: `https://fred.stlouisfed.org/legal/terms/` allow personal use but require contacting third-party owners before any non-personal use; API availability does not grant series rights. FRED/ALFRED series are not an Indian equity-price substitute.
- No new source was integrated. Publication-time and vintage evidence remains NOT TESTED for the candidate macro series.

## Residual acceptance gates

- BLOCKED: exchange rights for TejHQ-derived NSE/BSE data beyond personal research; do not productize.
- BLOCKED: prospective source status/action feed this run; no new shadow trigger or settlement.
- NOT PROVEN: predictive edge; current historical result shows no positive out-of-sample edge versus zero-return.
- NOT TESTED: full portfolio economics, turnover/drawdown/capacity/taxes, verified sectors, official index benchmark, delisted/symbol-continuity completeness, untouched rights-cleared holdout, feature-level no-future-row proof, independently authenticated publication timestamps.
- NOT PERFORMED: external human review.
- No spend, no data-rights bypass, no merge/deploy, no secret changes, no live execution. Never claim 100% until every required gate has reproducible evidence.
