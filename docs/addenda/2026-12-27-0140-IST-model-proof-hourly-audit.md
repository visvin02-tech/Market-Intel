# MarketIntel MODEL-PROOF hourly audit — 2026-12-27 01:40 IST

## Scope and safety
- Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Spend: $0. No paid endpoint, subscription, trial, key, credential, additional NSE authorization, restricted data or rights bypass was used or requested.
- No raw market bars were downloaded or retained. No PR merge, deployment, secret/config/security change, DB migration, trading, IPO application or investment execution occurred. Every decision remains NO_TRADE.

## Repository identity
- Repository: https://github.com/visvin02-tech/Market-Intel
- Main HEAD at audit start: `e980a4423ca99f1d5a725072bc90e8c520edda28`; fetched from the main commit history.
- Research branch `research/model-proof-framework-2026-12-16` HEAD: `3beb34a3f48d3d7a56c6074643cba7d8cff4fa94`.
- PR #155: CLOSED/MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; PR head `68a65bb20c65750968db17ce7167c6ce9492a539`. No merge was performed in this run.

## Render deployment identity
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: latest deployment `dep-dce26ogn74is738pe56g`, LIVE at exact required commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: latest deployment `dep-dckcbg56e07s73fj0r9g`, LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Read-only service/deployment metadata was inspected. No environment values or secrets were read.

