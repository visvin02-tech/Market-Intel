# MarketIntel model-proof surveillance addendum — 2026-12-18 07:40 IST

## Exact repository and deployment state
- PR #155 remains OPEN / UNMERGED. Exact research head: `99258f1b9cfd35f196d877518e8382f8b3a20767`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Exact-head workflow run set: [50198835575](https://github.com/visvin02-tech/Market-Intel/actions/runs/50198835575) recovery PASS; [50198835560](https://github.com/visvin02-tech/Market-Intel/actions/runs/50198835560) IPO smoke PASS; [50198835580](https://github.com/visvin02-tech/Market-Intel/actions/runs/50198835580) model-proof tests PASS; [50198835640](https://github.com/visvin02-tech/Market-Intel/actions/runs/50198835640) tournament workflow SUCCESS; [50198835567](https://github.com/visvin02-tech/Market-Intel/actions/runs/50198835567) forecast smoke PASS; [50198835638](https://github.com/visvin02-tech/Market-Intel/actions/runs/50198835638) production acceptance PASS.
- Tournament run 50198835640 step "Collect official EOD and evaluate strict 2025-2026 holdout" was SKIPPED after source-rights gate. Job success is not holdout acceptance; holdout remains BLOCKED / NOT TESTED.
- Render deploy inspection: forecast engine LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main application LIVE at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. No deploy/config/security/secret changes.

## PR #160 independent-audit repair
- PR #160 remains OPEN / DRAFT. Before repair head: `eb0724e9ad02c340482638f58946d746d7d0f6c2`; new research-only audit patch commit: `266467894c2ccb7643741eedbf2c8a63467dd8ec`.
- Failed run [50042946568](https://github.com/visvin02-tech/Market-Intel/actions/runs/50042946568) generated 643,752 derived rows / 72 metric groups; the independent audit failed with 73 errors. Logs show experiment generation passed and independent recomputation failed.
- Code-level diagnosis: the runner stores paired benchmark rows under a shared forecast_id (one model forecast is compared against multiple baselines), while the auditor incorrectly required forecast_id uniqueness. The scorecard's bootstrap helper serializes cluster count as `n_date_clusters`, while the independent auditor compared only `date_clusters`; this creates a schema-key mismatch for scored groups. The independent auditor was patched to validate forecast-level invariants across paired benchmark rows and normalize the cluster-count key. This is a diagnostic code repair, NOT a passing audit.
- The patch is on PR #160's research branch only; no merge/deploy. Exact-head workflow evidence for commit 266467894c2ccb7643741eedbf2c8a63467dd8ec was not yet returned at record time; acceptance remains pending. Do not claim that the 73 errors are resolved until the new workflow and independent artifact pass.
- Dataset revision used by prior failed experiment: `36fc5ca4be05034869dd093ff4b765b3fc15c115`; prior manifest hash `01fbcbb825d19474c42a12d8d6dc7d6d7e614391073d9dc6a10edcbf01c8fd68`; failed artifact ZIP SHA-256 `f8f16251249c5ee56c8db41ffd5dbfa2a0bc0343eb7c6ce1043409689b71d762`. Research remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Shadow and source status
- `latest_run.json`: latest trading date 2026-12-16; 60 frozen forecasts, 160 gate audits, 220 events, zero settlements; recorded ledger audit VALID. Independent audit file reports zero errors and ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. This verifies ledger integrity only, not accuracy.
- Trigger file remains `initial-shadow-run-2026-12-16`; no new trigger or settlement made.
- Direct TejHQ status endpoint attempt was inaccessible in this run. Current TejHQ documentation (crawled 2026-12-18) says keyless access covers status, OHLCV, snapshots and corporate actions; a free key is required for adjusted-price and symbol-history endpoints. No key requested or used. The public dataset README says parquet history trails the API by more than a month and excludes the previous month's rows. Terms last updated 2026-11-26: personal research/backtesting/private shadow permitted; raw-data publication/redistribution prohibited; TejHQ has no NSE/BSE licence; MIT covers code, not market data. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://tejhq.dev/keys ; https://huggingface.co/datasets/tejhq/indian-markets .
- Source refresh run [50203009595](https://github.com/visvin02-tech/Market-Intel/actions/runs/50203009595) was SUCCESS but its adapter-refresh step was SKIPPED because MARKETINTEL_API_TOKEN was missing. It is a successful no-op, not ingestion. No secret inspected or changed.

## Acceptance matrix
- Engineering tests / smoke on PR #155 exact head: PASS.
- Historical mechanical reproducibility: prior PASS; not a predictive-skill certificate.
- Historical EOD holdout: BLOCKED / NOT TESTED by source-rights gate.
- Original predictive ablation: FAIL (73 audit errors); PR #160 audit repair awaiting exact-head rerun.
- Shadow ledger integrity: PASS; predictive accuracy not certified; zero settlements.
- Source freshness: BLOCKED; current TejHQ status not retrieved.
- Predictive superiority: NOT PROVEN. The 252-session diagnostic remains LOW_POWER_NOT_PROVEN (10 OOS forecasts) and is not a deployed API horizon.
- Full portfolio economics: NOT TESTED. Sector/index tests: NOT TESTED where verified official index/sector inputs absent.
- External human review: NOT PERFORMED.
- Prospective long horizons: NOT MATURED / NOT PROVEN.
- All decisions NO_TRADE; $0 spend; no authorization request, restricted data, merge, production deployment or investment execution.

## Next actions
1. Verify the workflow triggered by PR #160 audit patch; inspect logs and independent artifact, do not rerun unchanged failures.
2. If errors remain, inspect exact error records before another patch.
3. Continue source status checks; only trigger once for a newly confirmed TejHQ trading_date using current blob SHA.
4. Keep EOD holdout blocked until rights gate changes through authorized means; do not bypass.
5. Maintain frozen forecasts and settle only with complete adjusted-price and corporate-action evidence.
