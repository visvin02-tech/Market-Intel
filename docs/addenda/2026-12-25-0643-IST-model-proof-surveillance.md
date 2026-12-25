# MarketIntel MODEL-PROOF surveillance — 2026-12-25 06:43 IST

## Current run evidence

- Main branch commit observed for this run: `a9646ee71dd2e990f917c11f3842b53e745fce79` (2026-12-24 23:17:08 UTC; 2026-12-25 04:47 IST). This is the base used for this documentation-only addendum.
- PR #155 is CLOSED/MERGED at merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #170 remains OPEN / DRAFT / UNMERGED at exact head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, branch `fix/model-proof-workflows-main-branch-2026-12-21`. It changes only the push-branch filters for the two model-proof workflows. Main workflow definitions inspected in this run still list only `research/model-proof-framework-2026-12-16` under push branches. Blob SHAs: shadow `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. No main-branch model-proof activation or schedule is present.
- PR #180 remains OPEN / DRAFT / UNMERGED at exact head `f896017cd07908c72d65212ac94428538fd7e341`. Exact-head production acceptance run `51450468491` PASS; three-barrier recovery run `51450468428` PASS with all three barrier jobs and final consolidation PASS; IPO pre-listing route smoke `51450468489` PASS. Forecast-service smoke `51450468333` was CANCELLED and is not counted as a pass.
- Main recovery run `51684913713` (run #1121, commit `a9646ee71dd2e990f917c11f3842b53e745fce79`) FAILED. Barrier 1 and Barrier 2 each ran 221 passing tests and one failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. Exact assertion expected the deployed main SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` to appear in the workflow expression, but the main workflow still contained the old PR-event SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. Barrier 3 output was false and final consolidation failed. PR #180 is the narrowly scoped workflow correction and its exact-head checks passed; it has not been merged. Do not rerun the unchanged main commit.
- PR #170 and PR #180 were not merged. No workflow dispatch, source trigger write, merge, deployment, secret read, DB change, rights change or investment execution was performed.

## Render deployment identities

- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: latest listed deploy `dep-dckcbg56e07s73fj0r9g`, LIVE at application SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: deploy `dep-dce26ogn74is738pe56g`, LIVE at pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- No Render secrets or environment values were read; no deploy or configuration change was made.

## Prospective shadow and scorecard

- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: source trading date `2026-12-18`; last recorded completion `2026-12-20T20:18:54Z`; 350 events = 120 forecasts, 220 gate audits, 10 settlements; 0 new events and 0 gate audits appended; 10/10 requested symbols loaded; exact engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; no raw market data persisted.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 350 events, zero hash errors, zero input-reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This verifies structural integrity only; predictive accuracy is not certified and external human review is NOT_PERFORMED.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared comparisons; 0 matured eligible candidate forecasts; directional accuracy, balanced accuracy, confidence intervals and bootstrap are null / NOT TESTED; maturity coverage 0%. No prospective accuracy percentage is calculable.
- A supplemental 252-session AXISBANK gate-audit record in the immutable ledger reports only 10 OOS forecasts across two folds, directional accuracy 11.1% (1/9 regime-scored calls), regime Brier 0.3457, return MAE 0.3487, RMSE 0.4408, R² -0.4179 and skill versus zero -0.3881. Its research power is LOW_POWER_NOT_PROVEN; the record says the deployed engine does not support the 252-session horizon. This is a small diagnostic, not an accepted forecast result, not prospective maturity and not independent recomputation.
- No matured forecast was settled in this run. No ledger update or independent ledger rerun was made because the source date and action feed could not be verified.

## Historical tournament and data rights

- Historical workflow run `50740896972` completed successfully as a workflow, but its job log confirms `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; external collection was explicitly skipped. The sole artifact is an 816-byte rights-gate/environment artifact, ID `17412341941`, SHA-256 `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`. It is not a historical scorecard or tournament result.
- Main workflow push filters still exclude `main`; PR #170 remains the unmerged activation change. No historical tournament was triggered in this run.
- TejHQ terms at https://tejhq.dev/data-terms show revision 2026-11-26. TejHQ states it has no NSE/BSE/NSE Indices licence; MIT covers code, not exchange data; personal-use research is distinct from product/business use; raw data cannot be redistributed. Exchange-level reuse rights remain unconfirmed. No paid endpoints, Aswin dataset, Yahoo automated scraping, restricted data or rights bypass used.
- TejHQ status endpoint https://api.tejhq.dev/v1/status was retried through public web retrieval and remained inaccessible. Current source trading date and action-feed completeness remain unverified. No trigger update or no-action inference was made.

## Opening-gap check and calendar

- NSE's official 2026 equity holiday calendar lists 25-Dec-2026 (Friday) as Christmas. No NSE/BSE opening or individual-stock opening gap exists to score today; opening-gap accuracy is NOT APPLICABLE for this holiday, not zero-percent accuracy. The next regular trading session is Monday 28-Dec-2026, after the weekend. Source: https://www.nseindia.in/resources/exchange-communication-holidays .
- No forecast was created, revised or scored against an opening observed after its creation.

## Acceptance disposition

- PASS: PR #180 exact-head read-only production acceptance; PR #180 exact-head three-barrier recovery and final consolidation; current Render deploy identity inspection; prior independent shadow-ledger structural audit.
- FAIL: main-branch recovery run `51684913713` due the stale PR-event SHA assertion; PR #180 correction remains unmerged.
- BLOCKED: main workflow activation pending PR #170; historical external data collection blocked by the unchanged rights gate; current TejHQ source date/action status unavailable.
- NOT TESTED: frozen top-50 historical tournament; January–June to July strict forward scenario and monthly expanding windows; per-symbol/month/regime coverage; date-cluster bootstrap/Holm inference; opening-gap scoring on this exchange holiday; full chronological portfolio economics; fresh independent recomputation of historical scorecards.
- NOT PROVEN: predictive superiority; prospective directional accuracy (zero matured eligible forecasts); 126/252-session prospective maturity. External human review NOT_PERFORMED.
- Existing API validation defect remains: hard-coded test size 80 yields too few test origins for 21/60-session horizons. Do not relax minimum sample requirements.
- Residual classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0 spend; no authorization request; no merge/deployment; every decision NO_TRADE.

## Evidence links

- PR #170: https://github.com/visvin02-tech/Market-Intel/pull/170
- PR #180: https://github.com/visvin02-tech/Market-Intel/pull/180
- PR #180 production acceptance: https://github.com/visvin02-tech/Market-Intel/actions/runs/51450468491
- PR #180 recovery: https://github.com/visvin02-tech/Market-Intel/actions/runs/51450468428
- Main recovery failure: https://github.com/visvin02-tech/Market-Intel/actions/runs/51684913713
- Historical rights-gated run: https://github.com/visvin02-tech/Market-Intel/actions/runs/50740896972
