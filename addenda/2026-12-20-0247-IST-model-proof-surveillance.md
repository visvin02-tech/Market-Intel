# 2026-12-20 02:47 IST — MarketIntel MODEL-PROOF surveillance

## Verified repository and CI
- PR #155 remains OPEN / UNMERGED: https://github.com/visvin02-tech/Market-Intel/pull/155
- Research branch: `research/model-proof-framework-2026-12-16`. The connected GitHub PR search confirms PR #155 and its open state. Exact current PR head SHA was not exposed by the available PR search result in this pass; do not reuse a prior head as current.
- Verified workflow-run set for commit `f6bf958c17d2c8106853f8a5a2e53ddc059bff4f`: seven completed-success runs: 50528309835, 50528309838, 50528309841, 50528309868, 50528309842, 50528309825, 50528309861. These are exact to that commit only; no claim that they validate a later branch head.
- Historical tournament run 50528309842 completed successfully at workflow level, but actual data collection/holdout was skipped by the fail-closed rights gate. It is not a predictive scorecard.

## Shadow freshness and integrity
- Repository `data/shadow/latest_run.json` fetched from the research branch; blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
- It records completed_at_utc 2026-12-16T15:12:55.178067+00:00, latest_trading_date 2026-12-16, 60 forecasts, 160 gate audits, 220 events, zero settlements, ledger status VALID, zero errors, and raw_market_data_persisted=false.
- Source label: TejHQ keyless EOD API; rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED; engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model code hash `ee4264a1408e5ae48f538e8806bc786e3817bd78ff6e6ace808ef1c4a91315f7`.
- Current direct status request `https://api.tejhq.dev/v1/status` was inaccessible through the available web retrieval route. No newer source trading date or action state is claimed; no trigger and no settlement were created.
- Independent audit script `scripts/independent_shadow_ledger_audit.py` was inspected. It recomputes event hashes and append-only relationships without importing the shadow validator/forecast engine. It explicitly reports predictive accuracy NOT CERTIFIED and external human review NOT PERFORMED. This is computational integrity evidence, not a forecast-performance audit.
- The raw ledger was not downloaded or altered in this pass.

## Render deployment pins (fresh connected Render inspection)
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: LIVE deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`, Singapore Free plan; public ingress allowlist 0.0.0.0/0.
- Forecast engine `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, Singapore Free plan; public ingress allowlist 0.0.0.0/0.
- Main application `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deploy `dep-dcfrpi6gekts73e5vq40`, commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, Oregon Free plan; public ingress allowlist 0.0.0.0/0.
- No secrets or environment values were read. No deploy, service setting, network, database or billing change was made.

## Current source evidence and rights
- TejHQ terms page, updated 2026-11-26: https://tejhq.dev/data-terms . It states TejHQ has no NSE/BSE/NSE Indices licence or written clarification; personal research/backtesting/paper trading is free; raw data publication/redistribution is not permitted; exchange terms apply independently.
- Dataset README: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md . It describes adjusted price, action, symbol-history and liquidity-universe trees, but the public dataset trails by more than a month. README distinguishes the MIT pipeline code from exchange-derived data; adjusted API endpoints require a free key, whereas historical dataset files are public. No key was requested and no dataset bytes were downloaded.
- Latest dataset tree listing: https://huggingface.co/datasets/tejhq/indian-markets/tree/main/prices_adjusted . This is public metadata, not independent confirmation of exchange reuse rights.
- Data remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw bars/parquet were persisted or redistributed.

## Acceptance matrix
- Bounded engineering CI on commit f6bf958c17d2c8106853f8a5a2e53ddc059bff4f: PASS (7/7).
- Exact current PR-head CI: NOT VERIFIED in this pass (head SHA not exposed by available PR search).
- Historical adjusted-price tournament / untouched holdout: BLOCKED; run 50528309842 skipped collection under the rights gate. No scorecard accepted.
- Statistical predictive superiority: NOT PROVEN.
- Shadow ledger integrity: PASS as recorded in latest_run.json; predictive accuracy not certified.
- Shadow freshness: BLOCKED; latest recorded source date remains 2026-12-16 and current status endpoint inaccessible.
- Portfolio economics: NOT TESTED.
- Sector/index validation: NOT TESTED.
- 126/252-session prospective outcomes: NOT MATURED.
- External human review: NOT PERFORMED.
- Deployed forecast engine remains pinned to 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; current API max horizon 60 and the test_size=80 defect remains a separate research patch, not deployed.

## Safe operations and next actions
- No merge, deployment, credential request/access, rights-gate change, raw-data download, database mutation, paid resource, live trade, broker order or IPO application.
- Next: obtain a direct current PR head and exact-head workflow state; retry TejHQ status/action feed on next hourly pass; keep one trigger per verified new trading date; only settle fully matured non-action-window forecasts with complete evidence; keep historical tournament blocked until permitted data route and rights conditions are actually met; independently recompute any future derived scorecard without importing model_proof.py or forecast engine.
- Every decision remains NO_TRADE.
