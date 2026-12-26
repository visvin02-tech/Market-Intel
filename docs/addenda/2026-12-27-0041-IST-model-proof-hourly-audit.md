# MarketIntel MODEL-PROOF hourly audit — 2026-12-27 00:41 IST

## Scope and safety
- Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Spend: $0. No paid endpoint, restricted dataset, credential, or authorization was used or requested.
- No raw market bars were written, no workflow was dispatched, no trigger file was changed, no PR was merged, no deployment/DB/secret/network mutation was performed, and no live execution occurred. Every decision remains NO_TRADE.

## Repository and deployment identity
- Repository: https://github.com/visvin02-tech/Market-Intel
- Main HEAD at start of this audit: `e4d07c799dde9f5fafb422fbd094adfae346c2d8` (2026-12-26T18:12:12Z).
- Research branch `research/model-proof-framework-2026-12-16` HEAD: `3beb34a3f48d3d7a56c6074643cba7d8cff4fa94` (2026-12-25T06:18:00Z).
- PR #155: CLOSED/MERGED 2026-12-21T06:22:17Z; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; PR head `68a65bb20c65750968db17ce7167c6ce9492a539`. This audit performed no merge.
- Forecast Render service `srv-dcai65p7lnhs73bkr7ng`: LIVE deployment `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, started 2026-12-11T16:22:58Z, finished 16:24:32Z. Confirmed with read-only deployment detail.
- Main Render service `srv-dc7rcbvlk1mc73fk1j1g`: latest listed deployment `dep-dckcbg56e07s73fj0r9g`, LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, started 2026-12-21T06:22:56Z, finished 06:23:50Z. Older deployment at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` is deactivated.

## Workflow evidence
- Latest recovery workflow on main: run [51987919999](https://github.com/visvin02-tech/Market-Intel/actions/runs/51987919999), completed FAILURE, head `e4d07c799dde9f5fafb422fbd094adfae346c2d8`.
- Barrier 1 and 2 each: 221 passed, 1 failed. Exact failing assertion: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`; it expects the currently deployed app SHA `934af443...` to appear in an expression still pinned to `8cb3cd113...`.
- Barrier 3: compile/import checks ran; API route-contract assertion failed. The required route set includes `/api/ipo/prelisting-health`, `/api/ipo/prelisting-recommendation`, `/api/market-data/status`, `/api/market-data/snapshot`, `/api/market-data/news`, `/api/market-data/refresh`, `/api/exchange-intelligence/health`, `/api/exchange-intelligence/ingest/run`, `/api/exchange-intelligence/ingest/nse-history`, `/api/backtest/health`, `/api/backtest/run`, `/api/historical/health`, `/api/historical/decision`, and `/api/historical/decision/{symbol}`. The exact missing route list is in run 51987919999 artifact `marketintel-barrier-3-diagnostics-51987919999`; artifact ZIP SHA-256 `00fb7812cbf1dad011cf0bd4686fce39a384f39db1e24acae10ae9941c6a237c`.
- Final aggregator correctly rejected false barrier outputs. No unchanged retry was initiated.
- Scheduled source-refresh run [51993486461](https://github.com/visvin02-tech/Market-Intel/actions/runs/51993486461) and post-test health monitor [51995144100](https://github.com/visvin02-tech/Market-Intel/actions/runs/51995144100) completed SUCCESS on the same main HEAD. These are not model-proof or predictive-accuracy acceptance.
- Main workflow definitions confirm both `model-shadow-validation.yml` and `model-proof-historical-tournament.yml` have push filters limited to the research branch; both have `workflow_dispatch`. No run was dispatched. Latest main push/schedule run inventory contained no model-proof workflow run; research-branch HEAD has no push/schedule run returned for its current SHA.

## Shadow ledger and source
- `data/shadow/latest_run.json` Git blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Latest recorded run: 2026-12-20T20:18:54Z; latest trading date 2026-12-18; forecast engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; source rights label `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`; raw_market_data_persisted=false.
- `data/shadow/shadow_predictions.jsonl` Git blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`. Parsed line count 350: 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT. Latest event timestamp 2026-12-20T12:23:02.691089Z. This is a structural inventory, not a fresh independent ledger-hash audit.
- Latest run reports ledger audit VALID with 0 errors, but no new run/ledger audit was executed in this turn. Matured eligible challenger count remains previously recorded as 0/48; directional accuracy is NOT CALCULABLE, not 0%.
- TejHQ status endpoint retrieval was attempted and failed in the web retrieval route. No trading date or absence of corporate actions was inferred. Sunday 2026-12-27 is not an NSE/BSE session; no opening-gap accuracy was calculated. No trigger was changed.
- Current TejHQ terms page says data is personal/research use and exchange redistribution rights must be checked independently; latest terms date shown is 2026-11-26: https://tejhq.dev/data-terms. The free/keyless endpoint documentation distinguishes free keyless OHLCV/snapshot/actions from endpoints requiring a free key or paid tier: https://tejhq.dev/docs. No key was requested or used.

## Candidate diagnostic percentages — not accepted accuracy
Descriptive audit-record-weighted means from stored candidate_validation_v3 GATE_AUDIT records: 1-session 49.7%; 5-session 49.6%; 21-session 47.7%; 60-session 47.0%; 126-session 52.0%; 252-session 40.0%. These are NOT unique-cohort pooled accuracies: audit records overlap and are not independent; their summed OOS counts are 9,600 / 1,920 / 600 / 400 / 400 / 180 respectively. Source provenance is marked USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED. All 21/60/126/252 horizon audit records are LOW_POWER_NOT_PROVEN. No date-cluster bootstrap, Holm correction, or independent recomputation is attached to these percentages. They cannot support predictive superiority or trading use.

## Acceptance matrix
- PASS: exact deployed forecast-engine commit identity; read-only main/research branch identities; logbook and prior addenda present; prior stored structural ledger status is VALID (carried forward, not rerun).
- FAIL: latest recovery workflow 51987919999, stale production SHA assertion plus API route-contract failure.
- BLOCKED: TejHQ current status/action feed; no fresh source date or settlement; no new shadow run; rights remain PERSONAL_USE_ONLY / EXCHANGE_RIGHTS_UNCONFIRMED.
- NOT TESTED: historical tournament execution on current data; monthly scenario matrix; untouched holdout; independent metric recomputation; opening-gap scoring; full portfolio economics; date-cluster bootstrap and Holm family; external human review.
- NOT PROVEN: predictive superiority and all prospective medium/long-horizon outcomes.

## Required next actions
1. In a separate approved research patch, reconcile the smoke-test expected SHA with the current deployed app identity and separately resolve the API route-contract mismatch. Do not weaken assertions or merge/deploy without explicit approval.
2. Verify source status and action-feed completeness on the next run; only trigger one shadow run if source trading_date is newer than latest recorded date.
3. Run the independent shadow-ledger audit after any ledger update; do not rewrite forecast events.
4. Historical tournament remains conditional on existing rights gates. Keep raw files ephemeral and delete before artifact upload.
5. Compute SHA-256 for full ledger, latest_run and logbook artifacts in an approved ephemeral runner; Git blob SHA is not SHA-256.
6. Complete scenario coverage and untouched forward evaluation only where data rights and timestamps are verified.

## Residual risks
- Exchange-level reuse rights remain unconfirmed.
- Current source/API status and action completeness are unavailable.
- Candidate diagnostic provenance is not independently authenticated; overlapping audit records invalidate naive pooling.
- Main production smoke route contract is inconsistent with deployed main application; recovery CI remains red.
- External human review has not been performed.
