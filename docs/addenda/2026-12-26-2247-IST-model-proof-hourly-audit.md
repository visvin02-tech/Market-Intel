# MarketIntel model-proof hourly audit — 2026-12-26 22:47 IST

## Scope and safety
- Private personal research / paper shadow only. $0 spend. No NSE authorization or credentials requested. No restricted/chargeable data, raw bars, merge, deployment, database mutation, live order or investment execution.
- All decisions remain NO_TRADE. TejHQ-derived material remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; exchange-level reuse rights remain independently unconfirmed.

## Repository and workflow evidence
- Repository: visvin02-tech/Market-Intel, main. The latest inspected main logbook blob before this append was `97e42b7b98cad44dfca58669675e0258ab0c4ce2`.
- PR #155: CLOSED/MERGED 2026-12-21 06:22:17Z. Merge authorization under the standing approval constraint remains unresolved; no further merge occurred.
- PR #170: OPEN/DRAFT; proposes adding main to shadow and historical workflow push filters. Main versions of both workflows still list only `research/model-proof-framework-2026-12-16` under push branches; `workflow_dispatch` exists. No dispatch performed.
- PR #171: OPEN/DRAFT; proposes event-aware SHA assertion correction. PR #180: OPEN/DRAFT; proposes changing the old hard-coded SHA in production smoke workflow. No merge or deployment.
- Recovery workflow run [51974506137](https://github.com/visvin02-tech/Market-Intel/actions/runs/51974506137): three barrier jobs concluded SUCCESS but each exported `passed=false`; final aggregator failed. Barrier 1 logs show 221 passed, 1 failed: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. It compares logbook SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` with workflow expression containing stale `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. Aggregator logs explicitly show Barrier 1/2/3 false and exit 1. This confirms the aggregator is correctly fail-closed; do not weaken it.
- Workflow log evidence: job IDs 160696684726 (barrier 1), 160697509562 (aggregator). Barrier 1 produced no artifact files in `barrier-results/`; do not claim a new diagnostic artifact.
- Render service read-only inspection: `srv-dcai65p7lnhs73bkr7ng`, plan free, region Singapore, not suspended; deploy `dep-dce26ogn74is738pe56g` remains LIVE at exact SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No secret or environment values read. No deployment initiated.

## Shadow ledger and scorecard
- `latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed 2026-12-20T20:18:54.038604Z; latest recorded source trading date 2026-12-18; 10/10 symbols loaded; 350 events (120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT); zero new events; embedded structural audit VALID, zero errors; raw market data persisted=false; trading_authorized=false.
- Ledger blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`; independent structural audit blob SHA `8344710f20407a649c412d50df4c778adeada987`; embedded ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural/hash integrity only, not accuracy certification.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 comparisons, zero matured eligible candidate forecasts, zero unique prospective forecast origins, zero date clusters. Directional accuracy NOT CALCULABLE (not 0%); bootstrap and confidence intervals NOT TESTED.
- A raw ledger diagnostic record for AXISBANK at 252 sessions reports 10 out-of-sample forecasts across two folds (5 each), directional accuracy 10%, balanced accuracy 10%, ROC-AUC 0.04, Brier 0.3791 versus baseline 0.2788 (Brier skill -0.3597), and LOW_POWER_NOT_PROVEN. It is explicitly USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED; do not pool it or treat it as accepted predictive evidence. It is a concrete negative diagnostic, not a prospective settlement.
- The 60-session AXISBANK diagnostic records an official deployed-engine input rejection for fold 1 due insufficient train/test observations or target classes. The 126/252 horizons are marked NOT_SUPPORTED_BY_DEPLOYED_ENGINE. This reinforces the known deployed API max horizon of 60 and the undersized 80-observation test design defect.

## Data source and rights
- Fresh web search on 2026-12-26 retrieved TejHQ terms (last updated 2026-11-26), API docs and Hugging Face dataset README. TejHQ describes keyless OHLCV/snapshot/actions/status and a public parquet dataset; adjusted-price endpoint requires a free key, not requested. Dataset terms say personal/research use only, no raw redistribution, and TejHQ has no exchange licence. Public visibility does not establish exchange reuse rights.
- TejHQ status endpoint direct retrieval via web returned an inaccessible-source error on this run. No newer trading date, action absence, trigger, settlement or opening prices inferred.
- TejHQ public homepage/search result reports its displayed parquet rows through 2026-10-30; this does not provide December prospective data. API status remains the required freshness source but unavailable.
- Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md ; https://api.tejhq.dev/v1/status

## Scenario and acceptance coverage
- Historical tournament: NOT TESTED this run; no new workflow dispatch or artifact.
- Jan–Jun to Jul and other monthly expanding-window scenarios: NOT TESTED.
- Regime/sector/news/earnings strata: NOT TESTED where reliable point-in-time labels are absent.
- Opening-gap check: NOT TESTED; no verified current open/previous close and no new pre-open frozen forecast set. No gap inferred.
- Date-cluster bootstrap, Holm correction, pooled paired baselines, untouched confirmatory holdout and independent recomputation of candidate metrics: NOT TESTED.
- External human review: NOT PERFORMED. Computational structural audit is not human certification.

## Status and next actions
- PASS: pinned Render deployment identity; repository files/workflows inspected; stored ledger structural audit remains valid; this addendum and logbook append committed.
- FAIL: recovery workflow acceptance (stale SHA assertion); aggregator correctly rejects all three false barrier outputs.
- BLOCKED: fresh source status/actions; main-branch automatic workflow trigger pending PR #170; historical tournament dispatch unavailable in this run; fresh prospective settlements.
- NOT TESTED: historical scenario matrix, opening-gap score, independent predictive recomputation, full statistical inference.
- NOT PROVEN: predictive superiority, long-horizon maturity, product clearance, external human acceptance.
- Next: fix the SHA test on isolated PR branch and rerun exact-head tests; retain fail-closed aggregator; resolve main trigger only through reviewed PR; retry keyless TejHQ status/action feed next run; if a newer source date is verified, update trigger exactly once using current blob SHA; do not backfill or rewrite forecasts.
- Residual risk: source provenance and exchange rights remain unconfirmed; latest source date is stale; historical candidate metrics are small-sample and unauthenticated; 21/60-session deployed validation folds are undersized; 126/252 are not deployed API outputs.
