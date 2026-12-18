# 2026-12-18 06:39 IST — scheduled model-proof programme audit

## New research work discovered
- GitHub PR #160, “Research: real-data predictive accuracy and calibration ablations”, is OPEN and DRAFT. It proposes a pinned TejHQ revision `36fc5ca4be05034869dd093ff4b765b3fc15c115`, deterministic 20-stock sample from the frozen 50-stock cohort, 1/5/21-session horizons, balanced/unweighted logistic models, fold-local Platt calibration, technical-only versus sample-derived market-context features, three probability benchmarks, a predeclared 72-comparison family, date-cluster bootstrap and Holm correction. PR body explicitly labels the work exploratory, not an untouched confirmatory holdout; EOD publication time is assumed, not source-authenticated; no portfolio simulation or prospective confirmation.
- PR #159 is also OPEN and DRAFT with a narrower earlier version of the predictive-accuracy/calibration ablation. PR #155 remains OPEN and UNMERGED.
- Reviewed PR #160 patches for the runner, independent auditor, tests and workflow. The new auditor imports no forecast/model code and checks provenance, time ordering, target overlap, manifest hashes, Brier/log-loss/ECE, bootstrap and Holm outputs. This is useful independent-audit engineering, but no passing workflow/artifact evidence for PR #160 was established in this run. Therefore it is NOT ACCEPTED yet.
- The ablation's “market context” is computed from the same frozen 20-stock sample (leave-one-stock-out), not an official index or sector series. It must not be described as verified market/sector intelligence.

## Current repository and deployment observations
- PR search returned #155, #159 and #160 as OPEN; #159/#160 are drafts. PR #155 remains the binding model-proof framework branch. Exact latest head SHA for #155 was not exposed by the PR-search response in this run; do not substitute a prior remembered SHA as current.
- Render deployment list independently confirms forecast service `srv-dcai65p7lnhs73bkr7ng` LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy `dep-dce26ogn74is738pe56g`), and main service `srv-dc7rcbvlk1mc73fk1j1g` LIVE at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` (deploy `dep-dcfrpi6gekts73e5vq40`). No deploy, merge, config change or secret access.
- Current PR #155 shadow files re-fetched: latest_run.json blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`; trigger.txt blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. Latest recorded date remains 2026-12-16; 60 forecasts, 160 gate audits, 220 events, zero settlements, ledger audit VALID; trading_authorized=false and raw_market_data_persisted=false. Trigger remains `initial-shadow-run-2026-12-16`.
- The live TejHQ status URL was opened again and returned an access error. Current trading_date and action-feed completeness remain BLOCKED; no trigger or settlement was written.

## Source and rights screening
- Fresh public search on 2026-12-18 reconfirmed TejHQ terms last updated 2026-11-26: individual personal research/backtesting/paper shadow is permitted; raw data cannot be redistributed or served; MIT licence covers the pipeline/SDK code, not market data; TejHQ says it holds no exchange licence and cannot grant NSE/BSE rights.
- TejHQ docs and dataset card say keyless endpoints cover OHLCV, snapshots, actions and status; adjusted prices and symbol history require a free key. No key was requested or used. API docs also warn same-day data can lag until evening and /v1/status is the freshness signal.
- Exact sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://huggingface.co/datasets/tejhq/indian-markets ; https://tejhq.dev/keys ; https://api.tejhq.dev/v1/status (not retrievable through this run's web tool).
- All TejHQ-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No Aswin dataset, Yahoo automated scraping, restricted endpoint, paid service or exchange-rights bypass used.

## Acceptance matrix
- PASS: historical tournament mechanical reproducibility previously recorded (213,057 observations, independent recomputation zero errors); recorded 220-event shadow-ledger integrity; previously passing PR engineering/smoke checks.
- NEW NOT ACCEPTED: PR #160 ablation implementation pending exact-head workflow and artifact evidence; code inspection alone is not acceptance.
- FAIL / NOT ACCEPTED: prior predictive-ablation independent audit remains 73 errors on 643,752 rows (72 bootstrap schema mismatches plus one target-window overlap defect); no unchanged rerun.
- BLOCKED: current source freshness/action completeness; external EOD holdout remains gated by the existing data-rights approval flag. No authorization request or gate change.
- NOT PROVEN: predictive superiority; long-horizon prospective outcomes not matured; 252-session candidate remains underpowered.
- NOT TESTED / INCOMPLETE: full portfolio simulation, official sector/index and macro tests with authenticated point-in-time sources, full turnover/drawdown/risk-adjusted economics, untouched confirmatory holdout, external human review (NOT PERFORMED).
- Current deployed API remains limited to 60 sessions; its fixed test_size=80 creates too few validation origins at 21/60. This is a real defect; minimum sample criteria are not weakened.

## Next actions
1. Obtain exact PR #160 head/workflow evidence and inspect its independent audit outcome; do not infer acceptance from draft PR creation.
2. If the audit still fails, diagnose actual mismatches before any bounded rerun. Preserve the predeclared test family and sample thresholds.
3. Continue PR #155 shadow monitoring; trigger only after a confirmed newer TejHQ trading_date, and settle only with complete adjusted-price and action evidence.
4. Keep the external EOD rights gate closed; continue deterministic/offline testing and document the earliest honest holdout path.
5. Maintain $0 spend, no merge/deploy, no credential/authorization request, no live execution. Every decision remains NO_TRADE.
