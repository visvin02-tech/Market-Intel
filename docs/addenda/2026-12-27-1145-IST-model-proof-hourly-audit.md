# MarketIntel MODEL-PROOF hourly audit — 2026-12-27 11:45 IST

**Scope:** Read-only GitHub, Render, public-source and evidence inspection; append-only documentation. No data bars downloaded, no new shadow trigger, no merge, deploy, secret/config change, DB mutation, rights bypass, spend or execution.

## Repository and pull requests

- Default branch snapshot: `main` at `d43f564f83e8c1f16accf18c87cd0df0ac1d5595` (verified commit metadata; this is the base SHA reported by current PR metadata).
- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) is already CLOSED/MERGED historically. Recorded head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. No merge was performed in this run.
- PR [#186](https://github.com/visvin02-tech/Market-Intel/pull/186) remains OPEN/DRAFT at head `da232c342f72bdd32cafc7d2782e27ca191b9664`, base `d43f564f83e8c1f16accf18c87cd0df0ac1d5595`. It changes only the production smoke expected app SHA to the verified live SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- PR [#187](https://github.com/visvin02-tech/Market-Intel/pull/187) remains OPEN/DRAFT at head `0c05dc78559a98a9f754cbdd6abb116d4c1069cf`, same base. It adds `main` to the historical and shadow workflow push filters. It has not been merged.
- Current PR head Actions: #186 run 52036636962 forecast public-contract FAIL; 52036636965 recovery PASS; 52036636967 production acceptance PASS; 52036636966 IPO route PASS. #187 run 52036657616 forecast smoke PASS; 52036657632 recovery FAIL; 52036657663 production acceptance FAIL; 52036657660 IPO route PASS.
- Exact logs: [#186 forecast smoke](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036636962), [#186 recovery](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036636965), [#186 production smoke](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036636967), [#187 recovery](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036657632), [#187 production smoke](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036657663).

## CI root-cause reconciliation

- #186 forecast public-contract job 160895524670 fails at the first `/health` JSON decode: the response body is empty or non-JSON; Python raises `JSONDecodeError: Expecting value`. The current workflow unconditionally calls `json.loads` on a non-empty body without checking Content-Type or preserving a bounded diagnostic for non-JSON responses. This is a response-contract/health-endpoint blocker, not predictive evidence.
- #187 recovery job 160896417998 has all three barrier jobs green as GitHub jobs, but the detailed step logs show each barrier's full pytest suite fails one assertion (221 passed, 1 failed): a stale production expected-SHA literal still expects `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` while the live application reports `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Barrier 3 compile, imports and API contract pass; its tests fail. The three `passed=false` outputs and final aggregator failure are therefore correct, not an output-propagation defect.
- #187 production job 160896068464 confirms HTTP 200 and live release SHA `934af...` repeatedly, but waits for stale expected SHA `8cb3...` until its 300-second deadline and fails. This is the same stale-SHA root cause.
- The #186 one-line correction makes recovery and production smoke pass on its own branch, but #187 is based on the older main SHA and does not contain that correction. Required safe path: reconcile the two drafts on a common base, retain the non-JSON health response diagnosis, then run exact-head CI. No merge/rebase/push or workflow rerun was performed in this run.

## Render deployment identity

- Forecast service `srv-dcai65p7lnhs73bkr7ng`: deploy `dep-dce26ogn74is738pe56g`, LIVE at pinned engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app `srv-dc7rcbvlk1mc73fk1j1g`: deploy `dep-dckcbg56e07s73fj0r9g`, LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- No secret or environment values were read. No deployment was triggered.

## Shadow and model evidence

- Main-branch `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`. Recorded completion `2026-12-20T20:18:54.038604Z`; latest source trading date `2026-12-18`; 10/10 symbols; 350 events = 120 forecasts + 220 gate audits + 10 settlements; 0 new events; structural ledger status VALID; no raw bars persisted.
- Stored independent audit blob SHA: `8344710f20407a649c412d50df4c778adeada987`; it reports PASS_LEDGER_INTEGRITY, 0 errors, 0 input reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural verification only; predictive accuracy is explicitly NOT_CERTIFIED.
- Challenger scorecard blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; zero matured candidate forecasts, 48 comparisons NOT TESTED, directional accuracy null/N/A, 0% maturity coverage. No valid directional accuracy percentage can be claimed.
- Model code hash recorded by latest_run: `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`. Deployed forecast engine remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Historical tournament and scenario matrix were not executed in this run. Existing rights gate remains closed; TejHQ exchange-level rights are independently unconfirmed. No raw parquet/bars or restricted sources used.

## TejHQ and opening check

- Fresh GET of [TejHQ status](https://api.tejhq.dev/v1/status) was attempted through web retrieval and returned an internal error / inaccessible endpoint. No trading date, action absence or market open was inferred; trigger unchanged and no shadow workflow started.
- [TejHQ data terms](https://tejhq.dev/data-terms), revision 2026-11-26, state personal use only, no exchange licence, exchange terms apply independently, and raw data may not be redistributed (lines 13-18, 26-36, 56-64). All results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Sunday 2026-12-27: no NSE/BSE opening-gap scoring performed. Mark NOT TESTED; no prices or gap directions inferred.

## Acceptance status and next actions

- PASS: exact PR heads/base and workflow logs inspected; Render deploy identities verified; stored ledger integrity evidence read; data-rights boundary rechecked; documentation append path available.
- FAIL: #186 forecast public-contract smoke; #187 recovery and production smoke on stale base.
- BLOCKED: TejHQ current status/action feed; integrating PR #186 correction with PR #187 workflow-trigger change without unauthorized merge; new shadow run.
- NOT TESTED: fresh independent ledger recomputation, historical tournament, monthly walk-forward scenario matrix, opening-gap accuracy, full portfolio economics, external human review.
- NOT PROVEN: directional accuracy, benchmark superiority, statistical forecast skill, and 126/252-session prospective maturity.
- Next: preserve both PRs as drafts; reconcile on a common base without merging; make health response parsing fail with explicit status/content-type/body diagnostics and no false JSON decode; rerun bounded exact-head tests only after code/base correction; retry status on next hourly cycle; keep every decision NO_TRADE.
- Residual risk: data/ledger freshness is at least nine calendar days behind the current date; source/action feed is inaccessible; no matured candidate denominator; forecast public health response contract remains unresolved; production smoke on PR #187 is stale-base only.
- Safety: $0 spend, no NSE authorization request, no restricted data, no raw bars, no merge/deploy, no DB/security mutation, no broker/IPO execution. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; NO_TRADE.
