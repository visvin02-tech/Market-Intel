# MarketIntel model-proof surveillance addendum — 2026-12-18 08:43 IST

## Exact repository and deployment state
- PR #155 remains OPEN / UNMERGED. Exact head at inspection: `ae439bb9dca105d0c8979460df5e84cdf497a594`; main/base: `62c1b52488922173495cfd00c9edd06d38bdc3e2`. PR: https://github.com/visvin02-tech/Market-Intel/pull/155
- PR #159 remains OPEN / DRAFT at `30ce1e51bd945abcce58a2a9920f35e3050e4755`.
- PR #160 remains OPEN / DRAFT. After two research-only changes, exact head is `80857e5027dec5d90c9b1ed1ea35d2832a10b8a9`; preceding commits: `3b79459b761df19434578aa3b06205935c9f85e4` (origin alignment) and `80857e5027dec5d90c9b1ed1ea35d2832a10b8a9` (regression test). No merge or deployment.
- Main remains `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Render read-only deploy inventory: forecast engine LIVE on `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy `dep-dce26ogn74is738pe56g)); main app LIVE on `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` (deploy `dep-dcfrpi6gekts73e5vq40`). No deploy, configuration or security change.

## New exact-head ablation result and repair
- PR #160 ablation run [50207337494](https://github.com/visvin02-tech/Market-Intel/actions/runs/50207337494) completed real-data experiment generation successfully: 643,752 derived rows, 72 metric groups, 20 sampled symbols; exact TejHQ dataset revision `36fc5ca4be05034869dd093ff4b765b3fc15c115`; manifest hash `fcf2ee161e37f3b8a02eb2dbccfaa81b1ee2b8fbfc443e9f8d31eb984798c7d9`.
- Independent audit now reports only one error (down from 73): `OVERLAPPING_TARGET_WINDOWS`. The earlier paired-forecast-ID and bootstrap key mismatches are no longer reported. Audit remains FAIL, not accepted.
- Artifact ID 17188895493; ZIP SHA-256 `c340ab40db7c9ee2c82ede9040aebfbf7ade6ca73830b6f04017e97c94353531`; artifact: https://github.com/visvin02-tech/Market-Intel/actions/runs/50207337494/artifacts/17188895493. Artifact contains derived scorecard/forecast rows and audit JSON only; no raw parquet/bars.
- Independent audit detail: `groups_recomputed=72`, `rows_checked=643752`, `error_count=1`, error `OVERLAPPING_TARGET_WINDOWS`; external human review NOT_PERFORMED.
- Root cause: refit blocks are 63 sessions; forecast origins were horizon-stepped from each fold start. For horizon 5, 63 is not divisible by 5, so the final target window in one fold can overlap the first target window of the next fold.
- Research-only correction: added `non_overlapping_fold_origins()` to align all origins to a single global horizon grid, preserving at least horizon-session separation across refit boundaries. Added regression test spanning consecutive 63-session refit blocks. Commits `3b79459b761df19434578aa3b06205935c9f85e4` and `80857e5027dec5d90c9b1ed1ea35d2832a10b8a9`.
- New exact-head ablation workflow runs [50215646041](https://github.com/visvin02-tech/Market-Intel/actions/runs/50215646041) and [50215654462](https://github.com/visvin02-tech/Market-Intel/actions/runs/50215654462) were QUEUED at inspection. No passing result claimed; await completion and inspect independent artifact before acceptance.

## Exploratory scorecard signal — not a model-proof pass
- Recomputed aggregate summaries from the downloaded derived scorecard: 72 groups; mean Brier skill `-0.01844`, mean log-loss skill `-0.01530`, mean directional accuracy `50.39%`, mean 10-bin ECE `0.05465`.
- Only 1/72 groups had positive Brier skill, and no group had positive log-loss skill. Eleven Holm-adjusted comparisons were below 0.05; all eleven had negative Brier skill (model worse than comparator), not positive edge.
- By horizon, mean Brier skill: 1-session `-0.00233`; 5-session `-0.00831`; 21-session `-0.04468`. This exploratory 20-stock sample signals no incremental predictive edge and deteriorating probability skill at 21 sessions. The overlap audit failure means these results remain exploratory and are not confirmatory. Sample-derived market context is not an official index/sector factor; EOD availability uses an assumed next-session 08:30 IST timestamp.
- No portfolio simulation, turnover, drawdown, execution-cost simulation or prospective confirmation is included. No positive trading-economics claim.

## Additional workflow diagnosis
- PR #160 recovery checks run [50207343978](https://github.com/visvin02-tech/Market-Intel/actions/runs/50207343978) failed because test collection imports `sklearn` but the recovery workflow's requirements install omitted scikit-learn: `ModuleNotFoundError: No module named 'sklearn'`. All three barriers therefore remained false. This is a test-environment dependency defect, separate from the ablation workflow, which installed its own research dependencies successfully. Do not treat the failed recovery workflow as a model failure; add the missing test dependency in the correct CI test dependency path before rerun.
- PR #160 live acceptance smoke run [50207344022](https://github.com/visvin02-tech/Market-Intel/actions/runs/50207344022) failed at `/api/forecast-engine/health` with HTTP 503 `FORECAST_ENGINE_UNREACHABLE` / read operation timed out. This is a transient availability/timeout observation; later PR #155 live acceptance run [50207394464](https://github.com/visvin02-tech/Market-Intel/actions/runs/50207394464) passed against the same deployed application revision. Do not infer persistent outage.
- PR #160 EOD tournament run [50207344054](https://github.com/visvin02-tech/Market-Intel/actions/runs/50207344054) passed targeted tests but explicitly skipped external collection because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; holdout remains BLOCKED / NOT TESTED.
- Latest source refresh [50215496359](https://github.com/visvin02-tech/Market-Intel/actions/runs/50215496359) completed SUCCESS but adapter refresh step was SKIPPED. Successful no-op, not market/news ingestion.

## Prospective shadow and source freshness
- Re-fetched `latest_run.json`: source date 2026-12-16; 60 forecasts, 160 gate audits, 220 events, zero settlements; ledger audit VALID; raw_market_data_persisted=false; trading_authorized=false; pinned engine hash `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Re-fetched JSONL: 220 lines, 60 FORECAST, 160 GATE_AUDIT, zero JSON parse errors, zero SETTLEMENT events. Latest ledger blob SHA `3852cd87733eba6c889f1b343d89709bb49e63f7`; latest_run blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`. This turn did not independently rerun the repository audit script; recorded VALID status is not fresh accuracy evidence.
- Direct public URL https://api.tejhq.dev/v1/status was attempted and returned inaccessible through web retrieval. No newer source trading date inferred; trigger file unchanged; no settlement or corporate-action absence inferred.
- TejHQ terms page freshly searched 2026-12-18, revision 2026-11-26: personal research/backtesting/private shadow permitted; raw data redistribution prohibited; TejHQ has no NSE/BSE/NSE Indices licence; MIT licence covers code, not market data. Keyless status/OHLCV/snapshot/actions are documented; adjusted prices and symbol history require a free key. No key requested or used. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://huggingface.co/datasets/tejhq/indian-markets.

## Acceptance matrix
- PASS: PR #155 deterministic engineering tests and smoke checks on inspected head; historical mechanical recomputation from prior tournament (213,057 observations, zero independent audit errors); recorded shadow-ledger integrity.
- FAIL / NOT ACCEPTED: PR #160 independent ablation audit run 50207337494, one remaining `OVERLAPPING_TARGET_WINDOWS` error; new correction pending workflow/artifact proof.
- BLOCKED / NOT TESTED: untouched external 2025–2026 holdout (rights gate false); current TejHQ source freshness/new-date trigger; action-complete prospective settlements.
- NOT PROVEN: predictive superiority; 21/60/126/252-session official gate capability as previously recorded; long-horizon prospective outcomes not matured.
- NOT TESTED / INCOMPLETE: full portfolio simulation, turnover/drawdown/risk-adjusted economics, verified official sector/index factors, authenticated per-row publication timestamps, external human review (NOT PERFORMED).
- All results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No spend, key/credential request, restricted/chargeable data, raw market data persisted, merge, deployment, secret/configuration/security change or investment execution. Every decision remains NO_TRADE.
- Next actions: inspect queued corrected ablation runs and independent artifact; fix missing scikit-learn in the recovery test dependency path without adding unnecessary production runtime dependency; preserve the EOD rights gate; retry status freshness next cycle; never settle an action window without complete verified adjusted total-return data.
