# 2026-12-23 12:42 IST — MODEL-PROOF scheduled surveillance

## Fresh repository and PR state
- PR #155 is CLOSED / MERGED at 2026-12-21T06:22:17Z; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. This corrects earlier surveillance statements that described PR #155 as open. The research framework is therefore present in main; the separate workflow activation and production smoke corrections are not thereby approved.
- PR #168 and #169 remain OPEN and unmerged; PR #170 and #171 remain OPEN / DRAFT. Their current heads and exact head CI were not used as deployed code. No PR was merged or marked ready.
- Main application remains LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` (Render deploy `dep-dckcbg56e07s73fj0r9g`). Forecast engine remains LIVE at the required pinned `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy `dep-dce26ogn74is738pe56g`). Research endpoint remains LIVE at `1205f3dc69629eb9095812a8f9da2e5f853024ce` (deploy `dep-dcidhitbedkc73ego4q0`). No secrets or environment values accessed; no deployment triggered.

## Main recovery failure — exact test evidence
- Run #1082 / 51253680921: https://github.com/visvin02-tech/Market-Intel/actions/runs/51253680921
- Barrier 1 job 158318871184 and Barrier 2 job 158319318765 each ran the full suite and failed the same test; Barrier 3 job 158319786633 reports compile=0, import=0, tests=1, api=0. Final consolidation job 158320212214 correctly failed.
- Exact failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. The test extracts the latest logged deployed app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` and requires it to appear in the workflow's `EXPECTED_APP_SHA` expression. The workflow instead hard-codes `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` for pull_request events. The log shows 221 passed / 1 failed in the first two barriers. Barrier 3's independent full suite also fails. This is a stale expected-commit contract in the smoke workflow/test, not a runner installation failure or aggregator-output defect.
- Artifact: https://github.com/visvin02-tech/Market-Intel/actions/runs/51253680921/artifacts/17629940732 ; uploaded artifact ZIP SHA-256 `407e3c6b4f4f98b5213058258bf3a94baa109ad3dc2f7fc896daea6431f54dcb`.
- No unchanged rerun and no assertion weakening. Correct repair should compare PR head identity separately from the actual deployed-main release identity / ancestry; it must not hard-code a stale deployment SHA.

## Workflow activation
- Main `.github/workflows/model-shadow-validation.yml` blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c` still has push trigger only for `research/model-proof-framework-2026-12-16`.
- Historical tournament workflow was inspected in the prior main snapshot and also remains research-branch-only. Main activation is BLOCKED pending an approved workflow change. No trigger file was changed.

## Prospective shadow evidence
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded trading date 2026-12-18; completed 2026-12-20T20:18:54Z; exact engine pin `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; 10/10 symbols loaded; raw_market_data_persisted=false; trading_authorized=false.
- Ledger status VALID: 350 events = 120 forecasts + 220 gate audits + 10 settlements; 0 new events and 0 new gate audits. Prior independent audit blob SHA `8344710f20407a649c412d50df4c778adeada987`; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`; errors 0; input reconstruction mismatches 0. This is structural integrity only, not predictive accuracy.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 0 matured candidate forecasts, 0 unique eligible forecast origins, 48 comparisons not tested, 0 date clusters, maturity coverage 0%. Directional accuracy and balanced accuracy are null / NOT TESTED, not 0%. The scorecard records 10 candidate probability abstentions for each listed horizon/model comparison; no matured outcome exists for scoring. No settlement or new forecast was appended.

## Current public data-rights and status evidence
- TejHQ terms page freshly searched on 2026-12-23, revision 2026-11-26: https://tejhq.dev/data-terms . It permits private personal research/backtesting/paper shadow under TejHQ terms, prohibits raw-data redistribution, and says TejHQ has no NSE/BSE/NSE Indices licence; exchange rights remain independently unconfirmed.
- TejHQ's 2026-12-18 bulk-download article says free Hugging Face history runs to the end of the month before last and latest-close whole-file bulk downloads are Retail/Pro. Source: https://tejhq.dev/blog/bulk-parquet-downloads . Paid access is excluded. Public dataset documentation: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md .
- Direct status URL https://api.tejhq.dev/v1/status was retried and remains inaccessible in this session. Search results do not establish a source `trading_date`; no newer date or corporate-action absence inferred. No trigger or settlement.
- All TejHQ-derived outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw bars/parquet were downloaded or committed.

## Acceptance and next action
- PASS: PR #155 merged into main; current Render deployment pins verified; prior shadow ledger structural audit.
- FAIL: main recovery validation, exact stale-SHA assertion in run #1082.
- BLOCKED: main shadow/historical workflow activation; current source date/action freshness.
- NOT TESTED: historical top-50/month/symbol/regime scenario matrix; strict Jan–Jun→July forward test; untouched confirmatory holdout; independent historical metric recomputation; date-cluster bootstrap/Holm; full chronological cost-aware portfolio simulation; verified sector/index/news strata.
- NOT PROVEN: predictive superiority and prospective 126/252-session maturity. External human review NOT PERFORMED. Existing deployed API 21/60-session test_size=80 fold-size defect remains a separate research patch; do not weaken minimum sample requirements.
- Next action: repair the stale-SHA contract with PR/deployment identity separation, run changed-code CI, and keep workflow push activation gated pending approved review. Do not merge or deploy automatically.
- Residual risk: engineering CI and ledger integrity do not establish forecast skill. $0; no restricted/chargeable data; no live execution; every decision NO_TRADE.
