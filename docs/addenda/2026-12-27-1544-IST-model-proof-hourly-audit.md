# MODEL-PROOF hourly audit — 2026-12-27 15:44 IST

## Scope and immutable operating constraints
Personal research and paper shadow only. $0 spend. No NSE credentials/authorization requested; no restricted or paid data, raw bars, live trading, broker/IPO execution, merge, deployment, secret/DB/security mutation, or rights bypass. All decisions remain `NO_TRADE`. TejHQ-derived material remains `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`.

## Repository and PR state
- Repository: https://github.com/visvin02-tech/Market-Intel
- Main HEAD observed: `eb395bd5868f787f1f82a62a8085bf5aa2606ce6` (GitHub ref read during this run).
- PR #155: CLOSED/MERGED on 2026-12-21 06:22:17Z; merged head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. No merge action performed in this run.
- Research-branch model-proof/challenger/tournament runs remain those recorded on 2026-12-21; latest inspected exact-head suite on merged PR head `68a65bb20c65750968db17ce7167c6ce9492a539` had model-proof, challenger, isolated forecast smoke, production acceptance smoke and IPO checks succeed. No later model-proof workflow run was found on main.
- Main's latest scheduled source-refresh workflow: run [52092312984](https://github.com/visvin02-tech/Market-Intel/actions/runs/52092312984), 2026-12-27 10:05:25Z, completed SUCCESS on `eb395bd5868f787f1f82a62a8085bf5aa2606ce6`.
- Main recovery workflow run [52080119030](https://github.com/visvin02-tech/Market-Intel/actions/runs/52080119030), 2026-12-27 08:15:56Z, completed FAILURE. Barriers 1 and 2 both failed the same stale expected SHA assertion in `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`: expected `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, but workflow expression currently contains the older PR SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` and `${{ github.sha }}`. Each showed 221 passed / 1 failed. Barrier 3 completed its diagnostic job but the final aggregator still received false outputs for all three barriers and failed. Artifact [17963799108](https://github.com/visvin02-tech/Market-Intel/actions/runs/52080119030/artifacts/17963799108), ZIP SHA-256 `108ef007efd7eec794e648352a37c46837789179d6da726ae76725c3749a59bc`. No unchanged rerun.
- A second run [52080113488](https://github.com/visvin02-tech/Market-Intel/actions/runs/52080113488) reproduces the same final aggregation failure and same test assertion; artifact [17964596164](https://github.com/visvin02-tech/Market-Intel/actions/runs/52080113488/artifacts/17964596164), ZIP SHA-256 `d552c8e1063c1cf794904d633580b94fa421a2186b1a391f66114cbdca735263`.
- Main workflow list did not show any model-proof/shadow/tournament run after merge. The three-barrier CI run is not model validation.

## Render production pin
- Forecast service `marketintel-forecast-engine`, service `srv-dcai65p7lnhs73bkr7ng`, deploy `dep-dce26ogn74is738pe56g`, status LIVE, deployed commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy completed 2026-12-11 16:24:32Z).
- Read-only service/deploy inspection only; no environment values read and no deployment triggered. Free plan observed.

## Prospective shadow and source freshness
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; recorded completion `2026-12-20T20:18:54.038604Z`; latest source trading date `2026-12-18`.
- Recorded ledger: 350 events = 120 forecasts, 220 gate audits, 10 settlements; 0 new events, 0 new gate audits in latest run. Structural status VALID, zero errors. Ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This validates event integrity only, not predictive accuracy.
- Trigger file unchanged: blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`, content `initial-shadow-run-2026-12-16`.
- TejHQ status endpoint `https://api.tejhq.dev/v1/status` was retried through web retrieval and remained inaccessible (internal error). Current source trading date and current action feed therefore remain BLOCKED/UNKNOWN; no inference of no actions, no trigger update and no new shadow run. Do not trigger until a newer date is independently verified.
- Current TejHQ data terms page states personal-use restrictions and no NSE/BSE exchange licence; exchange-level reuse rights remain unconfirmed. Terms URL: https://tejhq.dev/data-terms; page reports last updated 2026-11-26. Public docs describe keyless OHLCV/snapshot/actions/status; paid-only routes are not used.

## Historical tournament and predictive evidence
- Latest inspected merged-PR tournament run [50740896972](https://github.com/visvin02-tech/Market-Intel/actions/runs/50740896972), workflow `public-data-tournament.yml`, commit `68a65bb20c65750968db17ce7167c6ce9492a539`, completed wrapper SUCCESS; 9 targeted tests passed. Its explicit gate showed `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`, wrote `BLOCKED_DATA_RIGHTS_REVIEW`, and skipped external collection/strict 2025-2026 holdout. Artifact [17412341941](https://github.com/visvin02-tech/Market-Intel/actions/runs/50740896972/artifacts/17412341941), 816 bytes, ZIP SHA-256 `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`; this is rights-gate evidence only, not forecast evidence.
- Candidate scorecard previously recorded 0 matured challenger forecasts / 0 origins; directional accuracy is N/A (0/0), not 0%. No valid accuracy percentage or model superiority claim is supported.
- Historical holdout, monthly scenario matrix, per-symbol/regime/horizon metrics, opening-gap accuracy, and full portfolio economics remain NOT TESTED/BLOCKED. 126/252-session prospective horizons remain NOT MATURED / NOT PROVEN. Deployed API 21/60-session test-fold-size defect remains unresolved; do not weaken minimum sample criteria.
- Independent audit scripts check computational reproducibility and ledger structure only; they are not external human review or a model-accuracy certificate. External human review remains NOT PERFORMED.

## Acceptance matrix
| Gate | Status | Evidence / residual risk |
|---|---|---|
| PR #155 state and merged code identity | PASS | PR metadata and merge SHA above |
| Render exact deployed commit | PASS | LIVE deploy SHA above |
| Stored shadow ledger structural integrity | PASS (stored audit) | 350 events, 0 errors; accuracy not certified |
| Fresh TejHQ trading date/action feed | BLOCKED | Endpoint retrieval inaccessible; trigger unchanged |
| New prospective shadow run | BLOCKED | No newer verified source date |
| Historical source-rights gate | BLOCKED by design | Approval false; no external collection |
| Historical forecast accuracy/superiority | NOT TESTED / NOT PROVEN | Strict holdout skipped |
| Challenger directional accuracy | NOT CALCULABLE | 0 matured / 0 eligible origins |
| Scenario and opening-gap matrix | NOT TESTED | No verified eligible data/prediction pairing |
| Portfolio economics | NOT TESTED | No full chronological portfolio backtest |
| Independent computational audit | PASS only for structural/mechanical scope | Not an external review or accuracy certificate |
| External human review | NOT PERFORMED | No independent reviewer engaged |
| 126/252 prospective maturity | BLOCKED / NOT PROVEN | Outcomes not matured |
| Main CI recovery aggregator | FAIL | Stale expected SHA assertion; final aggregator false |

## Next action and residual risk
1. Fix the test fixture/assertion from the actual deployed-main identity and make barrier outputs faithfully reflect each job's result; then run a bounded fresh check on a new commit, not the unchanged failing job.
2. Retry TejHQ status/action retrieval next hourly run; only if a newer trading date is verified, update trigger via current blob SHA and allow exactly one shadow workflow for that date.
3. Keep historical external collection blocked while source-rights approval is false; use only independently verified rights-compliant alternatives.
4. Preserve all accuracy fields with explicit numerators/denominators, coverage, abstentions, baselines and LOW_POWER status. Do not claim 100%, skill, or maturity without sufficient frozen evidence.
5. Keep all production/data/authorization/execution restrictions unchanged.

## Provenance
- Run timestamp: 2026-12-27 15:44 IST (2026-12-27T10:14:57Z approximate run-context time).
- Main HEAD: `eb395bd5868f787f1f82a62a8085bf5aa2606ce6`.
- Logbook prior blob SHA before append: `20a6ab9924a2fcdc93df67deb8a1c7ff911045e5`.
- latest_run.json blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Trigger blob SHA: `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- Shadow ledger SHA-256: `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`.
- Recovery artifact ZIP SHA-256: `108ef007efd7eec794e648352a37c46837789179d6da726ae76725c3749a59bc`.
- Tournament rights-gate artifact ZIP SHA-256: `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`.
