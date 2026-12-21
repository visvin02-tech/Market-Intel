# 2026-12-19 01:40 IST — scheduled model-proof surveillance

## Scope
Read-only inspection of PR #155, its research-branch shadow artifacts/logbook, and current public source terms. No workflow rerun, data collection, trigger, settlement, model mutation, merge, deployment, spend, credential request or trading action was performed.

## Repository state
- PR #155: https://github.com/visvin02-tech/Market-Intel/pull/155 — OPEN, UNMERGED.
- PR base SHA: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- PR head SHA: `e065686b58eabf67e78744ebb60e480b35835812`.
- Latest available current-head workflow evidence remains the 2026-12-19 00:49 IST review: four of seven checks passed; three smoke workflows failed with JSONDecodeError on empty/non-JSON HTTP response. Their underlying run IDs are recorded in that prior addendum/logbook. No newer workflow-run listing/action was available in this review, so these outcomes are not represented as newly rerun or fixed.
- Main application, forecast engine and research endpoint last verified deployments remain respectively `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, and `1205f3dc69629eb9095812a8f9da2e5f853024ce`; this run did not obtain a fresh Render deploy inspection. Treat as last-known, not newly confirmed.

## Shadow state
- `data/shadow/latest_run.json` unchanged: source trading date 2026-12-16; 60 forecasts; 160 gate audits; 220 events; zero settlements; no raw market data persisted.
- Latest-run blob SHA: `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
- Ledger blob SHA: `3852cd87733eba6c889f1b343d89709bb49e63f7`.
- Stored audit metadata reports VALID, zero errors, zero reconstruction mismatches, ledger digest `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`; this is stored prior audit evidence, not a fresh audit execution.
- TejHQ status URL `https://api.tejhq.dev/v1/status` was attempted through public web retrieval and was inaccessible. No newer trading date established; no trigger or settlement. Corporate-action absence is not inferred.

## Current public-source rights review
- TejHQ terms page fetched 2026-12-19; terms revision shown as 2026-11-26: https://tejhq.dev/data-terms. It states personal research/backtesting/paper trading/private dashboards permitted, raw data redistribution prohibited, and TejHQ has no NSE/BSE/NSE Indices licence or written clarification. Exchange terms apply independently. This remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- API docs: https://tejhq.dev/docs. Keyless endpoints include raw OHLCV, snapshot, actions; status is documented. Adjusted prices, delivery and symbol history require a free key. No key requested or obtained.
- Free key page: https://tejhq.dev/keys. No account or credentials were accessed.
- NSE Data Sharing & Usage Policy: https://nseindia.in/static/market-data/nse-data-policy confirms formal policy governing data usage, sharing and distribution. It does not itself resolve rights for this TejHQ-derived research workflow.
- RBI DBIE is a public downloadable time-series research resource (https://data.rbi.org.in; RBI background https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=58132), but series-level licence, release-vintage and point-in-time timestamp contract have not been established. No series ingested.

## Statistical acceptance
- Historical run-41 reproducibility is prior PASS for mechanical recomputation only.
- Current statistical superiority: NOT PROVEN.
- 252-session diagnostic remains adverse and LOW_POWER_NOT_PROVEN: 10 OOS forecasts, two folds, ROC-AUC 0.04, Brier 0.379142 vs baseline 0.278839, balanced accuracy 0.10; regression MAE 0.348667 vs zero-baseline MAE 0.291201. Candidate provenance remains not independently authenticated.
- Balanced/unweighted ablation, prior correction, chronological calibration and nonlinear challenger: NOT TESTED.
- 2022+ inspected holdout cannot be relabelled untouched confirmatory data. Fresh forward confirmation remains required.
- Sector/index validation, full portfolio economics and external human review: NOT TESTED / NOT PERFORMED as applicable. Long-horizon prospective outcomes: NOT MATURED.

## Next action and residual risk
Fix smoke-test response diagnostics on the research branch before rerunning the three failed smoke workflows; execute controlled probability-model ablations only on development folds; independently recompute all paired results; preserve untouched prospective confirmation. Do not merge/deploy or relax minimum sample criteria. $0, no authorization request, no restricted data, no live execution; every decision NO_TRADE.
