# MarketIntel MODEL-PROOF surveillance — 22 December 2026, 19:46 IST

## Repository, PR and deployment state
- Main HEAD observed from the latest repository commit: `ca32c59375496cc54d3a5af333e912b448b0faaf` (documentation-only surveillance append).
- PR #155 is CLOSED/MERGED at `731d98fdc8abfc8931c1b5adb33c666826143126`. This integrates the framework, not predictive acceptance.
- PR #170 remains OPEN/DRAFT at exact head `67012dc59d8abbbf64ce32714352b40afc6fcb54`. Its two-file change adds `main` to the historical and prospective-shadow push filters. Current main workflow files still name only `research/model-proof-framework-2026-12-16`; the branch activation patch is not merged. PR #170 head checks observed: IPO route smoke PASS, forecast service smoke PASS, three-barrier recovery PASS, production acceptance FAIL (run IDs below).
- PR #171 remains OPEN/DRAFT at exact head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. It proposes a test-only correction for the stale release-SHA assertion; it is not merged. Its earlier exact-head checks include three-barrier recovery PASS, forecast smoke PASS and IPO smoke PASS, while production acceptance failed on stale expected release identity. No merge/deployment was performed.
- Render forecast engine was freshly inspected: deploy `dep-dce26ogn74is738pe56g`, LIVE at exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No secrets or environment values read.

## Fresh three-barrier run and root-cause correction
- Main recovery run #1054, workflow run ID `51055514533`, completed FAILURE. Barrier job conclusions are SUCCESS, but their internal test commands failed; the previous diagnosis of a pure artifact-handoff defect is incomplete and is corrected here.
- Barrier 1 job `157638206370`: `221 passed, 1 failed`; failing test `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. It asserts that live main-app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` appears literally in an expression that correctly selects a fixed SHA for pull requests and `${{ github.sha }}` for push/manual events. The assertion is stale, not a runtime product failure.
- Barrier 2 job `157638844796`: same `221 passed, 1 failed` assertion.
- Barrier 3 job `157639348165`: compile=0, import=0, tests=1, api=0; the same single stale assertion is the test failure. Its diagnostics artifact ID `17545616975`, ZIP SHA-256 `22b4d3576e43f4b54a4c0d080b487e85155eab4e407d7365089d7e902f901899`.
- Final consolidation job `157640073895` received b1=false, b2=false, b3=false and failed. This is consistent with the failed test outputs; no unchanged rerun was started.
- Evidence: https://github.com/visvin02-tech/Market-Intel/actions/runs/51055514533 ; PR #171: https://github.com/visvin02-tech/Market-Intel/pull/171

## Shadow, historical and source status
- Main `data/shadow/latest_run.json` still records latest source trading date `2026-12-18`, completion `2026-12-20T20:18:54.038604+00:00`, 10/10 symbols, 120 forecast events, 220 gate audits, 10 settlements, 350 events, zero new events, raw_market_data_persisted=false, trading_authorized=false, engine pin correct.
- Independent shadow audit: PASS_LEDGER_INTEGRITY; 350 events; zero errors; zero reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This verifies structure/hashes only, not predictive accuracy.
- Challenger scorecard: 48 predeclared comparisons; zero matured candidate outcomes and zero eligible forecasts; maturity coverage 0%; directional accuracy N/A (not 0%); confidence intervals and date-cluster bootstrap NOT TESTED. No accuracy or skill claim.
- Main shadow and historical workflows remain unable to auto-run on main until PR #170 is reconciled and approved. The workflow files were inspected; no main-branch shadow or historical run was present in the latest main-head workflow results.
- `data/shadow/trigger.txt` remains `initial-shadow-run-2026-12-16`. Direct keyless TejHQ status URL access was attempted again but remained inaccessible via the available retrieval route. Therefore the latest trading date and action feed are BLOCKED/NOT VERIFIED; no trigger, settlement or inference about corporate-action absence was made.
- Historical collection remains blocked by the existing closed rights gate; no rights flag was changed and no restricted/chargeable dataset was accessed. The TejHQ terms revision dated 2026-11-26 confirms personal research use and prohibits raw-data redistribution, while stating TejHQ has no NSE/BSE/NSE Indices licence. Exchange-level rights remain independently unconfirmed: https://tejhq.dev/data-terms

## Acceptance matrix
- PASS: PR #155 merged; exact deployed forecast-engine commit verified; 350-event shadow ledger structural/hash audit.
- FAIL: main three-barrier suite because of the stale hard-coded SHA assertion (221 passed / 1 failed in barriers 1 and 2; compile/import/API checks passed in barrier 3).
- BLOCKED: main-branch automatic shadow/historical workflow activation pending PR #170; TejHQ current date/action freshness; full historical data collection under the closed rights gate.
- NOT TESTED: top-50 symbol-by-month strict walk-forward scenarios (including Jan–Jun to July), complete paired baseline accuracy metrics, date-cluster bootstrap/Holm confirmatory family, verified sector/index/news/event strata, untouched confirmatory holdout and full portfolio economics.
- NOT PROVEN: predictive superiority; 126/252-session prospective outcomes; any 100% acceptance claim. Deployed API max horizon remains 60 sessions and the hard-coded test_size=80 fold-size defect for 21/60-session horizons remains a real issue; do not lower sample thresholds.
- External human review: NOT PERFORMED. Computational audit is not human certification.
- Constraints preserved: $0; PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; no credentials, additional NSE authorization, raw-bar persistence, rights bypass, merge, deployment, DB/secret/security change, live trade, broker order or IPO application. Every decision remains NO_TRADE.

## Next actions
1. Reconcile PR #171's exact-head checks and keep its change limited to the stale test contract; no merge or deployment without explicit approval.
2. Reconcile PR #170 against current main and verify exact-head CI before any merge consideration.
3. Retry TejHQ keyless status/action freshness on the next scheduled pass; update the trigger only after a newer trading date is positively verified, at most once for that date.
4. Keep all historical, scenario and long-horizon outcomes blocked/not proven until their evidence and rights gates pass.
