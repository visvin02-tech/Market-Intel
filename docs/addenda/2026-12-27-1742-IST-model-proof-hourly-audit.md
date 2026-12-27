# MODEL-PROOF hourly audit — 2026-12-27 17:42 IST

## Scope and safety
Personal research/paper shadow only; $0. No credentials or NSE authorization requested. No paid/restricted data, raw bars in artifacts, merge, deployment, secrets/environment-value access, DB/security mutation, live trading, broker orders or IPO execution. All decisions remain NO_TRADE. TejHQ-derived material remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Repository and workflow evidence
- Repository: https://github.com/visvin02-tech/Market-Intel
- PR #155 remains CLOSED/MERGED historically: merged head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. No merge action this run.
- Main-branch logbook exists at blob SHA `32ce6f026711706e56352775a298bc2c2979b186`. Latest prior recorded main HEAD in the logbook: `eb395bd5868f787f1f82a62a8085bf5aa2606ce6`; exact live main ref SHA was not independently returned by the branch-search connector in this run, so current main HEAD is NOT TESTED.
- Model-proof workflow files on main still push-trigger only on `research/model-proof-framework-2026-12-16`; workflow_dispatch remains configured. Main branch has no automatic push trigger for these two model-proof workflows.
- Main recovery run `52080119030`, workflow `437936760`, completed FAILURE. Jobs `161034612021` and `161034915049` captured the same deterministic test failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`; expected live app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` is absent from the workflow's PR expression, which still contains stale SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` plus `${{ github.sha }}`. Each validation: 221 passed, 1 failed. Barrier 3 diagnostics completed and uploaded artifact `17963799108`; SHA-256 `108ef007efd7eec794e648352a37c46837789179d6da726ae76725c3749a59bc`. Final job `161035410306` read all barrier outputs as false and failed aggregation. This is a known code/test fixture defect, not a transient runner failure. No unchanged rerun.
- Latest main source-refresh run recorded in preceding addendum: `52092312984`, SUCCESS on `eb395bd5868f787f1f82a62a8085bf5aa2606ce6`. No new model-proof workflow run confirmed this turn.
- PR #155's original research branch remains `research/model-proof-framework-2026-12-16`; no deployment or branch mutation.

## Render production pin
- Read-only Render service inspection: `marketintel-forecast-engine`, service `srv-dcai65p7lnhs73bkr7ng`, plan Free, region Singapore, not suspended.
- Deploy `dep-dce26ogn74is738pe56g` is LIVE at exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; deploy completed `2026-12-11T16:24:32Z`. No environment values read, no deploy triggered. Public ingress configuration remains 0.0.0.0/0 (existing security review item; unchanged).

## Shadow ledger and accuracy
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded trading date `2026-12-18`; completed `2026-12-20T20:18:54.038604Z`. Counts: 350 events = 120 forecasts + 220 gate audits + 10 settlements; 0 new events and 0 new gate audits. No raw market data persisted.
- Stored independent structural audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 0 errors, 0 input reconstruction mismatches, 350 events; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit checks structure/hashes only; it does not certify accuracy.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 0 matured candidate settlements, 0 eligible forecasts, 0 origins, maturity coverage 0%; directional accuracy N/A (0/0), not 0%; 48 comparisons NOT TESTED; bootstrap date clusters 0. Candidate probability forecasts and abstentions are disclosed separately; do not convert this into a directional accuracy result.
- The ledger contains old diagnostic gate-audit metrics, including a 252-session candidate result with 10 OOS forecasts and 10% reported classification accuracy; this is LOW_POWER_NOT_PROVEN and not matured prospective evidence. It is not an acceptance headline and does not establish deployed engine skill.
- 126/252-session outcomes remain NOT MATURED / NOT PROVEN. Opening-gap accuracy NOT TESTED: Sunday; no eligible fresh pre-open forecast/data pair established.

## Source freshness and rights
- Retried `https://api.tejhq.dev/v1/status` through web retrieval; endpoint remains inaccessible in this run. Current source trading_date and action feed remain BLOCKED/UNKNOWN. No absence of corporate actions inferred; trigger blob unchanged; no new shadow workflow triggered.
- Current TejHQ terms page was opened and inspected: https://tejhq.dev/data-terms, revision last updated 2026-11-26. It says TejHQ has no NSE/BSE/NSE Indices licence and cannot grant exchange rights; personal use includes private research/backtesting/paper shadow; product/business/client use is not covered; raw data may not be published/resold. Exchange-level rights remain independently unconfirmed. The SDK MIT licence applies to code only, not data.
- Public API docs describe keyless endpoints and paid-only routes; no paid endpoint, free-key credential, or restricted route was accessed. No data fetched this run.

## Historical and scenario validation
- Existing tournament rights gate remains false per latest recorded tournament evidence; external collection and strict holdout were skipped. The small rights-gate artifact is not a historical forecast scorecard. Do not rerun unchanged or bypass rights gate.
- Historical holdout, January–June→July forward scenario, monthly expanding windows, symbol×horizon×regime coverage register, sector/index strata, date-cluster bootstrap/Holm inference on matured outcomes, opening-gap evaluation, and full constrained portfolio economics remain BLOCKED / NOT TESTED.
- Deployed API 21/60-session validation fold-size defect remains open; do not weaken minimum origin criteria. A separate research-only patch is still needed.

## Acceptance matrix
- PASS: PR #155 historical merge identity; forecast Render deploy SHA; stored shadow ledger structural integrity; TejHQ data terms review; current CI failure diagnosis.
- FAIL: main recovery workflow run 52080119030 (stale SHA assertion; final aggregator failed).
- BLOCKED: current TejHQ status/action freshness; new prospective shadow run; historical strict holdout due rights gate; main push-trigger integration for model-proof workflows.
- NOT TESTED: exact current main HEAD, fresh forecast accuracy, scenario matrix, opening-gap score, full portfolio simulation, fresh independent metric recomputation, external human review.
- NOT PROVEN: model superiority, 100% directional accuracy, and 126/252-session prospective maturity. External human review NOT PERFORMED.

## Next action and residual risk
1. Correct stale expected-SHA test fixture on a reviewed branch, preserve event-aware behavior, then run a new bounded exact-head CI suite; no unchanged rerun.
2. Keep model-proof trigger filters unchanged until a separately reviewed integration path exists; no manual dispatch unless specifically permitted by the programme's verified trigger rules.
3. Retry TejHQ status/action feed next hourly run; only update trigger with current blob SHA after a newer trading date is actually confirmed.
4. Keep rights gate closed; no TejHQ data use beyond personal research scope.
5. Continue append-only logbook/addenda and produce final evidence pack on 28 Dec; unresolved gates remain open.

## Provenance
- Run time: 2026-12-27 17:42 IST (automation context; 2026-12-27T12:12:53Z).
- Main logbook prior blob SHA: `32ce6f026711706e56352775a298bc2c2979b186`.
- latest_run blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Challenger scorecard blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`.
- Independent ledger audit blob SHA: `8344710f20407a649c412d50df4c778adeada987`.
- Shadow ledger SHA-256: `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`.
- Recovery artifact SHA-256: `108ef007efd7eec794e648352a37c46837789179d6da726ae76725c3749a59bc`.
- Source terms revision/date: 2026-11-26; status endpoint data timestamp unavailable.
- Constraints: $0; no credential/authorization request, restricted data, raw bars, merge, deployment, secrets, DB/security mutation or execution. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; NO_TRADE.
