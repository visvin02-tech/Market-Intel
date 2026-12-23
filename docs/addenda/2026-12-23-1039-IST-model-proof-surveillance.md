# 2026-12-23 10:39 IST — MODEL-PROOF surveillance

## Verified GitHub and workflow evidence
- Current main HEAD fetched through GitHub: 7a67a3b23301f4351d03bce295d815e7df82d1c0.
- Latest push workflow run found for that HEAD: recovery run #1080, run ID 51245763161, conclusion FAILURE: https://github.com/visvin02-tech/Market-Intel/actions/runs/51245763161
- Job IDs 158292849461 (Barrier 1), 158293272174 (Barrier 2), and 158293592316 (Barrier 3) all concluded SUCCESS, but their actual validation suites failed. Barriers 1 and 2 each report 221 passed, 1 failed; the failure is tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes. The assertion expects deployed[-1] to appear in EXPECTED_APP_SHA, but workflow still contains stale PR SHA 8cb3cd113dd94df99a8ac8cf12649f8c6135974d while latest Render main-app deployment is 934af443d0e3ccb8f1d91471351f53c76b9bcfa5. Barrier 3 reports compile=0, import=0, tests=1, api=0. The final consolidation's b1/b2/b3=false values therefore correctly reflect failed inner validation; earlier assumption that only output propagation was defective was incorrect. Do not rerun unchanged.
- Main workflow files fetched at current main still restrict push activation to research/model-proof-framework-2026-12-16: .github/workflows/model-shadow-validation.yml and .github/workflows/model-proof-historical-tournament.yml. PR #170 review/integration remains required. No merge, trigger-file update or deployment was performed.
- Latest main workflow run observed: #1080 / 51245763161. Exact failed test and job logs are linked above.

## Shadow and scorecard evidence
- latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; completed 2026-12-20T20:18:54Z; latest recorded trading date 2026-12-18; source TejHQ keyless EOD; raw_market_data_persisted=false; rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- Ledger: 350 events = 120 FORECAST + 220 GATE_AUDIT + 10 SETTLEMENT; 0 new events and 0 new gate audits. Latest prior independent audit blob SHA 8344710f20407a649c412d50df4c778adeada987; ledger SHA-256 c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f; status PASS_LEDGER_INTEGRITY; errors 0; input reconstruction mismatches 0. This verifies ledger integrity only, not predictive accuracy.
- Challenger scorecard blob SHA 579bdfa624cecb070b95f1cb8b6fd1e4b2af4263. candidate_forecasts_with_matured_settlements=0; unique_forecast_origins=0; family size 48; every comparison remains NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS; directional accuracy and balanced accuracy null; date-cluster bootstrap NOT_TESTED; maturity coverage 0%. Do not convert null to 0% accuracy.
- Shadow forecasts remain immutable. No settlement or new forecast was created in this run.

## Data rights and freshness
- Fresh web retrieval confirms TejHQ terms updated 2026-11-26: personal private research/backtesting/paper use is permitted by TejHQ; raw data redistribution prohibited; TejHQ has no NSE/BSE/NSE Indices licence and cannot grant exchange rights. TejHQ states free Hugging Face history trails the latest close by over a month; latest-close bulk is paid-tier and excluded. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md .
- Direct https://api.tejhq.dev/v1/status remains inaccessible in web retrieval. Search results/documentation do not establish the current source trading_date. No new date or corporate-action absence inferred; no trigger update.
- All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Render
- Forecast engine LIVE, commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636, deploy dep-dce26ogn74is738pe56g.
- Main app LIVE, commit 934af443d0e3ccb8f1d91471351f53c76b9bcfa5, deploy dep-dckcbg56e07s73fj0r9g.
- Research endpoint LIVE, commit 1205f3dc69629eb9095812a8f9da2e5f853024ce, deploy dep-dcidhitbedkc73ego4q0.
- No secrets/environment values accessed and no deploy triggered.

## Acceptance matrix
- PASS: prior PR #168 exact-head CI and PR #169 calibration CI (branch-only); current main commit fetched; Render deployed SHAs verified; prior independent shadow ledger integrity audit.
- FAIL: main recovery validation: production SHA regression test fails in barriers 1 and 2 and in full suite barrier 3. Root cause is stale hard-coded PR SHA in production-live-acceptance-smoke.yml, contradicted by current main-app Render SHA. Repair must test PR base/head/deployment ancestry without hard-coding a stale historical SHA; no patch or rerun performed here.
- BLOCKED: main push activation for shadow and historical workflows pending PR #170 approved integration; current source trading date/action freshness; historical data rights/authorization for exchange-level use remain unconfirmed.
- NOT TESTED: historical top-50 per-symbol/month/regime scenario matrix, Jan–Jun→July strict forward test, untouched confirmatory holdout, fresh independent historical metric recomputation, date-cluster bootstrap/Holm, full portfolio economics, verified sector/index/news strata.
- NOT PROVEN: predictive superiority and prospective 126/252-session maturity. External human review NOT PERFORMED. API 21/60-session test_size=80 fold-size defect remains; do not weaken minimum sample criteria.
- Next action: repair stale SHA assertion and test PR-specific expected SHA vs deployed-main ancestry; rerun only after code changes. Obtain approved PR #170 review before enabling main workflow triggers. Keep TejHQ rights boundary unchanged.
- Residual risk: passing CI or ledger integrity is not forecast-skill evidence. $0; no live execution; NO_TRADE.
