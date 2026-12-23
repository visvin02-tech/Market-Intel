# 2026-12-23 11:44 IST — MODEL-PROOF surveillance

## Verified engineering
- Main recovery workflow run #1082 / 51253680921: FAILURE.
- Barrier job IDs 158318871184, 158319318765, 158319786633 all completed as jobs but their inner validation suites failed. Barrier 1 and 2 each: 221 passed, 1 failed. Barrier 3: compile=0, import=0, tests=1, api=0.
- Exact failing test: tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes. It compares latest app SHA in the logbook (934af443d0e3ccb8f1d91471351f53c76b9bcfa5) with EXPECTED_APP_SHA, whose PR branch literal is stale 8cb3cd113dd94df99a8ac8cf12649f8c6135974d. Correct fix is PR-head vs deployed-main ancestry validation, not a new hard-coded SHA.
- Final job 158320212214 consolidated b1=false, b2=false, b3=false. Exact diagnostic artifact: https://github.com/visvin02-tech/Market-Intel/actions/runs/51253680921/artifacts/17629940732 ; ZIP SHA-256 407e3c6b4f4f98b5213058258bf3a94baa109ad3dc2f7fc896daea6431f54dcb.
- No unchanged rerun, patch, merge or deploy was performed.

## Data and shadow
- TejHQ terms page revision 2026-11-26: private personal research permitted; raw redistribution prohibited; no exchange licence. Free HF parquet trails by over a month; paid latest-close bulk excluded. API status URL attempted but inaccessible; no source date inferred.
- latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; source date 2026-12-18; 350 ledger events (120 forecasts, 220 gate audits, 10 settlements); no new events; previous structural audit VALID. Matured challenger forecasts 0; 48 comparisons NOT TESTED; accuracy N/A. No trigger or settlement.
- Shadow and historical workflow push filters still target only research/model-proof-framework-2026-12-16. Main activation BLOCKED.

## Render and acceptance
- Main app LIVE deploy dep-dckcbg56e07s73fj0r9g at 934af443d0e3ccb8f1d91471351f53c76b9bcfa5.
- Forecast engine LIVE deploy dep-dce26ogn74is738pe56g at pinned commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Previously referenced research endpoint service ID returned 404; not freshly verified.
- PASS: Render main/forecast deployment identities; prior ledger structural integrity.
- FAIL: main recovery validation #1082.
- BLOCKED: main workflow activation and source freshness/action confirmation.
- NOT TESTED: top-50 monthly/scenario matrix, strict Jan–Jun→July forward test, untouched holdout, independent historical recomputation, date-cluster bootstrap/Holm, portfolio economics.
- NOT PROVEN: predictive superiority and 126/252-session maturity. External human review NOT PERFORMED.
- Residual risks: stale-SHA test defect; exchange-level data rights unconfirmed; insufficient matured shadow outcomes. $0, PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED, NO_TRADE.
