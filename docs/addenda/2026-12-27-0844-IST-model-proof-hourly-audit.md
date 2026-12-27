# MarketIntel MODEL-PROOF hourly audit — 2026-12-27 08:44 IST / 03:14 UTC

## Scope and safety
- Private research/shadow only; PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- $0 spend. No additional NSE authorization requested; no restricted/chargeable data, raw bars, trades, broker orders, IPO applications, merge, or deployment.
- Forecast engine remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.

## Repository and pull requests
- Repository default branch HEAD verified via Git ref API: `be262c62a916760078b40286c9bd00b4ef1bce14`.
- PR #155 is CLOSED/MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. Its earlier research branch is no longer an unmerged PR.
- PR #186 remains OPEN/DRAFT, head `da232c342f72bdd32cafc7d2782e27ca191b9664`, base `d43f564f83e8c1f16accf18c87cd0df0ac1d5595`, mergeable=false. Its branch recovery run #1204 (`52036636965`) and production acceptance smoke #578 (`52036636967`) passed. This is branch-only evidence; no merge.
- PR #187 remains OPEN/DRAFT, head `0c05dc78559a98a9f754cbdd6abb116d4c1069cf`, same base `d43f564f83e8c1f16accf18c87cd0df0ac1d5595`, mergeable=false. Forecast service smoke #583 passed, but recovery #1205 (`52036657632`) and production acceptance smoke #579 (`52036657663`) failed. PR #187 does not include PR #186's SHA correction; its workflow checks therefore retain the stale expectation.
- Main branch workflow files still restrict push triggers to `research/model-proof-framework-2026-12-16`; PR #187's proposed main trigger change is not merged.

## Recovery root cause — freshly reverified
- Latest main recovery run #1211: `52043544734`, head `be262c62a916760078b40286c9bd00b4ef1bce14`.
- Barrier jobs 1, 2 and 3 each completed successfully, but their exported barrier outputs were false; final aggregator failed.
- Downloaded diagnostic artifact ID `17949491352`, GitHub digest SHA-256 `dcf2f8657679a3a15b53f11e5775bca382f0709390f274ba423804a806022a7f`.
- Diagnostic summary: compile=0, import=0, tests=1, api=0. Pytest: 221 passed, 1 failed.
- Exact failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. The main workflow still contains expected SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`; the latest live main app reports `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. PR #186 changes that expected SHA and its branch checks pass, but the PR is still draft/unmerged. Root cause is therefore confirmed on main and the repair is not yet in main.
- Latest main recovery run #1210 (`52043540803`) also failed. No unchanged retry was launched.

## Render deployment identity
- Main service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deployment `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, region Oregon, Free plan.
- Forecast service `srv-dcai65p7lnhs73bkr7ng`: LIVE deployment `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, region Singapore, Free plan.
- No secrets or environment values read; no deployment action performed.

## Shadow and data evidence
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest recorded trading date 2026-12-18; completed_at_utc 2026-12-20T20:18:54Z; 10/10 symbols loaded; 0 new events; raw_market_data_persisted=false; rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY; 350 events, 120 forecasts, 220 gate audits, 10 settlements, zero errors. This verifies ledger structure, not accuracy.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS. Prospective directional accuracy remains NOT CALCULABLE; no matured candidate outcomes.
- Direct TejHQ status endpoint retrieval failed in this run. No newer source trading date or action-free state inferred; no trigger updated and no settlement appended.
- Current TejHQ API docs describe keyless OHLCV/snapshot/actions/status, free-key adjusted endpoints, and paid-only universe/index and other endpoints. No free-key or paid-only route was used. Historical data remains personal research only; exchange reuse rights independently unconfirmed.

## Acceptance status
- PASS: deployment identity; PR #186 branch recovery/production smoke; stored shadow-ledger structural audit; documentation append.
- FAIL: main recovery #1211 due stale SHA assertion.
- BLOCKED: PR #186/#187 integration/mergeability; main workflow push-trigger coverage; current source freshness/action feed.
- NOT TESTED: historical tournament, full monthly scenario matrix, opening-gap forecast comparison, independent predictive metric recomputation, complete portfolio simulation, external human review.
- NOT PROVEN: predictive superiority and long-horizon prospective outcomes. 100% completion is not claimed.
- External computational audit scripts are not external human certification. External human review remains NOT PERFORMED.

## Next actions
1. Rebase/reconcile PR #187 with PR #186's verified SHA fix and rerun exact-head CI; keep both unmerged until explicit approval.
2. Verify main recovery after an authorized merge; do not deploy the CI-only change.
3. Resolve workflow trigger coverage by review; do not push a duplicate trading-date trigger.
4. Retry keyless source status and action checks on next scheduled run.
5. Run historical tournament only through the existing rights gate; retain derived outputs only.
6. Complete independent predictive recomputation and scenario coverage register where source rights/labels permit.

## Residual risks
- Main remains red because its expected deployment SHA is stale.
- PRs are draft and non-mergeable; no mainline correction yet.
- TejHQ freshness and action feed unavailable in this attempt.
- Predictive candidate evidence has no matured prospective sample; historical candidate data provenance is not independently authenticated.
- All outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE.
