# MarketIntel MODEL-PROOF surveillance — 21 December 2026, 17:39 IST

## Run identity and deployment

- Main SHA: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- PR #155: CLOSED/MERGED; exact head `68a65bb20c65750968db17ce7167c6ce9492a539`; base recorded on PR `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- PR #155 workflow run 50740896972 (historical wrapper), 50740896991 (framework tests), 50740897012 (recovery), 50740896968 (forecast smoke), 50740897109 (production acceptance), 50740897033 (probability challenger), and 50740897056 (IPO smoke): all workflow conclusions SUCCESS. Historical wrapper success is not holdout success; strict data collection step was skipped.
- Main Render service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, service plan Free.
- Forecast Render service `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, service plan Free. No deploy or config change.

## Historical tournament

- Run 50742362682, job 156580304891, `core-eod-holdout`: bounded compile/targeted tests PASS; source-rights check PASS; strict 2025–2026 holdout step SKIPPED because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`.
- Artifact 17412158476, 816 bytes; SHA-256 `eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6`. It is gate evidence only, not backtest output.
- Earlier run 50740896972 likewise skipped the same step; artifact 17412341941 SHA-256 `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`. No rights flag changed and no restricted/chargeable dataset accessed.

## Shadow ledger and candidate evidence

- Main `data/shadow/latest_run.json`: source date 2026-12-18; 350 events = 120 forecasts, 220 gate audits, 10 settlements; zero new events; 0 new gate audits; raw market data persisted=false; source rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED; trading_authorized=false.
- Structural ledger status VALID, zero errors; recorded ledger hash `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only, not forecast certification.
- A 252-session candidate-validation GATE_AUDIT in the ledger is negative and low-power: 10 OOS forecasts across 2 folds; directional accuracy 1/10 = 10.0%; balanced accuracy 10.0%; ROC-AUC 0.04; Brier 0.37914 vs expanding base-rate baseline 0.27884 (Brier skill -0.3597); log loss 0.9760; return MAE 0.3487 vs zero-baseline MAE 0.2912; regression R² -0.4179 and skill vs zero -0.3881. The simplified strategy diagnostic recorded -80.22% compounded versus -27.87% buy-and-hold on those origins, 3 trades, 0% win rate after cost, max drawdown -80.22%. Research power LOW_POWER_NOT_PROVEN; validation decision FAIL_OR_INCONCLUSIVE. Data provenance is explicitly USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED, so these values are diagnostic, not verified TejHQ or exchange-backed evidence and not a population estimate. Do not generalize this one 252-session diagnostic to all horizons.
- Official deployed engine reports 252 sessions NOT_SUPPORTED_BY_DEPLOYED_ENGINE. 126/252 remain diagnostic extensions only. 21/60 fold-size design defect remains open.

## Current source check

- Web search on this run surfaced TejHQ terms updated 2026-11-26 and Hugging Face dataset revision `8b41595`; README says data licence is not granted by the pipeline MIT licence, TejHQ has no exchange licence, and users must check exchange terms before redistribution/commercial use. Dataset mirror is delayed through end of month before last; adjusted tree and whole-file bulk latest-close access have separate key/tier limitations.
- Public status URL `https://api.tejhq.dev/v1/status` was opened but returned an internal access error. No current trading_date or corporate-action feed confirmed; trigger unchanged; no shadow workflow triggered.
- Sources: https://tejhq.dev/data-terms ; https://huggingface.co/datasets/tejhq/indian-markets/tree/main ; https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md ; https://github.com/tejhq/tej-bazaar .

## Research PR inventory

- PR #166 engineering acceptance blueprint: open/unmerged; 3 checks pass, production acceptance smoke failed.
- PR #161 return-regression tournament: open/unmerged; tournament and route smokes pass, three-barrier recovery failed.
- PR #160 predictive accuracy/calibration ablations: open/unmerged; tournament passes, production smoke and recovery checks failed.
- These are research candidates only; none was merged or deployed in this run. Failures were not blindly rerun.

## Acceptance

- Engineering tests and deployment identity: PASS.
- Historical holdout: BLOCKED by closed rights gate.
- 252-session candidate diagnostic: FAIL_OR_INCONCLUSIVE / LOW_POWER_NOT_PROVEN; 10 observations only and provenance unauthenticated.
- Broad per-symbol/horizon/month/regime scenario matrix, date-cluster bootstrap, Holm family, full calibration and portfolio economics: NOT TESTED / not evidenced by current artifacts.
- 21/60 validation design defect: OPEN.
- Prospective ledger integrity: PASS structurally; prospective matured candidate comparisons: 0.
- External human review: NOT PERFORMED. Independent ledger audit is computational only.
- Data boundary: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend. Every decision NO_TRADE.

Next: continue rights-compliant engineering, resolve validation fold design in a research-only patch, obtain verifiable free/public evidence only within permitted personal-use boundaries, and do not label predictive acceptance complete without adequately powered untouched tests.
