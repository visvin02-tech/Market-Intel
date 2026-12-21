# 2026-12-21 10:47 IST — scheduled MODEL-PROOF surveillance

## Scope and operating boundary
Read-only verification plus append-only evidence recording. $0 spend. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No NSE authorization requested, no restricted or chargeable dataset accessed, no raw bars retained, no secrets/configuration changed, no merge/deployment, no trading or IPO application. All decisions remain NO_TRADE.

## Repository / exact implementation
- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155): OPEN / UNMERGED; branch `research/model-proof-framework-2026-12-16`; head `f4496b59acaf6e9e7cc946de1e4462c23a41ed99`; base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Exact-head pull_request workflows: model-proof framework tests 50726172002 PASS; probability challenger tests 50726172073 PASS; three-barrier recovery 50726171996 PASS; isolated forecast service smoke 50726172010 PASS; IPO pre-listing smoke 50726171998 PASS; IPO V2 tests 50726172014 PASS; public-source tournament 50726171989 job 156529394194 PASS only for bounded tests/rights gate; strict EOD/2025-26 holdout collection step 8 SKIPPED because rights approval gate remains closed.
- Exact-head production acceptance smoke 50726172051/job 156529394157 FAILED at "Verify current Render deployment and fail-closed production routes". No blind rerun; this is a production integration/availability check, not predictive model evidence.
- No push-triggered workflow runs returned for the exact PR head. No source/trigger commit was made.

## Live forecast engine
- Render service `marketintel-forecast-engine` remains on branch `marketintel-forecast-engine-deploy`; research harness continues to pin exact engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No retarget/deploy.
- Current deployed max horizon remains 60 sessions. Hard-coded test_size=80 produces fewer than five test origins for 21/60-session folds; preserve minimum sample rules and track as unresolved engine defect.

## Prospective shadow ledger
- `data/shadow/latest_run.json`: latest trading date 2026-12-18; completed 2026-12-20T20:18:54Z; 350 events = 120 forecasts + 220 gate audits + 10 settlements; 0 new events and 0 new gate audits; 10 symbols loaded; raw market data persisted=false; source rights PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED. Blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- `data/shadow/independent_audit.json`: PASS_LEDGER_INTEGRITY; 0 errors; 0 input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`; external human review NOT_PERFORMED; predictive accuracy NOT_CERTIFIED_BY_THIS_AUDIT. Blob SHA `8344710f20407a649c412d50df4c778adeada987`.
- `data/shadow/challenger_scorecard.json`: 0 matured candidate forecasts; 48 comparisons NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS; directional accuracy null/N/A, no eligible matured forecasts. Blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`. No percentage may be claimed from this prospective ledger.
- Trigger file remains `initial-shadow-run-2026-12-16`; blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. Direct status URL `https://api.tejhq.dev/v1/status` was attempted on this run and is inaccessible from the current web retrieval path. Therefore no newer source trading date or corporate-action feed was verified; do not infer no actions, do not update trigger, retry next run.

## Public-source / rights review
- Current TejHQ dataset card revision surfaced as `8b41595` (Hugging Face dataset page, 2026-12-21 retrieval); its coverage includes historical NSE EOD and action/universe trees, but the dataset README states adjusted prices and delivery require a free key and recent complete bulk access requires paid Retail/Pro. No key or paid access used.
- TejHQ terms page says updated 2026-11-26: personal/private research and backtesting permitted under TejHQ terms; raw data redistribution prohibited; TejHQ states it holds no NSE/BSE exchange licence and cannot grant exchange rights. This does not clear the data for a product or multi-user API. Source: https://tejhq.dev/data-terms. Dataset: https://huggingface.co/datasets/tejhq/indian-markets. API status attempted: https://api.tejhq.dev/v1/status.
- No data downloaded in this run. Existing rights gate remains closed; do not change it. No alternative source found in this run that proves complete, free, adjusted, point-in-time Indian equity history plus corporate actions and publication timestamps with sufficient reuse rights.

## Historical / scenario validation
- Tournament workflow 50726171989 completed successfully only because its bounded test and rights-check steps passed; the actual strict holdout collection was SKIPPED. The run is not a historical scorecard and supplies no historical accuracy percentage.
- Scenario matrix (monthly expanding windows, per-symbol and pooled, market regimes) remains NOT TESTED for the same missing rights-cleared complete PIT dataset. Sector/index strata remain NOT TESTED absent verified point-in-time classifications/index series. Portfolio economics remain NOT TESTED.
- Historical superiority, calibration, directional accuracy and 100% accuracy remain NOT PROVEN. 126/252-session prospective outcomes remain NOT PROVEN until maturity and verified settlement.

## Acceptance status
- PASS: bounded deterministic framework tests, challenger primitive tests, three-barrier checks, isolated public forecast contract smoke, IPO route tests; shadow ledger structural integrity.
- BLOCKED: strict historical holdout and full scenario matrix (rights gate / complete rights-cleared PIT data).
- NOT TESTED: matured challenger scorecard (0 matured), sector/index strata, full portfolio simulation.
- NOT PROVEN: predictive accuracy, calibrated probabilities, benchmark superiority, long-horizon outcomes.
- FAIL: exact-head production acceptance smoke 50726172051; no blind retry.
- NOT PERFORMED: external human review.
- Every forecast/decision remains NO_TRADE. No raw data artifact, paid service, NSE permission, secret, production deployment or trading action was used.
