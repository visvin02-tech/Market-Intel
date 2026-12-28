# MarketIntel model-proof surveillance — 2026-12-28 11:43 IST

**Scope:** Scheduled read-only verification, current public-source screening and append-only evidence recording. No raw market data downloaded or retained; no merge, deployment, secret/config change, rights bypass, spend or investment execution.

## Exact repository and workflow state

- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) is CLOSED / MERGED. Head: `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit: `731d98fdc8abfc8931c1b5adb33c666826143126`.
- Main documentation HEAD observed at start of this run: `0ad68879fd4be7ca4e97cb397db4df7e4fdeb59b`. Research branch remains distinct; do not treat it as deployed.
- Latest recovery runs after the prior audit: [52230170115](https://github.com/visvin02-tech/Market-Intel/actions/runs/52230170115) on `0ad68879` and [52230162362](https://github.com/visvin02-tech/Market-Intel/actions/runs/52230162362) on `d965cca3` both concluded FAILURE. These are automated push-triggered repeats of the unchanged three-barrier workflow after documentation commits; no manual rerun was initiated. The previously retrieved failing job identified the stale SHA assertion; this run did not retrieve fresh job logs for these two runs, so their exact per-job results are NOT TESTED here.
- Research-branch model-proof framework tests, isolated forecast smoke and three-barrier recovery last recorded successful on 21 Dec, including runs 50740896991, 50740896968 and 50740897012. No newer research-branch model-proof success was found in the queried recent run window.
- Historical tournament and prospective shadow workflow definitions are enabled. No new completed tournament/shadow run was identified in the queried recent workflow window.
- Render forecast engine remains LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main app remains LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No deployment performed.

## Shadow evidence and accuracy

- `data/shadow/latest_run.json`: latest source/trading date `2026-12-18`; last completed `2026-12-20T20:18:54.038604Z`; 10/10 symbols, 120 forecasts, 220 gate audits, 10 settlements, 350 total events, zero new events on that recorded run. Raw market data persisted: false. Source status is PERSONAL_USE_ONLY / EXCHANGE_RIGHTS_UNCONFIRMED.
- Independent ledger audit: `PASS_LEDGER_INTEGRITY`, 350 events, 120 forecasts, 220 gate audits, 10 settlements, zero errors, zero input reconstruction mismatches. Ledger SHA-256: `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only, not predictive validation or external review.
- Challenger scorecard: zero matured candidate settlements; eligible directional denominator 0; directional accuracy N/A (0/0), maturity coverage 0%. The 126-session family has zero matured eligible calls and no date-cluster confidence interval. No candidate acceptance.
- Historical 252-session AXISBANK diagnostic remains adverse and low-power: 10 OOS forecasts / two folds; directional accuracy 10% (1/10); balanced accuracy 10%; Brier 0.379142 versus expanding-base-rate 0.278839; ROC-AUC 0.04; return MAE 0.348667 versus zero-return MAE 0.291201; LOW_POWER_NOT_PROVEN / FAIL_OR_INCONCLUSIVE. Source and corporate-action adjustments are not independently authenticated. This is not matured prospective accuracy.
- Opening-gap scoring: NOT TESTED. Scenario matrix, sector/index validation and full portfolio simulation: NOT TESTED. 126/252 prospective maturity: NOT PROVEN. External human review: NOT PERFORMED.

## Public source and rights check

- TejHQ data terms page was freshly checked; it states updated 2026-11-26, personal use is allowed, raw-data redistribution is not, and TejHQ has no NSE/BSE/NSE Indices data licence. Exchange-level rights remain independently unconfirmed: https://tejhq.dev/data-terms.
- Current TejHQ documentation says keyless OHLCV, snapshot, actions and status are available; adjusted prices, delivery and symbol history require a free key, while several other datasets/endpoints require paid Retail/Quant plans. No paid endpoint or credential was used.
- Direct current status URL `https://api.tejhq.dev/v1/status` was attempted through web retrieval and returned an inaccessible/internal error. This does not establish source unavailability to all clients, but no current trading_date or action feed was verified in this run. No trigger update or shadow dispatch was made. Retry next scheduled run.
- All data remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw bars or parquet persisted.

## Acceptance matrix

| Gate | Status | Evidence / reason |
|---|---|---|
| PR #155 implementation merged | PASS | Merge SHA above |
| Render deployment identities | PASS | Live SHAs verified |
| Shadow ledger structural integrity | PASS (recorded audit) | 350 events; zero structural errors |
| Candidate prospective directional accuracy | NOT PROVEN | 0/0 matured eligible calls |
| Historical strict holdout | BLOCKED | Existing source-rights gate; no rights-cleared independent holdout |
| Historical 252-session diagnostic | FAIL / LOW POWER | 10% direction; Brier worse than base rate; unauthenticated source caveat |
| Recovery acceptance | FAIL | Latest two automated runs failed; stale SHA defect previously isolated; fresh per-job diagnosis not run this hour |
| TejHQ freshness / corporate-action status | BLOCKED | Direct status lookup inaccessible; trading_date/actions unknown |
| Opening-gap validation | NOT TESTED | No verified pre-open frozen prediction / price pairs |
| Scenario matrix and monthly forward validation | NOT TESTED | No complete accepted licensed scenario artifact |
| Sector / official index strata | NOT TESTED | Reliable labels and index source not established |
| Full portfolio economics | NOT TESTED | No complete constrained chronological simulation |
| 21/60 deployed fold adequacy | FAIL / DEFECT | Existing deployed test_size=80 gives inadequate test origins |
| 126/252 prospective maturity | NOT PROVEN | Not matured and verified |
| External independent human review | NOT PERFORMED | No reviewer engaged |
| Predictive superiority / 100% accuracy | NOT PROVEN | No powered untouched confirmatory evidence |

**Overall: PARTIAL — NOT ACCEPTED.** No 100% claim. No live trading, orders, IPO application or execution. All decisions remain NO_TRADE. $0 spend; no additional authorization request; no restricted/chargeable data; no merge/deploy; no security, DB or secret changes.

## Next actions and residual risk

1. Diagnose the exact failing assertion on the latest recovery run before any new rerun; do not repeat unchanged failures or weaken criteria.
2. Retry TejHQ status/actions; only trigger one shadow run if a newer trading date is positively verified and the current branch blob SHA is used.
3. Keep strict historical rights gate closed; use only a separately verified rights-compliant source/alternative.
4. Do not claim predictive accuracy until matured eligible outcomes and paired baselines exist; retain 126/252 as NOT PROVEN.
5. Complete scenario/opening-gap/portfolio tests only when verified pre-event forecasts, outcomes, labels and permissible source data exist.

Residual risks: source freshness/actions unknown; no matured candidate accuracy denominator; historical rights gate; adverse low-power diagnostic; scenario and opening-gap coverage absent; deployed 21/60 fold defect; recovery CI failure; no external human review.
