# 2026-12-20 16:43 IST — MODEL-PROOF surveillance

## GitHub / engineering
PR #155 remains the research PR for `research/model-proof-framework-2026-12-16`; merge/deployment prohibited absent explicit approval. A fresh pull_request workflow lookup for the queried branch commit returned seven completed successes: model-proof tests 50606785322; public-source India market model tournament 50606785304; forecast service smoke 50606785262; production acceptance smoke 50606785265; three-barrier recovery 50606785282; IPO V2 50606785273; IPO pre-listing smoke 50606785270. Connector output did not expose the PR's current head SHA in this run; do not label these as independently verified against a newly resolved PR head. Model-proof job 156153957249 completed successfully. Forecast and production smoke jobs also passed.

Historical tournament run 50606785304, job 156153973272: dependencies, environment capture, compilation/targeted tests and rights check passed; actual data collection/strict 2025–2026 holdout step was SKIPPED. Rights gate remains closed (`MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`). Artifact 17358107889, 816 bytes, created 2026-12-20T09:20:47Z; gate-only evidence, not a historical scorecard. No raw bars were retained or exposed.

## Shadow ledger
Fetched `data/shadow/latest_run.json`: blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`; source date 2026-12-16; 60 forecasts, 160 gate audits, 220 events, zero settlements; stored ledger status VALID; raw_market_data_persisted=false; engine pin `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model hash `ee4264a1408e5ae48f538e8806bc786e3817bd78ff6e6ace808ef1c4a91315f7`. Ledger blob SHA `3852cd87733eba6c889f1b343d89709bb49e63f7`. Trigger file unchanged at `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. No fresh independent ledger execution was performed; stored VALID is not re-certified. TejHQ exact status endpoint retrieval failed in this run; no current trading_date/action-feed state inferred and no trigger or settlement performed. TejHQ docs page currently states last ingest 2026-12-18, published 2026-12-19 01:53 IST; this is documentation metadata, not a substitute for the exact status endpoint response.

## Render
Latest deploy lists confirm LIVE:
- Research endpoint deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Forecast engine deploy `dep-dce26ogn74is738pe56g`, pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app deploy `dep-dcfrpi6gekts73e5vq40`, commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
No deploy, merge, configuration, secret, database or security change.

## Audit / source screening
Inspected independent audit source files. Shadow audit blob SHA `5ca83121e21d480484832324baf5f2d7e51ef98f` independently recomputes event hashes and append-only relationships, not predictive accuracy. Historical audit blob SHA `c89c1ac86b456b97abe2e3cdae2b978523e720bb` is designed to independently recompute scorecard/chronology but no eligible completed historical scorecard was available for acceptance. No independent scorecard recomputation result is claimed.

Fresh public source checks:
- TejHQ terms: https://tejhq.dev/data-terms (revision 2026-11-26): personal-use restrictions; raw redistribution prohibited; TejHQ states it has no NSE/BSE/NSE Indices licence; exchange rights remain independently unconfirmed.
- TejHQ API docs: https://tejhq.dev/docs (page reports last ingest 2026-12-18, published 2026-12-19 01:53 IST).
- Dataset README: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md; public parquet is month-lagged; data licence is not the code MIT licence.
- NSE policy: https://www.nseindia.in/static/market-data/nse-data-policy; NSE data-vending page: https://www.nse.in/static/nse-data-and-analytics/data-information-vending (tariff effective 2026-04-01, page updated 2026-04-24).
No data key requested, no restricted data accessed, no raw data downloaded or persisted.

## Acceptance
Engineering workflows above: PASS for their bounded tests/smokes. Historical data collection and strict holdout: BLOCKED by closed rights flag. Historical predictive superiority: NOT PROVEN. Shadow stored integrity: previously recorded VALID only; fresh independent audit NOT RUN. Shadow freshness/action verification: BLOCKED pending exact status/action feed. Deployed 21/60-session fold defect remains; 126/252 are not deployed outputs. Full portfolio economics and sector/index validation: NOT TESTED. 126/252 prospective outcomes: NOT MATURED. External human review: NOT PERFORMED. All decisions remain NO_TRADE. Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Spend: $0.
