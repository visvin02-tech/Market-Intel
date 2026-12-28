# MarketIntel model-proof control-loop — 2026-12-28 13:41 IST

**Scope:** Read-only audit plus isolated CI-fixture repair. No production deployment, merge, raw market-data access, paid/restricted source, secret/DB/security change, rights bypass or trading action.

## Exact findings

- Main HEAD audited: `8893122319e8e8123cd8b523fe60ed7e948eccd9`.
- PR #155: CLOSED / MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; research head remains distinct from production.
- Render forecast engine LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main app LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Recovery workflow [52237752530](https://github.com/visvin02-tech/Market-Intel/actions/runs/52237752530): barrier 1, 2 and 3 jobs each completed successfully as jobs, but each reported its validation result false; final aggregation correctly failed. Diagnostic artifact 18027570327 SHA-256 `679bf156e97296f19b4fa7b6afa91d7819209ce9c29ec06635bda0d3b91a78d2`.
- Diagnostic test result: **221 passed, 1 failed**. Exact failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. Workflow expected PR deployment SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while latest logbook and live Render app SHA are `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. This is a stale expected-SHA fixture; compile, imports and API checks passed.
- Diagnostic artifact internal test log SHA-256 `4f9cf11e6b4df117a623e11467091225aff505090247066b59b683a04ec21382`.

## Isolated repair

Created branch `research/fix-live-smoke-expected-app-sha-2026-12-28` from main HEAD `8893122319e8e8123cd8b523fe60ed7e948eccd9`. Updated only the PR expected-app-SHA literal in `.github/workflows/production-live-acceptance-smoke.yml` from `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` to verified live app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.

Patch commit: `01bf2f0ddd8d90c1102e02250a6bbedc5ad58c53`.
No production deployment or merge. No matching Actions run was visible at the time of this record; patch validation remains **PENDING / NOT TESTED**. No new PR opened and no production change requested.

## Shadow and model evidence

- Latest shadow source date: `2026-12-18`; last run `2026-12-20T20:18:54.038604Z`; 350 events (120 forecasts, 220 gate audits, 10 settlements), no new events; structural audit status VALID.
- Candidate matured eligible forecasts: 0; directional accuracy N/A (0/0), coverage 0%. This is not 0% accuracy and not a pass.
- AXISBANK 252-session diagnostic: directional accuracy 10% (1/10), balanced accuracy 10%, Brier 0.379142 vs baseline 0.278839, AUC 0.04, return MAE 0.348667 vs zero-return MAE 0.291201. LOW_POWER_NOT_PROVEN / adverse diagnostic; source/action adjustments not independently authenticated.
- Historical strict holdout remains BLOCKED by existing source-rights gate. Scenario matrix, opening-gap evaluation, sector/index strata and full portfolio simulation remain NOT TESTED. 126/252 prospective maturity NOT PROVEN. External human review NOT PERFORMED.
- TejHQ status/action freshness remains unverified; no newer trading date confirmed, so no trigger update or shadow dispatch.

## Acceptance and residual risk

| Gate | Status |
|---|---|
| PR #155 merge identity | PASS |
| Render deployment identity | PASS |
| Shadow ledger recorded structural audit | PASS (structural only) |
| Recovery workflow | FAIL (221/1; stale SHA) |
| Isolated SHA-fixture patch | PENDING / NOT TESTED |
| Candidate prospective accuracy | NOT PROVEN (0/0) |
| Historical strict holdout | BLOCKED (rights) |
| Scenario/opening-gap/portfolio tests | NOT TESTED |
| 126/252 prospective outcomes | NOT PROVEN |
| External human review | NOT PERFORMED |

Overall **PARTIAL / NOT ACCEPTED**. All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend. Every decision NO_TRADE.

Next: wait for branch CI; inspect the exact run and require the full test suite to pass before proposing review. Do not merge or deploy without explicit approval. Keep source rights and minimum-sample thresholds unchanged.
