# MarketIntel MODEL-PROOF hourly audit — 2026-12-28 09:41 IST

**Disposition: PARTIAL / NOT ACCEPTED.** Read-only control-loop inspection at 09:41:42 Asia/Kolkata. $0 spend; `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; every decision `NO_TRADE`. No credentials or environment values read, no authorization requested, no restricted/chargeable source accessed, no raw market bars downloaded or persisted, no merge, deployment, trigger update, secret/DB/security mutation or investment execution.

## Repository, PR and deployment identity

- Repository: `visvin02-tech/Market-Intel`; default branch `main`.
- Latest main commit found by descending commit search: `076fa7b8de86c0997588e0fab8c04a2f96638d8d` (07:49 IST logbook follow-up); preceding logbook commit `2c940b0fd8776ae00ea98bfd0035cd096c6e3350`.
- PR #155 is CLOSED/MERGED at `731d98fdc8abfc8931c1b5adb33c666826143126`; head `68a65bb20c65750968db17ce7167c6ce9492a539`; branch `research/model-proof-framework-2026-12-16` still exists. No new workflow runs were returned for that exact branch head in this check.
- Render forecast service `srv-dcai65p7lnhs73bkr7ng`: deployment `dep-dce26ogn74is738pe56g`, status LIVE, exact engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Render main service `srv-dc7rcbvlk1mc73fk1j1g`: deployment `dep-dckcbg56e07s73fj0r9g`, status LIVE, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Render service configuration confirms free plan; no deployment or environment-variable read/write occurred. Both services expose `0.0.0.0/0` ingress; this is a pre-existing security residual, not changed in this run.

## Latest recovery workflow — exact diagnosis

- Workflow: `MarketIntel three-barrier recovery checks`; workflow ID `437936760`; run [52208834758](https://github.com/visvin02-tech/Market-Intel/actions/runs/52208834758), main head `076fa7b8de86c0997588e0fab8c04a2f96638d8d`.
- All three barrier jobs completed as jobs but each reported `passed=false`; final aggregation failed. Barrier 3 diagnostics artifact [18014528545](https://github.com/visvin02-tech/Market-Intel/actions/runs/52208834758/artifacts/18014528545), ZIP SHA-256 `710174e0669d9d3c24240909f6678e3195c1658de6a4029c3c66852d07586fa9`.
- Retrieved diagnostic test log: **221 passed / 1 failed**. Sole failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`.
- Exact mismatch: logbook's latest deployed app SHA is `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`; workflow expression still hard-codes PR app SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. Assertion at `tests/test_production_smoke_sha.py:15` expects the latest deployed app SHA to appear in `EXPECTED_APP_SHA`. This is a deterministic stale-fixture mismatch, not a dependency/network/transient runner problem. No unchanged rerun; no fixture edit or merge was made.
- Compile and import checks passed (`compile=0`, `import=0`); full pytest failed only on the SHA fixture. The diagnostics artifact is test/log output only; no market data was included.

## Shadow, source freshness and opening check

- Re-read research branch `data/shadow/latest_run.json`: source trading date `2026-12-18`; completed `2026-12-20T20:18:54.038604Z`; 10/10 symbols; 350 events (120 forecasts, 220 gate audits, 10 settlements); zero new events; recorded ledger status `VALID`; raw market data persisted=false.
- Latest-run blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; ledger blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`; model code hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`; engine SHA remains `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- The 07:49 recorded structural audit was not freshly recomputed in this run. It is a hash/event-integrity check, not an accuracy certificate. Candidate matured directional denominator remains 0: directional accuracy **N/A (0/0)**, not 0%. The isolated prior AXISBANK 252-session diagnostic remains 10% (1/10), PRELIMINARY / LOW POWER and adverse.
- Attempt to retrieve `https://api.tejhq.dev/v1/status` through web retrieval failed. Current source trading date and corporate-action feed remain BLOCKED/UNKNOWN; do not infer no action. Trigger file remains unchanged; no new shadow run was triggered because a newer trading date was not verified.
- Opening-gap check at 09:41 IST: **BLOCKED / NOT TESTED**. No verified opening/previous-close pair and no verified current pre-open frozen prediction set were available in this run. No gap or accuracy was inferred. Individual stock 2.0% threshold was therefore not evaluated.
- Public TejHQ terms page was freshly searched: last updated 2026-11-26; documents free keyless status/OHLCV/snapshot/actions endpoints, rate limits and personal/research-use restriction; TejHQ says it holds no NSE/BSE exchange licence. Exchange reuse rights remain unconfirmed. No key or paid endpoint was used.

## Acceptance matrix — 09:41 IST

| Gate | Status | Evidence / residual issue |
|---|---|---|
| PR #155 merged identity | PASS | Merge SHA recorded; research branch remains separate |
| Forecast engine deployment identity | PASS | Render LIVE at pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` |
| Main app deployment identity | PASS | Render LIVE at SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` |
| Recovery workflow final acceptance | FAIL | Run `52208834758`; 221 passed / 1 stale-SHA assertion failed |
| Shadow ledger structural integrity | PASS (recorded, not freshly recomputed) | 350 events; latest recorded audit valid |
| Candidate directional accuracy | NOT PROVEN | 0/0 matured eligible calls; N/A |
| TejHQ current date/action feed | BLOCKED | Status endpoint retrieval failed; actions unknown |
| New shadow run | BLOCKED / NOT TRIGGERED | No newer source date verified; trigger unchanged |
| Opening-gap accuracy | BLOCKED / NOT TESTED | No verified opening data and no verified pre-open frozen cohort available |
| Historical strict holdout | BLOCKED | Existing rights gate; no bypass |
| Scenario matrix / sector / news strata | NOT TESTED | No complete licensed, timestamped evaluation artifact |
| Full portfolio economics | NOT TESTED | No full chronological constrained portfolio backtest |
| 21/60-session deployed fold adequacy | FAIL / DEFECT | Hard-coded test_size=80 leaves fewer than five test origins |
| 126/252-session maturity | NOT PROVEN | Outcomes not matured/verified |
| Independent historical metric recomputation | NOT TESTED | No rights-cleared historical scorecard to recompute |
| External human review | NOT PERFORMED | No independent reviewer engaged |
| Predictive superiority / 100% accuracy | NOT PROVEN | No powered, untouched, independently recomputed evidence |

## Next actions and residual risk

1. Correct the SHA fixture only through an isolated reviewed change and exact-head CI; do not deploy or merge without explicit approval.
2. Retry status/action availability next run; trigger at most once only after a directly verified newer source date.
3. Keep historical data collection blocked unless the existing rights gate permits it; do not change authorization flags or access chargeable data.
4. Keep opening-gap scoring blocked until both verified open/previous close data and frozen pre-open predictions are available.
5. Preserve the deployed 21/60 fold-size defect; minimum sample rules remain unchanged.

Residual risks: stale shadow source date/ledger; unavailable action feed; no matured candidate denominator; rights-gated holdout; missing scenario and opening-gap coverage; fold-size defect; public ingress exposure; no external human review. Overall completion remains **PARTIAL / NOT ACCEPTED**, not 100%.

**Safety invariant:** $0 spend; no authorization request; no restricted/chargeable data; no raw-bar persistence; no merge/deploy; no secret/DB/security mutation; no trades, broker orders or IPO applications. `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; `NO_TRADE`.
