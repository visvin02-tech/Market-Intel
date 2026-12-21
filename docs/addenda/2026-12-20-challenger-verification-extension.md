# 2026-12-20 — challenger verification extension

The prospective challenger implementation was extended after the initial commit:
- The shadow scorecard now reports Brier skill, log loss, ROC-AUC, 10-bin ECE, calibration intercept/slope and calibration-bin diagnostics for candidate and benchmark probabilities.
- The independent shadow-ledger audit now validates the complete four-candidate probability payload, numeric [0,1] bounds, training prior and candidate family version on any new candidate forecast event.
- Added a diagnostic unit test for calibration/discrimination metrics.
- The first GitHub Actions run 50624233714 reached successful completion of setup, checkout, pinned-engine retrieval, dependency installation, existing shadow-ledger tests, and challenger/scorer tests. The live TejHQ fetch/forecast step was still IN_PROGRESS at the last status check; no completion or newly persisted forecasts are claimed yet.
- The 12 deterministic tests were also run locally and passed. The new GitHub workflow test step passed in run 50624233714 before the live data step.
- This remains a research/shadow-only change. No candidate is selected or promoted, no production forecast engine is modified, and NO_TRADE remains mandatory.
