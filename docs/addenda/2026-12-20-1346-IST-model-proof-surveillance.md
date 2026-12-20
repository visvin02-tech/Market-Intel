# 2026-12-20 13:46 IST — MODEL-PROOF surveillance addendum

## Scope and exact evidence

- Repository: https://github.com/visvin02-tech/Market-Intel
- Research branch: `research/model-proof-framework-2026-12-16`; PR #155 remains the research-only change set and is not merged or deployed by this run.
- Workflow lookup: https://github.com/visvin02-tech/Market-Intel/actions
- Exact queried commit: `ad00d972dde198f5bff5a44dea7167d20f9a5abd`.
- Seven pull-request workflow runs associated with that commit were returned completed/success:
  - model-proof framework tests: [50589949541](https://github.com/visvin02-tech/Market-Intel/actions/runs/50589949541)
  - public-source India market model tournament: [50589949420](https://github.com/visvin02-tech/Market-Intel/actions/runs/50589949420)
  - IPO Intelligence V2 tests: [50589949438](https://github.com/visvin02-tech/Market-Intel/actions/runs/50589949438)
  - IPO pre-listing live route smoke: [50589949443](https://github.com/visvin02-tech/Market-Intel/actions/runs/50589949443)
  - live production acceptance smoke: [50589949453](https://github.com/visvin02-tech/Market-Intel/actions/runs/50589949453)
  - isolated forecast service smoke: [50589949437](https://github.com/visvin02-tech/Market-Intel/actions/runs/50589949437)
  - three-barrier recovery checks: [50589949451](https://github.com/visvin02-tech/Market-Intel/actions/runs/50589949451)
- Model-proof deterministic job `156101539129` completed success. Tournament job `156101701629` completed success as a workflow, but step “Collect official EOD and evaluate strict 2025-2026 holdout” was SKIPPED after the rights check. This is not a completed backtest.
- Tournament artifact [17351297308](https://github.com/visvin02-tech/Market-Intel/actions/runs/50589949420) is 816 bytes, created 2026-12-20T06:14:55Z, digest `sha256:acf93f13f7ed2919908decf5391a01d45ba43f5c2991c45f773180a1252f5a00`. It is rights-gate evidence only; no scorecard or raw bars are represented.
- The latest shadow files on the research branch remain unchanged: `latest_run.json` says source date 2026-12-16; 60 forecast events, 160 gate audits, 220 total events, zero settlements, stored ledger audit VALID with zero errors, and `raw_market_data_persisted=false`. The latest_run blob SHA is `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`; ledger blob SHA is `3852cd87733eba6c889f1b343d89709bb49e63f7`. These are repository-state observations, not a fresh execution of the independent audit during this run.
- Existing candidate evidence remains adverse/underpowered: 252-session AXISBANK diagnostic had AUC 0.04, Brier 0.379142 versus baseline 0.278839, and return MAE 0.348667 versus zero-baseline MAE 0.291201; validation decision FAIL_OR_INCONCLUSIVE. Do not generalize this single diagnostic to all instruments or horizons.
- Render workspace read-only deployment listing:
  - research endpoint deploy `dep-dcidhitbedkc73ego4q0`, LIVE at `1205f3dc69629eb9095812a8f9da2e5f853024ce`;
  - forecast engine deploy `dep-dce26ogn74is738pe56g`, LIVE at pinned `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`;
  - main app deploy `dep-dcfrpi6gekts73e5vq40`, LIVE at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
  No deploy, merge, configuration, secret, database, or security changes were made.
- Direct status URL https://api.tejhq.dev/v1/status was not accessible through the current web retrieval route. TejHQ docs search result reports last ingest 2026-12-18, published 2026-12-19 01:53 IST, but this is not a verified response body from the status endpoint. Therefore source trading_date and complete corporate-action feed are NOT VERIFIED; no trigger was changed and no settlement was attempted.

## Acceptance status

- PASS: seven GitHub workflow wrappers on the queried commit; model-proof deterministic job; historical rights-gate safety behavior; Render pinned forecast-engine deployment identity.
- BLOCKED: historical data collection and strict holdout because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; shadow freshness and action-feed confirmation because direct status/action evidence was unavailable.
- NOT PROVEN: historical predictive superiority, calibration superiority, and statistical edge.
- NOT TESTED: fresh independent shadow-ledger recomputation in this run; full portfolio simulation/economics; verified sector/index tests.
- NOT MATURED: 126/252-session prospective outcomes.
- NOT PERFORMED: external human review. Independent computational scripts are not external certification.
- Known deployed defect remains: hard-coded `test_size=80` yields inadequate 21/60-session validation folds; do not relax sample criteria. A separate research patch is required and must not be deployed without explicit approval.

## Rights, cost, and operational boundary

Fresh public-source review:
- TejHQ terms, revision dated 2026-11-26: https://tejhq.dev/data-terms — personal-use research/backtesting/paper use only; raw data redistribution prohibited; TejHQ states it has no NSE/BSE/NSE Indices licence and cannot grant exchange rights.
- TejHQ docs: https://tejhq.dev/docs — free/keyless endpoint scope is limited; adjusted endpoint requires free key; no key requested.
- NSE data vending: https://www.nse.in/static/nse-data-and-analytics/data-information-vending — NSE identifies EOD/historical and other market-data products and a tariff effective 2026-04-01.
- NSE data policy: https://nseindia.in/static/market-data/nse-data-policy — exchange data sharing/use is governed by separate policy and subscriber agreements.

All research results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw data was downloaded or retained in this run. Spend: $0. No credentials or NSE authorization requested. No rights bypass, merge, deployment, live trade, broker order, or IPO application. Every decision remains NO_TRADE.

## Next action

At next scheduled check, retry the exact TejHQ status endpoint and inspect action-feed completeness. Only trigger once if an actual status response confirms a newer trading_date than the repository's latest recorded date. Continue rights-gated historical diagnostics and report the gate honestly; do not label the 816-byte artifact as historical validation. Preserve all prospective forecasts and settle only fully matured, action-cleared outcomes.
