# MarketIntel MODEL-PROOF hourly audit — 2026-12-27 13:43 IST

**Scope:** Read-only verification of GitHub, Render, stored derived shadow evidence and public source terms; append-only documentation. No raw bars/parquet downloaded or persisted. No rights bypass, trigger update, manual workflow dispatch, merge, deployment, secret/config/DB mutation, spend or investment execution.

## Exact repository and workflow state

- Repository: [visvin02-tech/Market-Intel](https://github.com/visvin02-tech/Market-Intel). Main HEAD observed: `2539230f81d0ad9c0ae9a0ab058499b26f274a28` (commit timestamp 2026-12-27T06:19:23Z).
- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) is CLOSED/MERGED. Head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. Historical state, not a merge in this run.
- PR [#170](https://github.com/visvin02-tech/Market-Intel/pull/170) remains OPEN/DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base `3b296f47702371f8615d521cd77b2107b45da7b2`, non-mergeable. It adds `main` to the push branch filters of the historical and prospective shadow workflows, but is not integrated into main and is behind current main history.
- PR [#186](https://github.com/visvin02-tech/Market-Intel/pull/186) remains OPEN/DRAFT, head `da232c342f72bdd32cafc7d2782e27ca191b9664`, base `d43f564f83e8c1f16accf18c87cd0df0ac1d5595`, non-mergeable. It updates a stale expected app SHA in a CI smoke test; a separate forecast health response parsing defect remains.
- PR [#187](https://github.com/visvin02-tech/Market-Intel/pull/187) remains OPEN/DRAFT, head `0c05dc78559a98a9f754cbdd6abb116d4c1069cf`, same stale base `d43f564f83e8c1f16accf18c87cd0df0ac1d5595`, non-mergeable. It duplicates the workflow trigger change attempted by #170 on a different stale base. No PR was merged, rebased or deployed.
- Main workflow file blob SHAs: `model-shadow-validation.yml` = `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; `model-proof-historical-tournament.yml` = `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Both still list only `research/model-proof-framework-2026-12-16` for push triggers; `workflow_dispatch` remains enabled. Therefore main-branch trigger-file pushes do not start these workflows until an approved, reviewed fix is integrated.
- Main-branch Actions scan (latest 100 runs) found no model-proof shadow or historical tournament run. Latest relevant main recovery run `52068000889` failed at its final aggregator because all three barriers emitted `passed=false`. Logs for jobs `160996028170` and `160996354763` show the same deterministic assertion failure: expected app SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` versus live app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` (221 passed, 1 failed in each). Barrier 3 job `160996662049` also exited nonzero; the aggregator log alone does not establish its underlying test cause. No unchanged rerun was started.

## Render deployment identity

- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: prior recorded LIVE deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`; current deployment list was directly rechecked for the forecast engine only in this run. No secrets/environment values read; no deployment triggered.

## Shadow ledger and scorecard

- Main `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed `2026-12-20T20:18:54.038604Z`; latest source trading date `2026-12-18`; 10/10 symbols; 350 events = 120 forecasts + 220 gate audits + 10 settlements; zero new events; raw market data persisted = false. It is stale stored evidence, not a fresh run.
- Model code hash recorded in that run: `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`. Forecast engine remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Stored independent shadow audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: `PASS_LEDGER_INTEGRITY`, 350 events, 0 errors, 0 input reconstruction mismatches, 10 settlements, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. Structural ledger integrity only; predictive accuracy is explicitly NOT certified.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: status `NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS`; 0 candidate forecasts with matured settlements; 0 unique origins; predeclared comparison family 48. Directional accuracy is null / NOT CALCULABLE (0/0), not 0% and not a valid accuracy estimate.
- No settlement was appended and no frozen forecast was altered.

## Source freshness, opening and rights

- Direct web retrieval of [TejHQ status](https://api.tejhq.dev/v1/status) was attempted and returned inaccessible/internal error. API status could not be verified. No newer trading date, no absence of corporate actions, and no market prices are inferred; `data/shadow/trigger.txt` remains unchanged.
- [TejHQ data terms](https://tejhq.dev/data-terms), last updated 2026-11-26, continue to state personal/private research restrictions and that TejHQ has no exchange licence; exchange-level reuse rights remain independently unconfirmed. Dataset code licence does not grant data rights. No paid endpoints or free-key-only adjusted endpoints were accessed.
- Sunday 2026-12-27: NSE/BSE cash-market opening-gap accuracy is NOT TESTED; no opening or prior-close values were inferred. No pre-open frozen forecast/price pairing was scored.
- Historical tournament data collection remains gated off by the existing `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false` control in previously inspected runs. Do not change that gate. No historical holdout accuracy or skill result is established.
- Scenario/monthly walk-forward matrix, per-symbol/horizon/regime accuracy, date-cluster bootstrap, Holm-adjusted inference, calibration/ECE, ROC-AUC, portfolio turnover/cost/drawdown simulation, sector/index tests and external human review remain NOT TESTED or NOT PERFORMED as applicable. The known deployed API test-size defect for 21/60-session validation remains unresolved; no criteria were weakened.

## Acceptance and next actions

- PASS: exact PR #155 state and main SHA verified; workflow branch filters read; forecast-engine deploy SHA verified; stored ledger structural audit and hash inspected; current TejHQ terms rechecked; logbook/addenda paths exist.
- FAIL: main recovery run `52068000889` final aggregator; barrier diagnostics show stale app-SHA assertion still present on main.
- BLOCKED: new shadow run and source freshness/action verification (status endpoint inaccessible); automatic main-branch shadow/historical triggers (workflow filters remain research-only; #170 is draft/non-mergeable); rights-gated historical holdout.
- NOT TESTED: fresh independent predictive recomputation, historical tournament outcome, monthly scenario register, Sunday opening-gap scoring, full portfolio economics and external human review.
- NOT PROVEN: directional accuracy, benchmark superiority, statistical forecast skill and 126/252-session prospective maturity.
- Next: preserve drafts; reconcile CI and workflow-trigger changes on a current common base only under normal review; verify source status on a later run before any once-per-trading-date trigger; use only rights-permitted data. No merge/deploy or rights-flag changes.
- Residual risk: source/ledger date is 2026-12-18; no matured candidate denominator; no licensed point-in-time full historical data source accepted; main CI still fails; long horizons have not matured.
- Safety: $0 spend; no authorization request, restricted data, raw bars, secret/config/DB mutation, trigger update, workflow dispatch, merge, deployment or execution. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE.
