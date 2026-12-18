# 2026-12-18 18:43 IST — current-head acceptance and source-rights review

## Repository / PR state
- Repository: https://github.com/visvin02-tech/Market-Intel
- PR #155: OPEN / UNMERGED. Exact head at this review: `52697c27458a1ec9c098b910dbd91880ecb7ff2a`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- PR head workflow checks completed SUCCESS: three-barrier recovery 50292663768; model-proof framework tests 50292663828; public-source India model tournament workflow 50292663867; live production acceptance smoke 50292663795; isolated forecast service smoke 50292663870; IPO tests and contract smokes 50292663799 / 50292663888.
- Model-proof job 155126607535: compile succeeded; 21/21 deterministic evaluator tests passed in 2.29 seconds. This validates evaluator mechanics only, not predictive superiority.
- Three-barrier run 50292663768: all three barriers and final aggregator SUCCESS. Diagnostic artifact 17224543309, ZIP SHA-256 `2067652438c3aaec673a162ed4f7ed91471413555206c58c145d493b2ba6443d`; barrier artifacts 17224848926 SHA-256 `a2928d35573ff204753dad440bd234f8c68cf9487301fc4f464145e66b035a7a` and 17225595010 SHA-256 `9e0db6984e1fdfd634f361906783320625194054509625af750592d71d058ba9`.
- Live production acceptance smoke 50292663795/job 155126774981: PASS against expected application SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`; health/read-only routes returned HTTP 200; unauthenticated admin and historical decision routes returned HTTP 401; insufficient-history route returned expected HTTP 422. It explicitly reported `NOT_PRODUCTION_READY_ALLOWED` and `NO_TRADE`; this is route/auth contract smoke, not production-readiness acceptance.
- Forecast service smoke 50292663870/job 155126928154: PASS; /health 200, OpenAPI routes present, /decision returned HTTP 409 `MODEL_DECISION_GATE_DISABLED`; live_market_data=false and broker_execution=false. The 409 is an intentional fail-closed state, not a failed test.
- Research endpoint Render service `srv-dcidcj7lot8c73adfa8g` remains Free / LIVE at deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`; public ingress still `0.0.0.0/0`, so security exposure review remains open. Forecast service `srv-dcai65p7lnhs73bkr7ng` LIVE at `dep-dce26ogn74is738pe56g`, exact engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Main app `srv-dc7rcbvlk1mc73fk1j1g` LIVE at `dep-dcfrpi6gekts73e5vq40`, SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- No deployment, merge, configuration mutation, secret read, network change, spend or trade.

## Public-source workflow: safety gate correctly blocked collection
- Workflow 50292663867/job 155126696390 completed SUCCESS because its rights check and test steps passed; the actual external EOD/holdout collection step was SKIPPED.
- Downloaded artifact 17224824276 and verified local ZIP SHA-256 `ee3ac4c12f140be2011578071a331a80cdff2c735327afb7a95bd8af0b8d3c5b`, matching GitHub digest. Archive contains only `data_rights_gate.json` and `research_environment.txt`; gate JSON says `BLOCKED_DATA_RIGHTS_REVIEW` because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED` is false/unset. No market data was collected.
- This is correct compliance behaviour under the user's deferred NSE authorization. Do not retry collection or request authorization. Workflow success is not a data-ingestion or historical-validation pass.

## Prospective shadow / TejHQ freshness
- Research branch `data/shadow/latest_run.json` remains `latest_trading_date=2026-12-16`, 60 forecasts, 160 gate audits, zero settlements, 220 ledger events; prior audit says VALID with no hash errors. `data/shadow/trigger.txt` remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. No duplicate trigger.
- Fresh web search and direct open attempted for https://api.tejhq.dev/v1/status on 2026-12-18; search returned no indexed status record and direct open returned inaccessible. No current trading_date established. No trigger changed, no forecast appended, and no settlement attempted. Corporate-action absence is not inferred.
- TejHQ docs now explicitly show keyless free OHLCV/snapshot/actions/status; adjusted-price and delivery endpoints require a free key, while index membership/universe/metrics endpoints are Retail/Pro. No key was requested or used. Source terms updated 2026-11-26 continue to restrict the data to personal use, prohibit raw redistribution, and state TejHQ holds no NSE/BSE/NSE Indices licence: https://tejhq.dev/data-terms. API docs: https://tejhq.dev/docs. HuggingFace parquet history is delayed to end of month before last. These facts do not resolve exchange-level rights.
- RBI Weekly Statistical Supplement handbook published 2026-10-08 confirms DBIE historical time series and WSS frequencies, but this review did not establish an open data licence/release-timestamp contract sufficient for PIT modelling. RBI macro features remain NOT ADDED / NOT TESTED: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24095.

## Model-proof evidence interpretation
- Historical tournament run 50265988758 and derived-only artifact 17213228044 remain the only full historical tournament evidence. ZIP SHA-256 `d6193cb66dc571a54ed1beaf90eac2c122bb00dc593e6a1d7befa104c8e81278`. Its independent recomputation proves mechanical reproducibility, not accuracy.
- The existing ledger's 252-session candidate_validation_v3 record is explicitly `LOW_POWER_NOT_PROVEN`: only 10 OOS forecasts across two folds, AUC 0.04, Brier 0.3791 vs baseline 0.2788, balanced accuracy 0.10; validation decision FAIL_OR_INCONCLUSIVE; data provenance labelled USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED. It is diagnostic, not confirmatory.
- Current deployed engine SHA remains `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; do not treat research branch code as deployed.
- Statistical superiority remains NOT PROVEN; candidate class-weight ablation, prior correction and chronological calibration remain NOT TESTED. 2022+ inspected holdout cannot be called untouched. 126/252 prospective outcomes have not matured.

## Acceptance delta
- Current-head model-proof deterministic tests: PASS (21/21).
- Current-head CI/three-barrier/route contract checks: PASS for the specific contracts above.
- Public-source rights gate: PASS; external collection SKIPPED / BLOCKED by deferred authorization.
- Historical tournament execution and mechanical audit: PASS; predictive superiority NOT PROVEN.
- Prospective ledger integrity: previously PASS; source freshness after 2026-12-16 BLOCKED; zero settlements.
- Authenticated end-to-end ingestion: NOT VERIFIED; endpoint public ingress security review OPEN.
- PIT sector/index data and full portfolio economics: NOT TESTED.
- External human review: NOT PERFORMED.
- All work PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0; no merge/deploy/trade; NO_TRADE.

Next action: continue bounded research-only statistical ablations without touching deployed engine or the inspected holdout; recheck TejHQ status on next hourly pass; do not trigger collection while rights approval is deferred. Long-horizon outcomes remain BLOCKED / NOT PROVEN through the deadline unless they actually mature.
