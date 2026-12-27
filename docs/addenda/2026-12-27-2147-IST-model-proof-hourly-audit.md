# MODEL-PROOF hourly audit — 2026-12-27 21:47 IST

## Scope and safety
Personal research/paper shadow only; $0. No credentials or NSE authorization requested. No paid/restricted data, raw bars in artifacts, merge, deployment, secrets/environment-value access, DB/security mutation, live trading, broker orders or IPO execution. All decisions remain NO_TRADE. TejHQ-derived material remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Repository and CI evidence
- Repository: https://github.com/visvin02-tech/Market-Intel
- PR #155 is CLOSED/MERGED (historical merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`); no merge action this run.
- Latest main commit visible from commit search: `a8044e8d272d5edafe5c8c8aa355a36397f9953a` (2026-12-27T12:16:54Z). It is a docs/logbook update; current ref resolution remains NOT independently verified.
- PR #170 remains OPEN/DRAFT. Its stated purpose is to add `main` to prospective-shadow and historical-tournament push branch filters. This is not merged or deployed; no trigger/dispatch performed. Thus main-branch trigger integration remains BLOCKED.
- New main recovery run `52107203129` (workflow `437936760`, run #1227) completed FAILURE. Barrier jobs `161121632883`, `161121988477`, and `161122328678` all completed SUCCESS, but final aggregator job `161122658867` failed. Its log explicitly shows `b1=false`, `b2=false`, `b3=false` despite all three barrier jobs succeeding. Root cause is output/aggregation propagation or gate-state wiring, not an evidenced test failure in those three barriers. No unchanged rerun.
- The current workflow log shows all three barriers executed successfully, but no acceptance of the aggregator. Barrier artifacts/results were not independently opened in this run; test counts and code-level proof are therefore NOT TESTED. Do not translate job success into full recovery acceptance.

## Render production pin
- Read-only Render inspection: `marketintel-forecast-engine`, service `srv-dcai65p7lnhs73bkr7ng`, Free plan, Singapore, not suspended.
- Latest deploy remains LIVE: `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; completed `2026-12-11T16:24:32Z`. No secrets/environment values read and no deployment triggered.

## Shadow ledger and accuracy
- Main `data/shadow/latest_run.json` remains blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest trading date `2026-12-18`; completed `2026-12-20T20:18:54.038604Z`. 350 events: 120 forecasts, 220 gate audits, 10 settlements; 0 new events. Latest run still reports structural ledger audit VALID, 0 errors.
- Shadow ledger content blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`; previously recorded ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. Structural hash audit is not an accuracy certification.
- The latest stored challenger summary remains 0 matured / 0 eligible prospective forecasts; directional accuracy N/A (0/0), not 0%. No fresh settlement was created or backfilled.
- Historical gate-audit examples in the ledger include low-power diagnostics; the 252-session sample recorded elsewhere is 10 OOS forecasts with 10% directional accuracy and LOW_POWER_NOT_PROVEN. This is neither prospective maturity nor proof of skill.
- 126/252-session prospective outcomes remain NOT MATURED / NOT PROVEN. Opening-gap scoring is NOT TESTED: Sunday; no eligible opening observation/pre-open pair established.

## Source freshness and rights
- Retried public status lookup at https://api.tejhq.dev/v1/status; web retrieval returned an internal access error. Current source trading_date and action feed remain BLOCKED/UNKNOWN. No corporate-action absence inferred, no trigger update, no shadow workflow dispatch.
- Existing source-rights boundary remains unchanged: personal research only; exchange-level reuse rights unconfirmed. No dataset downloaded this run.

## Historical and scenario validation
- No new historical tournament run or fresh holdout scorecard was established on this run. Existing strict holdout rights gate remains closed per prior recorded evidence; do not bypass it.
- January–June→July strict forward test, monthly expanding windows, full symbol×horizon×regime matrix, scenario strata, independent metric recomputation, bootstrap/Holm inference on matured prospective outcomes, opening-gap evaluation and constrained portfolio economics remain BLOCKED / NOT TESTED.
- Deployed API 21/60-session fold-size defect remains open; do not weaken minimum sample criteria.

## Acceptance matrix
- PASS: PR #155 historical merge identity; Render production deploy pin; read-only inspection of current main recovery job graph; logbook and prior addendum exist.
- FAIL: recovery workflow `52107203129` final aggregator (all three barrier jobs success but all output flags false).
- BLOCKED: current TejHQ source/action freshness; new shadow run; main push-trigger integration (PR #170 remains draft); historical strict holdout under existing rights gate.
- NOT TESTED: barrier artifact-level test counts and independent output recomputation; exact live main ref resolution; fresh forecast accuracy; scenario matrix; opening-gap score; full portfolio simulation; external human review.
- NOT PROVEN: predictive superiority, 100% directional accuracy, and 126/252-session prospective maturity. External human review NOT PERFORMED.

## Next action and residual risk
1. Inspect barrier artifacts and the recovery workflow's output mapping; repair only on a reviewed branch, then run bounded fresh CI.
2. Review PR #170's exact workflow diff and CI before any merge; no automatic merge.
3. Retry TejHQ status/action endpoint next run; update trigger only if a newer trading date is positively confirmed and current blob SHA is used.
4. Keep historical rights gate closed; no restricted data, no bypass.
5. Continue append-only logbook/addenda and assemble the 28 Dec evidence pack. Residual risks: stale source/ledger date, no matured candidate denominator, failed aggregator, main trigger gap, no historical holdout proof, 21/60 deployed fold-size defect.

## Provenance
- Run time: 2026-12-27 21:47 IST (2026-12-27T16:17:05Z).
- Main commit observed: `a8044e8d272d5edafe5c8c8aa355a36397f9953a`; current ref resolution NOT independently verified.
- latest_run blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- shadow ledger blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`.
- ledger SHA-256: `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f` (last independently recorded; no ledger mutation this run).
- workflow run: `52107203129`; jobs: `161121632883`, `161121988477`, `161122328678`, `161122658867`.
- Render deploy: `dep-dce26ogn74is738pe56g`; deployed code SHA: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- TejHQ status data timestamp unavailable.
- Constraints preserved: $0; no authorization request, restricted data, raw bars, trigger update, dispatch, merge, deploy, secrets, DB/security mutation or execution. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; NO_TRADE.