## Recovery workflow — exact diagnosis and correction to prior note
- Main recovery run: [51995255565](https://github.com/visvin02-tech/Market-Intel/actions/runs/51995255565), head SHA `e980a4423ca99f1d5a725072bc90e8c520edda28`; completed 2026-12-26 19:14 UTC / 2026-12-27 00:44 IST.
- Barrier 1 and Barrier 2 each ran 222 tests: 221 passed, 1 failed. The sole failure was `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`: the deployed app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` is not present in the workflow's pull-request SHA expression, which still contains `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- Barrier 3: compile=0, import=0, tests=1, api=0. The API route-contract assertion PASSED (`api=0`); pytest failed on the same stale-SHA test. The earlier 00:41 addendum's statement that the route-contract assertion failed was incorrect; this entry corrects it without rewriting the prior record.
- Barrier jobs have job-level conclusion SUCCESS because failures are captured with continue-on-error; their explicit `passed=false` outputs are authoritative. The final aggregator correctly failed because all three barrier outputs were false.
- No unchanged retry was started.
- Barrier-3 diagnostics artifact ID `17929359257`; ZIP SHA-256 `c3dbf0d61be3c81649f636dcff50930615e32794e536f56a59ba16e4a0f524e5`; artifact contains diagnostics only, no market bars.
- Exact workflow logs: [run 51995255565](https://github.com/visvin02-tech/Market-Intel/actions/runs/51995255565).

## Shadow ledger and source status
- Research branch files were fetched and compared with main:
  - `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
  - `data/shadow/shadow_predictions.jsonl` blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`.
  - `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`.
  - `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`.
  - `data/shadow/trigger.txt` blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`; content remains `initial-shadow-run-2026-12-16`.
- Latest recorded run remains 2026-12-20T20:18:54Z; latest trading date 2026-12-18. Ledger: 350 events = 120 forecasts + 220 gate audits + 10 settlements. Latest event timestamp 2026-12-20T12:23:02.691089Z. No new ledger event or settlement was added.
- Stored independent audit reports `PASS_LEDGER_INTEGRITY`, 0 errors, 0 input reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`; this stored audit was not rerun in this turn and does not certify predictive accuracy.
- Challenger scorecard remains `NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS`: 0 matured candidate forecasts; predeclared family size 48; directional accuracy, confidence intervals and benchmark comparisons are null/NOT TESTED. Therefore prospective directional accuracy is NOT CALCULABLE, not 0%.
- Fresh retrieval of `https://api.tejhq.dev/v1/status` via the public web route returned an internal retrieval error; a follow-up exact endpoint search returned no indexed result. Current source trading date and action-feed completeness remain BLOCKED/unknown. No inference of no corporate action, no trigger edit and no run dispatch were made. Sunday 2026-12-27 is not an NSE/BSE session; opening-gap scoring is NOT TESTED.

## Stored candidate-validation diagnostics — descriptive only
The following are unweighted means across per-symbol `candidate_validation_v3` GATE_AUDIT summaries, not pooled unique forecasts, not independent observations and not prospective matured accuracy. Source provenance on these records is `USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED`.

| Horizon | Audit records | Mean directional accuracy | Mean balanced accuracy | Mean candidate Brier | Mean base Brier | Mean ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|
| 1 session | 20 | 49.45% | 49.56% | 0.2622 | 0.2504 | 0.4903 |
| 5 sessions | 20 | 50.16% | 50.17% | 0.2748 | 0.2504 | 0.4939 |
| 21 sessions | 20 | 46.50% | 46.57% | 0.2850 | 0.2490 | 0.4659 |
| 60 sessions | 20 | 47.00% | 49.54% | 0.2758 | 0.2559 | 0.5054 |
| 126 sessions | 20 | 52.00% | 53.16% | 0.2738 | 0.2624 | 0.5437 |
| 252 sessions | 18 | 40.00% | 36.71% | 0.3188 | 0.3087 | 0.3567 |

- These means are descriptive audit-record averages; no pooled confusion matrix, paired-origin reconstruction, date-cluster confidence interval or Holm-adjusted inference was calculated in this turn.
- Mean Brier is worse than the mean baseline Brier at every listed horizon. This is counter-evidence to predictive superiority, not a passing result.
- Stored power status is LOW_POWER_NOT_PROVEN for all 21/60/126-session audit records and 18/20 records at 252 sessions; two 252-session records have zero OOS observations. The 1/5-session records are labelled ELIGIBLE_FOR_INDEPENDENT_REVIEW in their audit events, but source provenance and independent predictive recomputation remain unresolved.
- No accuracy result is certified. No trading economics or portfolio profitability is inferred.

## Historical tournament and scenario coverage
- Current workflow `.github/workflows/model-proof-historical-tournament.yml` is present on main. It has a research-branch push filter and `workflow_dispatch`; its run code pins the deployed forecast engine and uses TejHQ's Hugging Face adjusted-price, action and point-in-time universe files at an exact dataset revision. Raw files are placed in `artifacts/model-proof-cache` and the workflow removes that cache before artifact upload.
- The runner labels output `PERSONAL_RESEARCH_ONLY`, `product_cleared=false`, and exchange-level reuse rights `UNCONFIRMED`; the terms page last updated 2026-11-26 permits personal/research use but does not grant NSE/BSE exchange rights. No product, multi-user or redistribution use is permitted. No credentials or NSE authorization are needed or requested for this personal-only path.
- No workflow-dispatch action is exposed by the connected GitHub tool in this run; no manual dispatch or artificial branch push was attempted. No current model-proof historical tournament run or artifact was produced.
- The script itself declares sector validation NOT_TESTED, official index benchmark NOT_TESTED and full portfolio simulation NOT_TESTED. Its historical 2022+ holdout is already inspected in earlier programme runs and is explicitly exploratory, not an untouched confirmatory holdout.
- Monthly Jan–Jun -> Jul and other expanding-month scenario matrix, regime labels, per-symbol x horizon x month coverage register, date-cluster bootstrap, Holm correction, and full portfolio simulation remain NOT TESTED.

## Acceptance matrix
- PASS: main and research branch identities fetched; PR #155 merge state confirmed; forecast engine pinned deployment LIVE; main application deployment LIVE; recovery failure root cause reproduced from job logs; shadow file inventory fetched.
- FAIL: recovery run 51995255565; stale expected deployed SHA in production smoke test.
- PASS (narrow): recovery API route-contract check; compile and import checks in barrier 3. These do not override the pytest failure.
- BLOCKED: current TejHQ status/action-feed freshness; no new trading date verified; no new shadow run or settlement.
- NOT TESTED: current historical model-proof tournament execution; monthly scenario matrix; fresh independent shadow-ledger recomputation; independent predictive metric recomputation; opening-gap scoring (Sunday); full portfolio economics; external human review.
- NOT PROVEN: predictive superiority and all prospective 21/60/126/252-session outcomes until genuine matured settlements and adequate untouched evaluation evidence exist.

## Next actions and residual risks
1. Correct the stale SHA test/workflow contract in a separately reviewed change; preserve event-aware PR behavior and do not weaken assertions.
2. Retry TejHQ status and action feed on the next hourly run. Only change trigger once if a verified source trading date is newer than 2026-12-18.
3. Run the shadow ledger audit after any actual ledger update; never rewrite frozen forecasts.
4. Use the existing historical tournament only for private personal research, exact immutable dataset revision, ephemeral raw cache and derived artifacts. Do not claim it is product-cleared or a confirmatory untouched holdout.
5. Build the independent metric recomputation and scenario matrix without importing the model evaluator/forecast engine; report all baselines, per-symbol results, date-cluster intervals, Holm correction, coverage and abstentions.
6. Preserve the deployed engine defect: hard-coded test_size=80 leaves 21/60-session validation folds below the minimum; do not lower sample criteria.
7. External human review remains NOT_PERFORMED.

## Residual risk
- Exchange-level reuse rights remain unconfirmed.
- Source API/action feed currently unavailable to this retrieval route.
- Candidate audit summaries are not pooled forecasts; overlapping and source-unauthenticated records cannot establish predictive superiority.
- Recovery CI remains red due the stale SHA assertion; API route check itself passed in the latest run.
- Historical and scenario acceptance remain incomplete; external human review has not occurred.
