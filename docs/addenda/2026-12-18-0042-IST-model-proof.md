# 2026-12-18 00:42 IST — model-proof hourly audit

## Verified repository and deployment state
- PR #155 remains OPEN and UNMERGED. Exact head: `f91745c79e9a69b117163c02b8bc97f13c8e5cbb`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`. PR: https://github.com/visvin02-tech/Market-Intel/pull/155
- Latest PR-head checks inspected: model-proof framework tests run 50124172950 (PASS); public-source India market tournament run 50124172873 (workflow SUCCESS, but external collection skipped by rights gate); forecast smoke 50124173048 (PASS); recovery checks 50124172922 (PASS); IPO smoke 50124172903 (PASS); production acceptance smoke 50124173752 (PASS).
- Model-proof test job 154553968796 completed all steps successfully.
- Render forecast engine remains LIVE at deployed commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`. Main service remains LIVE at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, deploy `dep-dcfrpi6gekts73e5vq40`. No deploy or merge.
- The previously accepted historical tournament 50040612285 remains the last fully executed historical computation evidence: 213,057 observations, independent recomputation with zero errors. This is mechanical reproducibility, not predictive superiority.

## New critical clarification: latest EOD tournament did not collect data
- Run 50124172873 job `core-eod-holdout` passed 9 targeted tests.
- The workflow explicitly read `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`, emitted `BLOCKED_DATA_RIGHTS_REVIEW`, and skipped the external collection/2025-2026 holdout step. This is a deliberate safety gate, not a successful holdout.
- Artifact `marketintel-core-eod-holdout-20261214`, ID 17150060798, SHA-256 `204dd9057139afdc33f88489be13e66426591f73efa90fb690407eff5037ee55`. Artifact contains gate/test evidence, not collected market bars. Evidence: https://github.com/visvin02-tech/Market-Intel/actions/runs/50124172873
- Do not change this gate, request authorization, or access restricted data. The holdout remains BLOCKED.

## Prospective ledger
- Latest `latest_run.json` remains dated 2026-12-16, status RECORDED; 60 forecasts, 160 gate audits, 220 total events, zero settlements, ledger audit VALID, no raw market data persisted.
- Re-fetched JSONL has 220 lines: 60 FORECAST and 160 GATE_AUDIT, zero JSON parse errors. All 60 forecast records carry NO_TRADE. No settlements exist.
- No new trading date inferred. TejHQ status endpoint could not be retrieved through the available public lookup; no trigger was written. Current source freshness and action completeness remain BLOCKED.

## Current acceptance
- PASS: PR-head deterministic proof tests; forecast and recovery smoke checks; historical tournament mechanical audit from run 50040612285; integrity of the recorded 220-event shadow ledger.
- BLOCKED: latest EOD/2025-2026 external data collection and untouched holdout due explicit data-rights approval gate; current source status and new-date shadow trigger.
- FAIL / NOT ACCEPTED: prior predictive ablation independent audit (73 errors); previously diagnosed bootstrap schema mismatches and overlapping target-window defect remain uncorrected.
- NOT PROVEN: predictive superiority; 252-session candidate remains only 10 OOS observations, below the 30-observation floor and worse than its reported baseline.
- NOT TESTED / incomplete: full portfolio simulation, sector/index tests without verified licensed inputs, full cost/turnover/drawdown validation, independent external human review. Long-horizon prospective outcomes not matured.
- All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No paid services, credentials, restricted data, merge, deployment, raw-data persistence, or trading. Every decision NO_TRADE.

## Source rights review
- TejHQ terms last updated 2026-11-26 state personal research/backtesting/paper shadow is permitted, raw data redistribution is prohibited, and TejHQ has no NSE/BSE/NSE Indices licence or written exchange clarification. The MIT licence applies to code, not market data.
- Keyless API supports OHLCV, snapshots, actions and status; adjusted-price and symbol-history API endpoints require a free key. No key requested or used.
- Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://huggingface.co/datasets/tejhq/indian-markets ; https://tejhq.dev/keys
- Next actions: continue only deterministic/offline tests and permitted personal-research checks; fix ablation auditor schema mapping and target-window truncation on the research branch; rerun only after regression tests; preserve the rights gate and NO_TRADE.
