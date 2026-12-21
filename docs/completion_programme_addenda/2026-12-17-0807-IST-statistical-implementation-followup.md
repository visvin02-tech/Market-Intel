# 2026-12-17 08:07 IST — statistical diagnostics implementation follow-up

- Added Holm step-down correction across scored date-cluster tests.
- Added date-cluster paired circular block bootstrap, resampling dates as clusters to preserve same-date cross-sectional dependence.
- Added Diebold-Mariano/Newey-West diagnostic after aggregating loss differentials by forecast date, preventing pseudo-replication across same-date symbols.
- Added balanced accuracy and MCC.
- Added MASE only when a positive row-aligned training-only naive MAE scale is present; otherwise explicitly NOT_TESTED.
- Added tests for date cluster count, Holm correction, DM-HAC date aggregation and MASE gating.
- Workflow 49960989307 Barrier 1 ran 177 tests successfully at earlier PR head d448b4cbd2ca90bcbed64d9bc7735ce2fa9c9676. Final date-aggregated DM-HAC adjustment and observation-count assertion were committed afterward; exact-head CI remains pending/unverified.
- Historical tournament 49960989225 was still running at last inspection. Do not count it as a new accepted scorecard until it completes and artifacts are independently recomputed.
- No prior historical scorecard has been retroactively passed. New statistical metrics require rerunning the same frozen source/data revision.
- Holdout, portfolio economics, verified sector/index, exchange rights, event publication timestamps, and external human review remain BLOCKED/NOT TESTED. Prospective long-horizon outcomes remain BLOCKED / NOT PROVEN until matured.
- Research only, $0 spend, no merge/deployment, no database/secrets change, no restricted data, no trades. All decisions NO_TRADE.
