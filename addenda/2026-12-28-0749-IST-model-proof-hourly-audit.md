# MarketIntel MODEL-PROOF hourly audit — 2026-12-28 07:49 IST

**Disposition: PARTIAL / NOT ACCEPTED.** This is the 07:49 IST control-loop inspection. $0 spend; `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; every decision `NO_TRADE`. No credentials or environment values read, no authorization requested, no restricted/chargeable source accessed, no raw bars downloaded or persisted, no trigger change, merge, deployment, database/security mutation, or investment execution.

## Exact implementation and deployment identity

- Repository: `visvin02-tech/Market-Intel`.
- Main documentation/evidence commit inspected: `967ee99cbc9089d83af32f11f20312277d353852`; evidence pack commit URL: https://github.com/visvin02-tech/Market-Intel/commit/967ee99cbc9089d83af32f11f20312277d353852.
- PR #155: CLOSED/MERGED at `731d98fdc8abfc8931c1b5adb33c666826143126`. Research branch `research/model-proof-framework-2026-12-16` remains separate; its recorded head is `68a65bb20c65750968db17ce7167c6ce9492a539`. No merge/deploy performed.
- Forecast Render service `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, exact deployed engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main Render service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Shadow workflow definition blob `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical workflow definition blob `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. The shadow workflow still pins the exact deployed engine SHA above.

## Workflow inspection and diagnosis

- Recovery run [52187000304](https://github.com/visvin02-tech/Market-Intel/actions/runs/52187000304), main head `967ee99cbc9089d83af32f11f20312277d353852`: all three recovery barriers failed their validation result; final aggregation failed. Each barrier reproduced the same deterministic test failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. Result: **221 passed / 1 failed**.
- Exact cause in both primary and alternate-route logs: the smoke workflow still contains stale expected PR app SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while the verified live main app SHA is `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. This is a fixture/configuration mismatch, not a transient runner or dependency failure. No unchanged rerun was launched.
- Diagnostic artifact [18006237799](https://github.com/visvin02-tech/Market-Intel/actions/runs/52187000304) digest SHA-256 `7e92c64359cbe315a1993c3ae84c714b0f6fba97387cc3c117a1eb6290ef7427`.
- Historical tournament run [50740896972](https://github.com/visvin02-tech/Market-Intel/actions/runs/50740896972): bounded compile/tests PASS; strict historical collection step SKIPPED by the existing source-rights approval gate. Artifact [17412341941](https://github.com/visvin02-tech/Market-Intel/actions/runs/50740896972) is 816 bytes, digest SHA-256 `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`; it is gate/environment evidence only, not a scorecard or model result.
- No new tournament rerun was initiated because the rights gate remains unchanged and no compliant new data path was verified.

## Prospective shadow evidence

- Main/research latest-run metadata inspected: source trading date `2026-12-18`; completion `2026-12-20T20:18:54.038604Z`; deployed engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model code hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`; 10/10 symbols loaded.
- Ledger: 350 events (120 forecasts, 220 gate audits, 10 settlements), zero new events, raw market data persisted=false. Recorded ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`; recorded structural audit `PASS_LEDGER_INTEGRITY`, zero errors and zero input-reconstruction mismatches. This structural audit does not certify predictive accuracy and was not freshly recomputed in this run.
- Challenger scorecard: zero matured candidate forecasts and zero eligible directional calls. **Directional accuracy N/A (0/0), not 0%.** Maturity coverage 0%; confidence intervals and date-cluster bootstrap NOT TESTED; 48 candidate/benchmark/horizon comparisons NOT TESTED. The isolated prior AXISBANK 252-session diagnostic remains 10% (1/10), PRELIMINARY / LOW POWER, adverse and not confirmatory.
- TejHQ status endpoint https://api.tejhq.dev/v1/status was attempted and is inaccessible through the current retrieval route. Current source date and action-feed state remain BLOCKED/UNKNOWN. Trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. No trigger update or dispatch: a failed status/action request is not evidence of no corporate action.
- Opening scan at 07:49 IST is **NOT TESTED / PRE-OPEN**. No open, previous close, gap, or opening accuracy was inferred. Only pre-open frozen forecasts can be scored after verified opening data exists.

## Acceptance matrix

| Gate | Status | Evidence / residual issue |
|---|---|---|
| PR #155 implementation identity | PASS | Merged commit recorded; research branch remains separate |
| Forecast deployment identity | PASS | Render LIVE at pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` |
| Main deployment identity | PASS | Render LIVE at SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` |
| Recovery final acceptance | FAIL | 221 passed / 1 failed; deterministic stale-SHA fixture |
| Historical bounded tests | PASS | Run `50740896972` |
| Historical strict holdout | BLOCKED | Rights gate skipped collection; artifact is only gate evidence |
| Shadow ledger structure | PASS (recorded, not freshly recomputed) | 350 events; recorded zero structural errors |
| Prospective candidate directional accuracy | NOT PROVEN | 0/0 eligible matured calls; N/A |
| TejHQ date/action feed | BLOCKED | Endpoint unavailable; freshness/actions unknown |
| New shadow run | BLOCKED / NOT TRIGGERED | No newer source date verified |
| Opening-gap directional accuracy | NOT TESTED | Pre-open; no opening observations |
| Scenario matrix by symbol × horizon × month × regime | NOT TESTED | No accepted complete licensed/timestamped evaluation artifact |
| Sector/index and earnings/news strata | NOT TESTED | Verified labels, official index data and publication timestamps not established |
| Full portfolio economics | NOT TESTED | No chronological portfolio simulation with turnover, taxes, drawdown and risk-adjusted metrics |
| 126/252-session prospective maturity | NOT PROVEN | Outcomes not matured/verified |
| Deployed 21/60-session fold adequacy | FAIL / DEFECT | Existing test_size=80 leaves fewer than five test origins; do not weaken sample criteria |
| Independent historical metric recomputation | NOT TESTED | No rights-cleared scorecard to recompute |
| External human review | NOT PERFORMED | No independent reviewer engaged |
| Predictive superiority / 100% accuracy | NOT PROVEN | No powered, untouched, independently recomputed evidence |

## Next actions and residual risk

1. Correct the stale SHA fixture only on the isolated reviewed PR branch; require exact-head CI before any merge consideration. No deployment without explicit approval.
2. Retry TejHQ source status/action availability on the next hourly run. Trigger only once if a newer trading date is directly verified.
3. Keep historical collection blocked unless the existing rights gate permits it; do not change authorization or access restricted/chargeable data.
4. Keep the deployed 21/60 fold-size defect recorded; propose a separate research patch, do not deploy.
5. Run opening-gap checks only after the exchange open, using verified open/previous-close values and forecasts frozen before the opening.
6. Continue scenario, benchmark, calibration, bootstrap, Holm and portfolio-economics work only where permitted, timestamped data and frozen evaluation inputs exist.

Residual risks: stale shadow source date and ledger; unavailable action feed; rights-gated historical holdout; zero matured candidate denominator; untested scenario strata; deployed fold-size defect; public ingress exposure; no external human review. Overall completion remains **PARTIAL / NOT ACCEPTED**, not 100%.

**Safety invariant:** $0 spend; no authorization request; no restricted/chargeable data; no raw-bar persistence; no merge/deploy; no secrets/DB/security mutation; no trades, broker orders or IPO applications. `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; `NO_TRADE`.
