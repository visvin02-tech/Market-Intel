# MarketIntel MODEL-PROOF hourly audit — 2026-12-26 05:44 IST

**Scope and safety:** read-only inspection plus append-only documentation. $0 spend; no credentials or NSE authorization requested; no restricted/chargeable source access; no raw market bars persisted; no trigger, data, secret, database, security, merge, deployment, trade, order or IPO application changed. Every decision remains NO_TRADE. All market-data-derived evidence remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Repository and pull requests

- Main branch exact HEAD before this documentation append: `7065843dc46521d1019bff0e3fc38f91b7aaafde`.
- PR #155 is **CLOSED / MERGED**, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; its merged head is `68a65bb20c65750968db17ce7167c6ce9492a539`. This is an observed repository state, not a merge performed in this run.
- PR #171 remains **OPEN / DRAFT**, exact head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Its previously recorded exact-head checks include three-barrier recovery, isolated forecast smoke and IPO route smoke PASS; production acceptance smoke FAIL. No merge or deployment.
- Main workflows `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml` were fetched at main HEAD. Their push branch filters still name only `research/model-proof-framework-2026-12-16`; main-branch push activation is absent. Workflow blob SHAs: shadow `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.

## Recovery workflow diagnosis

- Main recovery run `51863319736`, head `7065843dc46521d1019bff0e3fc38f91b7aaafde`, completed FAIL.
- Barrier jobs 1 and 2 each ran 221 tests with 1 failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. The assertion requires the logged deployed application SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` to appear literally in the event-aware `EXPECTED_APP_SHA` expression, which instead pins `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` for PR events and uses `github.sha` for push/manual events.
- Barrier 3: compile=0, import=0, tests=1, API contract=0. Its full test suite also failed on the same stale SHA assertion. Therefore the three barrier jobs are job-level SUCCESS but their internal `passed` outputs are all false. Final aggregator job `160344035229` correctly failed after reading b1=false, b2=false, b3=false. This is not a failure of the aggregation logic.
- Barrier 1 job `160343142711`; barrier 2 `160343484429`; barrier 3 `160343797906`; final status job `160344035229`.
- Barrier 3 artifact `17879380413`, SHA-256 `46b2a8b9efda4e309e880261ed2991e9be9cf4200637e412e0cf7f745da22373`. No artifact from barriers 1/2. The failed run was not rerun unchanged.
- Exact run: https://github.com/visvin02-tech/Market-Intel/actions/runs/51863319736

## Shadow ledger and accuracy

- Main `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: status RECORDED; completed `2026-12-20T20:18:54.038604Z`; latest source trading date `2026-12-18`; 10/10 symbols; 120 forecasts, 220 gate audits, 10 settlements, 350 events; zero new events; raw_market_data_persisted=false; trading_authorized=false; deployed engine pin `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Ledger blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`. Existing independent audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, zero errors, zero input reconstruction mismatches; ledger content SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This checks event integrity, not predictive accuracy or human acceptance.
- Recomputed the 10 already-recorded 1-session settlement outcomes against their frozen diagnostic probabilities using a fixed 0.50 threshold: **6/10 = 60.0% directional accuracy**. Actual up outcomes 4, down outcomes 6. Confusion matrix (actual down/up rows; predicted down/up columns): [[3,3],[1,3]]. Balanced accuracy 62.5%; up precision 50.0%, up recall 75.0%; down precision 75.0%, down recall 50.0%; MCC 0.25; Brier 0.248866; log loss 0.690881; ROC-AUC 0.50. The always-down majority baseline is also 6/10 = 60.0%; observed raw accuracy therefore shows no improvement over that naive baseline. All ten forecasts share one origin/target date cluster, so a date-cluster bootstrap interval is not estimable from this sample. This is PRELIMINARY / LOW POWER, not proof. It is the existing diagnostic shadow series, not the challenger acceptance scorecard.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared comparisons; zero matured candidate forecasts and zero unique candidate origins; candidate directional accuracy N/A, not 0%; bootstrap/CI NOT TESTED; maturity coverage 0%. No candidate predictive-accuracy claim.
- The ledger contains 220 gate audits, including 21/60-session engine input rejections for insufficient fold observations/classes and 126/252-session NOT_SUPPORTED_BY_DEPLOYED_ENGINE records. Existing deployed API test_size=80 defect remains; do not lower minimum samples.
- No new settlement or ledger append occurred in this run.

## Data rights and source freshness

- Direct `https://api.tejhq.dev/v1/status` retrieval failed in this run (web retrieval returned Internal Error). No current source trading date or action-feed state was verified; latest repository date remains 2026-12-18. No trigger update, shadow run or settlement. Do not infer no corporate action.
- Current TejHQ terms page `https://tejhq.dev/data-terms` reports revision 2026-11-26. It states TejHQ has no NSE/BSE/NSE Indices licence; MIT applies to code, not market data; personal research use is distinguished from commercial/multi-user use; raw data redistribution is prohibited. Exchange-level reuse rights remain unconfirmed. Free adjusted-price access requires a free API key; no key was requested or used. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://tejhq.dev/keys ; https://huggingface.co/datasets/tejhq/indian-markets
- Historical tournament remains BLOCKED by the existing `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false` gate documented in prior evidence. No rights flag was changed. No historical workflow was dispatched.

## Render live deployment inventory

- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, deploy `dep-dckcbg56e07s73fj0r9g`.
- Forecast engine `srv-dcai65p7lnhs73bkr7ng`: LIVE commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Research endpoint `srv-dcidcj7lot8c73adfa8g`: LIVE commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.
- No secrets or environment values read; no deployment triggered.

## Acceptance status

- PASS: existing shadow ledger structural audit (carried forward); current Render deployment identities inspected; exact deployed forecast-engine SHA pinned.
- FAIL: main three-barrier recovery run due the stale literal SHA assertion (221 passed / 1 failed in each of barriers 1 and 2; barrier 3 test suite failed on the same assertion).
- BLOCKED: TejHQ current status/action freshness; historical tournament behind the existing rights gate; main branch activation of the two research workflows.
- NOT TESTED: current-session opening-gap validation (no verified current source prices or pre-open frozen opening-gap forecast set); top-50 per-symbol/month/regime scenario matrix; full paired baselines and date-cluster/Holm inference; complete portfolio economics; unsupported sector/index/event strata.
- NOT PROVEN: candidate predictive superiority; 126/252-session prospective outcomes; external human review (NOT PERFORMED).
- Next actions: fix the stale SHA test only on a research branch using the event-aware expression already present, then require fresh exact-head tests; keep main workflow activation changes isolated and unmerged absent approval; retry keyless TejHQ status/action checks; keep historical rights gate closed; preserve all long horizons as BLOCKED/NOT PROVEN.

**Status:** No merge, deployment, spend, authorization request, rights bypass, live execution, or change to NO_TRADE.
