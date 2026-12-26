# MarketIntel MODEL-PROOF hourly addendum — 2026-12-26 15:49 IST

Repository: https://github.com/visvin02-tech/Market-Intel
Main HEAD observed: 684ef6fe67e1504fa4fb27588bd8c023588c39da (commit timestamp 2026-12-26 08:11:21Z; logbook-only commit).
PR #155: MERGED 2026-12-21 at 731d98fdc8abfc8931c1b5adb33c666826143126; this is historical repository state, not an action in this run. PR #185 OPEN/DRAFT at 75d7c83939fbc8fd7b374d6a4dc289b518faaf65. PR #180 OPEN/DRAFT at f896017cd07908c72d65212ac94428538fd7e341. No PR action taken.
Render forecast service: srv-dcai65p7lnhs73bkr7ng; latest deployment dep-dce26ogn74is738pe56g LIVE, exact commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636, finished 2026-12-11 16:24:32Z. Read-only service/deployment inspection only.
Latest main recovery workflow: run 51920033589, head 684ef6fe67e1504fa4fb27588bd8c023588c39da, completed 2026-12-26 08:14:02Z, FAILURE. Jobs 160524868519, 160525170991 and 160525374523 report success. Aggregator job 160525700356 failed. Its logs explicitly set b1="false", b2="false", b3="false" despite the three successful job conclusions, then exit 1. Root cause is output propagation / aggregator input wiring or its producer output names/conditions; not yet proven to be successful underlying validation tests because job step outputs/artifacts still require inspection. No blind rerun.
Latest post-test health monitor: run 51933485018, completed success at 2026-12-26 10:17:30Z. This is a health-monitor workflow, not predictive model validation.
Shadow metadata: latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; completed 2026-12-20 20:18:54Z; latest trading date 2026-12-18; forecast engine commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; 350 events (120 forecasts, 220 gate audits, 10 settlements), stored ledger audit status VALID, 0 new events and 0 gate audits in that recorded run. This is stale carried-forward metadata, not a fresh audit.
Challenger scorecard blob SHA 579bdfa624cecb070b95f1cb8b6fd1e4b2af4263; status NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS; 0 eligible matured forecasts, 0 date clusters, directional accuracy and confidence intervals null, bootstrap NOT_TESTED. No accuracy percentage is calculable; do not call this 0% accuracy.
TejHQ status URL https://api.tejhq.dev/v1/status was inaccessible on this run. No trading_date inference, action-feed inference or trigger update was made. Current public terms at https://tejhq.dev/data-terms updated 2026-11-26: personal use only; TejHQ says it has no NSE/BSE/NSE Indices licence; data is not covered by MIT code licence; raw redistribution prohibited. Keep PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
Market calendar: NSE 2026 holiday list shows 25 Dec Christmas; 26 Dec Saturday and 27 Dec Sunday; public current reporting says next regular session 28 Dec. Opening-gap test therefore NOT TESTED today; no opening values inferred.
SHA-256: no raw market files were downloaded or retained. Git blob SHAs above are Git object identifiers, not SHA-256. No data-file SHA-256 independently computed in this run.

## Acceptance status
- PASS: read-only PR metadata; Render live deployment identity; three recovery barrier job conclusions; latest post-test health monitor conclusion; source terms reviewed.
- FAIL: recovery aggregator 51920033589 (all three barrier booleans received as false).
- BLOCKED: fresh TejHQ source status; fresh shadow trigger/settlement; historical tournament execution and rights-gated data revision verification.
- NOT TESTED: scenario/monthly walk-forward matrix, opening-gap accuracy, independent metric recomputation, full costed portfolio simulation, full historical tournament, SHA-256 data artifact manifest.
- NOT PROVEN: predictive superiority and 126/252-session prospective maturity.
- External human review: NOT PERFORMED.
- Trading: unauthorized; every decision NO_TRADE.

## Next actions
1. Inspect the three barrier job logs/artifacts and the workflow YAML output names/needs context. Fix only in an isolated branch; preserve strict failure behavior; run exact-head bounded CI. Do not weaken tests.
2. Retry TejHQ status next scheduled run; trigger at most once only if a newer source trading_date is verified against latest_run.json.
3. Run the shadow ledger audit only after a ledger update; never rewrite frozen predictions or score unverified corporate-action windows.
4. Historical tournament remains personal research only and blocked until exact dataset revision, permitted rights gate and supported dispatch are verified. Do not persist raw parquet.
5. Keep scenario cells unsupported by reliable sector/news/event labels as NOT TESTED.
6. Keep all deployment/merge/DB/security changes out of scope without explicit approval.

Residual risk: current source freshness is unknown; latest recorded shadow date is 18 Dec; historical metrics and scenario coverage are not independently accepted; successful CI job conclusions alone do not establish test validity or predictive skill.
