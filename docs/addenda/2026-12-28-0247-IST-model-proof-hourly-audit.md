# MarketIntel model-proof hourly audit — 2026-12-28 02:47 IST

**Scope:** Read-only control-loop audit and append-only documentation. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0. No restricted/chargeable data, raw bars, authorization request, secret access, DB/security mutation, merge, deployment, broker activity or live execution.

## Repository and deployments
- Main commit inspected: `c1da3bb909d896f7709c7dc2612a4f71336a27e1`; recovery workflow run `52143669600`.
- PR #155 was previously verified CLOSED/MERGED on 2026-12-21, head `68a65bb20c65750968db17ce7167c6ce9492a539`, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. No merge action this run. PR #186/#187 state not freshly refreshed.
- Forecast Render deploy `dep-dce26ogn74is738pe56g` remains LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main deploy `dep-dckcbg56e07s73fj0r9g` remains LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No deployment action.

## Fresh recovery diagnosis
- Run `52143669600` concluded FAILURE. All three barrier jobs completed SUCCESS as jobs, but each exported `false`; final aggregation correctly failed.
- Artifact `17989771402`, 7,066 bytes, SHA-256 `c58acbc288235c51067eaf5453c0704baddcc14f8e5801e91f60c726c3e2e346`.
- Artifact test log: 221 passed, 1 failed. Sole failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. The test compares latest app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` in the logbook with stale workflow expected SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` in `.github/workflows/production-live-acceptance-smoke.yml`. Compile/import/API checks succeeded. This is a deterministic fixture/workflow mismatch, not a runner transient. Do not repeat unchanged run; repair only on a reviewed branch and require exact-head CI. No source changes made.

## Shadow ledger and freshness
- `latest_run.json` on main and research branch agrees: completed `2026-12-20T20:18:54.038604Z`; source trading date `2026-12-18`; 350 events (120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT); zero new events; ledger VALID; 10/10 symbols loaded; raw market data persisted=false. latest_run blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; ledger blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`.
- Last independent structural audit SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`, PASS_LEDGER_INTEGRITY / zero errors and mismatches (carried forward, not rerun this turn). Structural integrity is not accuracy certification.
- Candidate scorecard remains zero matured / zero eligible; directional accuracy N/A, not 0%. Prior 252-session diagnostic was 1/10 (10%) directionally correct, balanced accuracy 10%, AUC 0.04, Brier skill -35.97%, return MAE 0.348667 vs zero MAE 0.291201; LOW_POWER_NOT_PROVEN, not confirmatory.
- TejHQ status endpoint `https://api.tejhq.dev/v1/status` was attempted through public web retrieval and remained inaccessible. Current trading date and action feed are BLOCKED/UNKNOWN; do not infer absence of corporate actions. Trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`; no trigger update or dispatch.
- TejHQ terms revision 2026-11-26 fetched at https://tejhq.dev/data-terms: no NSE/BSE/NSE Indices licence; personal-use-only; exchange terms apply independently; raw-data redistribution prohibited. No new dataset access.

## Opening/scenario validation
- 02:47 IST is pre-open; opening-gap score NOT TESTED. No prices inferred.
- Monthly/regime scenario matrix, Jan–Jun to July strict forward test, symbol-level pooled accuracy, date-cluster bootstrap and Holm inference on matured forecasts remain NOT TESTED / NOT POWERED. Sector/index strata NOT TESTED where verified labels/data are absent.
- 126/252 outcomes NOT MATURED / NOT PROVEN. Deployed API 21/60 fold-size defect remains open; do not weaken sample thresholds. External human review NOT PERFORMED.

## Acceptance matrix
- PASS: deployment identity; latest_run metadata and raw-data-persistence flag; barrier job execution; artifact retrieval and root-cause diagnosis; terms revision verification.
- FAIL: recovery final aggregation due stale expected-SHA fixture.
- BLOCKED: TejHQ current trading date/action feed; strict historical holdout under closed rights gate; new shadow trigger/settlement pending verified newer date.
- NOT TESTED: opening-gap metrics (pre-open), scenario coverage, full portfolio simulation, fresh independent metric recomputation, external human review.
- NOT PROVEN: predictive superiority, 100% accuracy, confirmatory cohort accuracy, medium/long-horizon maturity.

## Next action and residual risk
- Correct stale SHA expectation on an isolated reviewed branch; do not merge or deploy without explicit approval. Require deterministic tests and exact-head recovery pass.
- Retry TejHQ status/actions next run; trigger only after a newer trading date is directly verified using current blob SHA.
- Historical acceptance requires lawful source-rights clearance and untouched chronological validation; 126/252 acceptance requires actual maturity. Every decision remains NO_TRADE.
