# MarketIntel MODEL-PROOF hourly audit — 2026-12-27 06:43 IST

## Scope and controls
- Repository: https://github.com/visvin02-tech/Market-Intel
- Observed main HEAD: d43f564f83e8c1f16accf18c87cd0df0ac1d5595 (2026-12-27T00:15:25Z).
- PR #155 is merged at 731d98fdc8abfc8931c1b5adb33c666826143126.
- PR #170 remains open/draft at head 67012dc59d8abbbf64ce32714352b40afc6fcb54; its base is stale relative to main. A replacement draft PR #187 was opened from current main for the same workflow trigger correction.
- Forecast engine Render service srv-dcai65p7lnhs73bkr7ng: deploy dep-dce26ogn74is738pe56g LIVE at 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Main application Render service srv-dc7rcbvlk1mc73fk1j1g: deploy dep-dckcbg56e07s73fj0r9g LIVE at 934af443d0e3ccb8f1d91471351f53c76b9bcfa5.
- No secret or environment values were read. No deploy, merge, DB change, spending, authorization request, trigger edit, raw-data publication or execution.

## Recovery CI
- Latest inspected main-push recovery run: https://github.com/visvin02-tech/Market-Intel/actions/runs/52030170452 (run number 1203; started 2026-12-27T00:17:34Z).
- Barrier 1 PASS; Barrier 2 PASS; Barrier 3 job itself is reported completed, but its test command returned exit 1; final aggregator FAIL.
- Artifact: https://github.com/visvin02-tech/Market-Intel/actions/runs/52030170452/artifacts/17943314581
- Artifact SHA-256: c2022d1595daa70f02de6a5e0f40fd0e3778730645b03b95690cae04c3f356c3.
- Extracted test log: 221 passed, 1 failed. Exact failure: tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes. The test extracts the last deployed app SHA from the logbook (934af443d0e3ccb8f1d91471351f53c76b9bcfa5) and asserts that it appears in the PR branch's EXPECTED_APP_SHA expression; workflow still contains stale 8cb3cd113dd94df99a8ac8cf12649f8c6135974d.
- Root cause is confirmed as stale PR smoke SHA, not compilation, imports or API contract.
- A one-line CI-only correction was committed to draft PR #186: https://github.com/visvin02-tech/Market-Intel/pull/186. Branch fix/production-smoke-sha-934af443-2026-12-27; head da232c342f72bdd32cafc7d2782e27ca191b9664. PR smoke/recovery checks were still IN_PROGRESS at observation. No merge.
- PR #186 changes only the expected live app SHA for pull_request events; push events still use github.sha.

## Workflow trigger correction
- Current main copies of model-shadow-validation.yml and model-proof-historical-tournament.yml still list only research/model-proof-framework-2026-12-16 under push.branches. Therefore main pushes to trigger.txt do not trigger shadow validation.
- Existing PR #170 remains draft and based on older main. A replacement draft PR #187 was created from current main: https://github.com/visvin02-tech/Market-Intel/pull/187; branch fix/model-proof-main-workflow-triggers-2026-12-27; head 0c05dc78559a98a9f754cbdd6abb116d4c1069cf. It adds main to both push branch filters and preserves paths, dispatch, engine pin and rights controls. No merge or dispatch.

## Shadow and predictive evidence
- data/shadow/latest_run.json timestamp: 2026-12-20T20:18:54.038604Z; latest recorded trading date 2026-12-18.
- Inventory: 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 settlements; 10 symbols loaded/requested.
- Stored ledger audit: VALID, zero errors; stored independent audit ledger SHA-256 c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f; predictive accuracy explicitly NOT_CERTIFIED_BY_THIS_AUDIT.
- Challenger scorecard: candidate forecasts with matured settlements = 0; maturity coverage = 0%; directional accuracy and confidence intervals NOT TESTED; acceptance NOT_PROVEN_NO_PREDECLARED_POWER_PLAN. This is not a measured 0% accuracy.
- TejHQ status endpoint direct lookup was unavailable through the current web retrieval route (Internal Error). Latest source date cannot be refreshed; no new trigger, settlement or action inference. The public data terms page is current as of 2026-11-26 and continues to state personal/research use while exchange reuse rights remain unconfirmed: https://tejhq.dev/data-terms.
- Sunday opening-gap check: NOT TESTED; no current opening session. No price or gap was inferred.
- Historical tournament and full monthly scenario matrix: NOT TESTED. 21/60-session deployed API validation fold-size defect remains; do not lower minimum sample criteria. Long-horizon prospective outcomes remain NOT PROVEN.
- External human review: NOT PERFORMED.

## Status and next actions
- PASS: repository state, workflow files, logbook, Render deploy SHAs, stored shadow metadata and audit artifact inspected.
- PASS: recovery failure root cause extracted from latest artifact.
- BLOCKED: CI repair awaits PR #186 checks/review; main workflow trigger correction awaits PR #187 review.
- BLOCKED: TejHQ latest trading date/action feed could not be verified in this run.
- NOT TESTED: fresh ledger recomputation, historical tournament, scenario-by-symbol/horizon matrix, date-cluster bootstrap/Holm, opening-gap scoring, full portfolio simulation and external human review.
- Next: await PR #186 checks; inspect resulting test evidence before any merge decision; review PR #187 checks; retry status and audit only after a verifiable source date. All outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend; no credentials, rights bypass, merge, deploy or live execution; every decision NO_TRADE.
