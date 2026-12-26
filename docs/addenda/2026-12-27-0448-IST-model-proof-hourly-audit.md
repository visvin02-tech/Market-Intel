# 2026-12-27 04:48 IST — hourly model-proof audit

## Repository and workflow identity
- Repository: `visvin02-tech/Market-Intel`; `main` HEAD before this append: `68e742c061b7cbc39b37945e7120f0b27c341c14` (2026-12-26T22:13:16Z).
- PR #155 is **MERGED**, not an active unmerged research PR: merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`, merged 2026-12-21. Its implementation is on main.
- PR #170 remains OPEN + DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base main at `3b296f47702371f8615d521cd77b2107b45da7b2`. Its seven checks completed successfully on 2026-12-21, but this is not fresh workflow-trigger validation. Do not merge without explicit approval.
- Current main workflow blobs: `.github/workflows/model-shadow-validation.yml` Git blob `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; `.github/workflows/model-proof-historical-tournament.yml` Git blob `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Both push filters still include only `research/model-proof-framework-2026-12-16`; both include `workflow_dispatch`. Main automatic trigger coverage remains BLOCKED. Manual dispatch was NOT TESTED because no dispatch action is exposed in the connected GitHub tool.
- Render forecast engine: service `srv-dcai65p7lnhs73bkr7ng`; live deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; deploy remains LIVE. No environment values or secrets read.

## Current source and shadow state
- TejHQ `https://api.tejhq.dev/v1/status`: web open returned Internal Error; a direct runtime request also failed at DNS resolution. Therefore source status is BLOCKED; no new trading date or action-free condition inferred. Latest repository `data/shadow/latest_run.json` remains `2026-12-18`, completed `2026-12-20T20:18:54.038604Z`, status RECORDED, source rights `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`.
- `latest_run.json` blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; shadow ledger blob `b0acedac7f0824c503040211e39ae280da1e946a`; master logbook blob before append `97f53bd3ee0919360df74e45fe69c8ce06b92e88`.
- Stored structural audit in latest_run says VALID, 350 events (120 forecasts, 220 gate audits, 10 settlements), zero recorded errors. It was not freshly recomputed in this run. Prospective directional accuracy remains NOT CALCULABLE. No settlement or trigger.
- Sunday: opening-gap scoring NOT TESTED; no verified new-session open/previous close or eligible pre-open forecast comparison.

## Recovery CI — exact diagnosis
- Latest observed recovery run: `52016443384`, commit `68e742c061b7cbc39b37945e7120f0b27c341c14`, completed 2026-12-26 22:13Z, conclusion FAILURE.
- Jobs 1, 2, 3 completed their workflow steps but each emitted `passed=false`; final aggregator correctly failed. Barrier 3 logs show compile=0, import=0, tests=1, API=0. Root cause is a test-suite failure, not compile/import/API contract. Exact failing assertion/test name is inside artifact `17938653595` and was not recoverable from the artifact metadata/log excerpt; do not assume the stale deployed-SHA assertion is the cause without inspecting `final-tests.log`.
- Artifact URL: `https://github.com/visvin02-tech/Market-Intel/actions/runs/52016443384/artifacts/17938653595`; artifact SHA-256 `3f1cf650583ad10e9df330d40a2bad48ddd866d9bc47674b12ccdc2ebf9dba45`; 7,065 bytes, created 2026-12-26T22:15:55Z. No unchanged retry.

## Historical and statistical evidence
- No historical tournament workflow run was present in the recent main push run list. Tournament execution NOT TESTED. Data source rights remain personal-only and exchange rights unconfirmed.
- Existing AXISBANK 252-session candidate validation remains a counterexample: 10 OOS forecasts, directional/balanced accuracy 10%, ROC-AUC 0.04, Brier 0.379142 vs expanding base-rate Brier 0.278839 (Brier skill -0.359717), LOW_POWER_NOT_PROVEN; source provenance not independently authenticated. Do not generalize this small sample.
- Scenario matrix, untouched confirmatory set, date-cluster bootstrap, Holm correction, complete calibration analysis, opening-gap accuracy and full portfolio simulation remain NOT TESTED. External human review NOT PERFORMED. Independent shadow-ledger and historical scorecard recomputation NOT TESTED.

## Acceptance and controls
- PASS: current main SHA and PR states inspected; exact deployed Render commit verified LIVE; latest_run and ledger metadata inspected; current workflow branch filters verified; logbook existed.
- FAIL: recovery CI run 52016443384.
- BLOCKED: TejHQ source status; automatic main workflow triggers.
- NOT TESTED: manual dispatch, fresh independent ledger audit, historical tournament, scenario matrix, opening-gap scoring, full portfolio economics, external human review.
- All outputs remain `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; $0 spend; no credentials, raw bars, restricted endpoints, rights bypass, merge, deployment, DB mutation or investment execution. Every decision remains `NO_TRADE`.
- Next actions: retrieve artifact 17938653595 and inspect `final-tests.log`; repair the actual failing assertion in a reviewed branch and rerun; resolve PR #170 only through normal review/approval; retry TejHQ status on next hourly run; do not trigger shadow until a newer verified trading date exists; keep long horizons NOT PROVEN.

SHA-256 (addendum UTF-8 bytes): `877601ef5b10b75ffb135a59e7834ddfaca7b494d5bf34941219debf5b05872b`.
