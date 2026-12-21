# 2026-12-18 20:39 IST — scheduled completion-programme evidence review

## Current PR and exact-head CI
- PR #155 remains OPEN, UNMERGED, mergeable. Research branch `research/model-proof-framework-2026-12-16`; exact head `66a76ffd5009cf5febded2adaaeb9870e3090c09`; base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Queried workflow runs for the exact PR head. All seven completed successfully: model-proof framework tests 50313334732; IPO pre-listing live route smoke 50313335190; live production acceptance smoke 50313334870; public-source India market model tournament 50313334822; isolated forecast service smoke 50313334817; IPO Intelligence V2 tests 50313335290; three-barrier recovery 50313334722.
- These establish CI and route contracts only, not predictive accuracy or economic profitability.

## Public-source tournament workflow 50313334822
- Job 155197250361 completed SUCCESS. Targeted tests and environment capture passed.
- The step "Check source-rights approval before any external collection" passed; the actual "Collect official EOD and evaluate strict 2025-2026 holdout" step was SKIPPED because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`.
- Evidence artifact 17234776427, 816 bytes, SHA-256 `a634ba9f5de300fac519caa7103a23d074711ada97ba7677cbfeaf88285fc9b5`. This is gate/status evidence, not new market observations or a holdout scorecard.
- Do not describe this workflow as a completed historical data tournament. No restricted or chargeable source was accessed.

## Prospective shadow freshness
- Branch `data/shadow/latest_run.json` remains dated 2026-12-16; 60 forecasts, 160 gate audits, 0 settlements, 220 ledger events; last recorded ledger status VALID with no hash errors. Source rights marker PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED. Exact deployed engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- TejHQ status endpoint lookup was attempted through current public web retrieval: https://api.tejhq.dev/v1/status; it returned inaccessible/internal error. No newer source trading_date was established. No trigger, forecast, settlement or inference about corporate-action absence was made. Retry next run.
- Current TejHQ docs state keyless access for raw OHLCV/snapshot/actions and status, but adjusted-price endpoint requires a free API key. No credential requested or acquired. Parquet history runs only through end of month before last. This matters for the current shadow route: raw-price settlement remains blocked where adjusted total return/action verification is unavailable.

## Fresh source and rights review
- TejHQ terms page revision 2026-11-26: https://tejhq.dev/data-terms. Personal private research/backtesting/paper shadow permitted; raw data redistribution prohibited; TejHQ states it has no NSE/BSE/NSE Indices licence and cannot grant exchange rights. All results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Current API docs: https://tejhq.dev/docs; OpenAPI surface lists keyless OHLCV, snapshot and actions; adjusted history requires free key per https://tejhq.dev/keys. Free key terms say 1,000 calls/day and 300/min, but this programme did not request a key.
- Hugging Face dataset README: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md; dataset trails API by more than a month and adjusted prices require free key. No raw data downloaded in this run.
- No RBI/OGD/FRED source was admitted: licence plus point-in-time release timestamp contract remains unverified for an appropriate Indian equity feature set.

## Acceptance and next actions
- Current-head CI: PASS (seven workflows listed above).
- Public-source data-collection rights gate: PASS as a fail-closed gate; actual EOD holdout collection: SKIPPED/BLOCKED, NOT TESTED.
- Historical tournament run 41: prior exploratory evidence only; its independent computational audit was mechanical reproducibility, not external human review or accuracy certification.
- Statistical superiority: NOT PROVEN. Existing historical result remains adverse vs simple baselines at shorter horizons and underpowered at longer horizons. Controlled balanced/unweighted/prior-corrected logistic ablation and chronological calibration have not been evidenced as executed.
- Prospective ledger integrity: prior PASS; fresh source date, new forecast and settlements BLOCKED. Long-horizon outcomes NOT MATURED.
- Sector/index tests and full portfolio economics: NOT TESTED. External human review: NOT PERFORMED.
- Next: implement/run bounded development-only class-weight ablation, prior correction and chronological out-of-fold calibration without accessing the inspected holdout for selection; independently recompute paired metrics. Continue fail-closed shadow source checks. Keep $0 spend, no merge/deploy, no authorization request, no broker/IPO execution; every decision NO_TRADE.
