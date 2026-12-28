# MarketIntel MODEL-PROOF hourly audit — 2026-12-28 21:41 IST

**Disposition: PARTIAL / NOT ACCEPTED.** Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Spend $0. Every decision NO_TRADE.

## Repository and deployment identity
- Repository: https://github.com/visvin02-tech/Market-Intel
- Main HEAD most recently recorded in the prior 19:43 IST audit: `e4d65c32492c79bd1f9c8e637c63c7c2d5167d8e`. Current logbook blob before this append: `938aaa37eec2081a43797bfe7fd47d66a0ac05b9`.
- Research branch exists: `research/model-proof-framework-2026-12-16`; latest recorded head remains `3beb34a3f48d3d7a56c6074643cba7d8cff4fa94`. No push-triggered workflow was returned for that exact head.
- PR #155 is recorded in the evidence pack as CLOSED/MERGED at `731d98fdc8abfc8931c1b5adb33c666826143126`. Fresh PR metadata could not be resolved with the available GitHub actions. No merge or deployment was performed in this cycle.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: deploy `dep-dce26ogn74is738pe56g`, LIVE, exact SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: deploy `dep-dckcbg56e07s73fj0r9g`, LIVE, exact SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Both Render services report the free plan. No environment values or secrets were read.

## Workflow evidence
- Recovery workflow run [52283398701](https://github.com/visvin02-tech/Market-Intel/actions/runs/52283398701), workflow ID `437936760`, completed FAILURE. Jobs `161688882197`, `161689368552`, and `161689831206` completed; final aggregation job `161690328047` failed. The existing evidence identifies the same stale live-SHA contract: expected `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, actual `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. This is an acceptance-test identity mismatch, not a forecast-accuracy result. No unchanged rerun was initiated.
- Historical tournament run [50742362682](https://github.com/visvin02-tech/Market-Intel/actions/runs/50742362682), workflow ID `451395913`, completed its bounded test and upload steps successfully. The step “Collect official EOD and evaluate strict 2025-2026 holdout” was SKIPPED by the unchanged source-rights approval gate. Artifact [17412158476](https://api.github.com/repos/visvin02-tech/Market-Intel/actions/artifacts/17412158476), 816 bytes, SHA-256 `eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6`. This is gate/environment evidence only, not a forecast scorecard or accuracy result. No data-rights gate was changed.
- Main HEAD workflow lookup returned recovery run `52283398701`; no fresh research-branch push run was returned.

## Prospective shadow and accuracy
- Main and research-branch `data/shadow/latest_run.json` resolve to blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: source trading date `2026-12-18`; last completion `2026-12-20T20:18:54.038604Z`; 350 events (120 forecasts, 220 gate audits, 10 settlements); 0 new events; deployed engine SHA matches the pinned SHA.
- Ledger blob `b0acedac7f0824c503040211e39ae280da1e946a`; recorded independent structural audit blob `8344710f20407a649c412d50df4c778adeada987`; recorded ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`; 0 structural errors and 0 reconstruction mismatches. This audit was read, not freshly replayed in this cycle; it checks ledger integrity, not predictive accuracy.
- Challenger scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 0 matured candidate forecasts, 0 eligible directional calls, 0 date clusters, maturity coverage 0%. Directional accuracy is N/A (0/0), not 0%. Balanced accuracy, Brier, calibration, ROC-AUC, bootstrap intervals and paired benchmark skill remain NOT TESTED for the prospective matured set.
- The prior isolated AXISBANK 252-session diagnostic in the evidence pack reported 10% directional accuracy (1/10), LOW POWER, and negative Brier skill (-35.97%). It is not pooled, confirmatory, or evidence of predictive skill.
- 126/252-session horizons remain NOT MATURED / NOT PROVEN. The deployed API's 21/60-session fold adequacy defect remains unresolved; do not weaken sample minima.

## Source freshness, opening gaps and scenarios
- Direct status endpoint `https://api.tejhq.dev/v1/status` was attempted and is inaccessible through the available retrieval route. Current TejHQ trading date and action feed remain UNKNOWN/BLOCKED. No trigger-file update or shadow dispatch was made because a newer source trading date was not verified.
- No verified opening/previous-close snapshot or fresh pre-open frozen prediction was available. Opening-gap accuracy is BLOCKED / NOT TESTED; no index move, 2% stock-gap, or accuracy percentage is inferred.
- Strict monthly forward scenarios, per-symbol/regime coverage matrix, independent historical scorecard recomputation, bootstrap/Holm inference, and full portfolio economics remain BLOCKED / NOT TESTED. The historical tournament did not collect the holdout.
- TejHQ use remains personal research only; exchange-level reuse rights remain independently unconfirmed. No raw bars were fetched, stored, uploaded, or redistributed.

## Acceptance matrix
- PASS: forecast and main-app live deployment identities inspected; bounded historical workflow's safe gate behavior and artifact digest verified; latest workflow jobs inspected; existing ledger/audit/scorecard records read.
- FAIL: recovery workflow final aggregation due stale deployed-SHA contract mismatch.
- BLOCKED: current TejHQ source/action freshness; strict historical holdout behind source-rights gate; new shadow dispatch/settlement.
- NOT TESTED: fresh shadow ledger replay; opening-gap check; full scenario matrix; independent historical metric recomputation; complete portfolio simulation.
- NOT PROVEN: prospective predictive accuracy, calibration, benchmark superiority, long-horizon maturity, 100% accuracy and product clearance.
- External human review: NOT PERFORMED. Computational ledger integrity is not external human acceptance.

## Next action and residual risk
- Correct the stale-SHA smoke-test contract only in a separately reviewed research change, then rerun the bounded recovery suite; do not weaken assertions or deploy without approval.
- Retry TejHQ status/action verification on the next scheduled run. Update `data/shadow/trigger.txt` only after a newer source trading date is directly verified and only once for that date.
- Preserve short-horizon forecasts without backfill; settle only with complete verified price and corporate-action data. Keep 126/252 blocked until maturity.
- Residual risks: unconfirmed exchange reuse rights; stale source/action feed; zero matured eligible prospective outcomes; historical holdout not run; scenario and portfolio tests incomplete; fold-adequacy defect; no external human review.
- No spend, credentials/authorization request, restricted data, raw-bar persistence, merge, deployment, secret/DB/security mutation or live execution.
