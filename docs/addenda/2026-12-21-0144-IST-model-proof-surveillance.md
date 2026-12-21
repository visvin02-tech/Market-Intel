# MarketIntel model-proof surveillance — 2026-12-21 01:44 IST

**Scope:** Read-only repository, CI, Render deployment and public-source review. No raw market data downloaded or retained; no merge, deploy, secret/config/DB/security change, rights bypass, spend or investment execution.

## Repository and CI state

- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) remains OPEN / UNMERGED. Exact inspected head: `aab31356e303756d531725a5ad8d71b898d1546b`; base/main SHA: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Latest three-barrier recovery workflow [50668065839](https://github.com/visvin02-tech/Market-Intel/actions/runs/50668065839): all three barriers and final status PASS.
- Model-proof tests [50668065837](https://github.com/visvin02-tech/Market-Intel/actions/runs/50668065837) and challenger tests [50668065829](https://github.com/visvin02-tech/Market-Intel/actions/runs/50668065829) completed successfully.
- Historical tournament wrapper [50668065831](https://github.com/visvin02-tech/Market-Intel/actions/runs/50668065831), job 156345604604: bounded tests and rights check PASS; actual collection and strict holdout step SKIPPED because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. This is not a historical validation pass.
- Production acceptance smoke [50668065818](https://github.com/visvin02-tech/Market-Intel/actions/runs/50668065818), job 156345605026, failed because main application `/api/forecast-engine/health` returned HTTP 503 `FORECAST_ENGINE_UNREACHABLE` with upstream read timeout. No unchanged retry or threshold weakening performed.
- Recent source-refresh and health-monitor workflows on main (runs 50672699219, 50671072936, 50669297714, 50668325186) completed success; these do not establish predictive accuracy.

## Prospective ledger and accuracy evidence

- `data/shadow/latest_run.json` blob SHA: `fc2aefd00bcd3d57342e504faf45212f41b46501`. Latest source date remains 2026-12-18; latest run completion 2026-12-20T12:23:02.783588Z; pinned engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model code hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`.
- Ledger blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT. Independent audit blob `8344710f20407a649c412d50df4c778adeada987` reports PASS_LEDGER_INTEGRITY, zero errors and zero reconstruction mismatches; ledger SHA-256 recorded by audit: `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only, not accuracy certification or human review.
- Candidate scorecard blob SHA: `df5c7340456d4af84aebcf594d08349082f2f6b4`. It reports zero matured candidate forecasts and all 48 comparisons `NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS`. The 10 settlements remain linked to earlier forecasts without challenger payloads; no reassignment is permitted. Candidate directional accuracy is N/A, not 0%.
- A distinct 252-session AXISBANK GATE_AUDIT contains a low-power diagnostic: 10 OOS forecasts / two folds; recorded accuracy 10% (1/10), balanced accuracy 10%, ROC-AUC 0.04, Brier 0.379142 versus 0.278839 baseline (Brier skill -35.97%); return MAE 0.348667 versus zero-return MAE 0.291201. It is marked LOW_POWER_NOT_PROVEN, USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED, and FAIL_OR_INCONCLUSIVE. This single-symbol diagnostic is not pooled challenger accuracy or confirmatory historical proof; treat as adverse preliminary evidence.
- Scorecard code review found zero-pair result cells currently expose n=0/date_clusters=0 and status but omit explicit directional-accuracy numerator/denominator, coverage, abstention and null metric fields. This is a reporting completeness defect; no scorecard values were fabricated or frozen forecasts changed in this run. Next engineering change should add explicit `N/A`/null zero-sample fields and coverage accounting, then test positive and zero-sample paths.

## Render deployment

- Read-only Render service inspection confirms forecast engine service `srv-dcai65p7lnhs73bkr7ng` has live deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No secrets or environment values were read. The research branch is not deployed.

## Public source and rights review

- Fresh official NSE research-data list (PDF dated 2025-07-28) distinguishes freely available first-basket data from a separate first-basket **voluminous data (>2GB; chargeable)** category. Daily security-wise OHLC/turnover reports and historical index data are listed among public first-basket resources, while bulk historical EOD data is separately listed in the >2GB chargeable category. Therefore do not infer that the complete 2010–2026 top-50 dataset is free merely because selected daily reports are free. Source: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf
- NSE Data for Research page, updated 2026-11-04, says research data is for approved projects and strictly academic/non-commercial; it requires a data-seeking request. No application or access request was made. Source: https://www.nse.in/static/research/initiatives-data-for-research
- SEBI Circular 2024/178 dated 2024-12-20 establishes the research/analysis data-sharing policy: https://www.sebi.gov.in/legal/circulars/dec-2024/policy-for-sharing-data-for-the-purpose-of-research-analysis_90088.html
- TejHQ dataset documentation confirms the API status route is keyless, adjusted prices and symbol history require a free key, bulk current downloads require a paid plan, and exchange reuse rights remain unconfirmed. Terms last updated 2026-11-26 remain personal-use-only. Sources: https://huggingface.co/datasets/tejhq/indian-markets and https://tejhq.dev/data-terms
- Direct `https://api.tejhq.dev/v1/status` retrieval failed in this check. No newer trading date or action-feed completeness was established; trigger `data/shadow/trigger.txt` remains unchanged (`initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`). No new shadow workflow triggered.

## Acceptance and next actions

- Engineering bounded checks: PASS.
- Ledger structural integrity: PASS (audit only).
- Candidate directional accuracy: NOT TESTED / N/A (0 matured candidate pairs).
- Historical predictive superiority: NOT PROVEN; prior exploratory Brier skill remains adverse.
- Historical full holdout: BLOCKED by the unchanged rights gate.
- Scenario coverage, sector/index tests and full portfolio economics: NOT TESTED.
- 126/252 prospective outcomes: NOT MATURED / NOT PROVEN.
- External human review: NOT PERFORMED.
- Deployed 21/60-session test-fold defect remains recorded; do not lower minimum sample requirements.
- Next: fix zero-sample accuracy reporting on research branch; diagnose the upstream health timeout separately; recheck source status and actions next run; only use explicitly free NSE daily files where terms/coverage can be verified. Keep all outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0; NO_TRADE.
