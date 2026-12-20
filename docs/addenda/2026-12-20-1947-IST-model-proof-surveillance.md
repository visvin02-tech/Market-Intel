# 2026-12-20 19:47 IST — MODEL-PROOF surveillance

## Scope and safety
Read-only GitHub/Render inspection, workflow log diagnosis, and append-only documentation. $0; no paid data, new authorization, restricted data, rights override, merge, production deployment, secret/environment read, DB mutation, live execution, broker order or IPO application. Research/shadow only; all decisions remain NO_TRADE.

## Exact code and workflow evidence
- PR #155 OPEN / UNMERGED; head `61b851e1edab268f96b223b64c249e48c39f387d`; base/main `62c1b52488922173495cfd00c9edd06d38bdc3e2`. Eight workflow runs were returned for the exact PR head: model-proof tests `50630346075` PASS; probability challenger tests `50630345815` PASS; IPO prelisting smoke `50630345805` PASS; forecast smoke `50630346035` PASS; production acceptance smoke `50630346074` PASS; IPO V2 `50630345835` PASS; public-source tournament wrapper `50630346077` workflow SUCCESS with collection skipped; three-barrier recovery `50630346084` FAILURE.
- Three-barrier run `50630346084`: jobs `156227492174`, `156227626626`, `156227793857` each completed but their full-suite checks failed; final aggregator `156227971677` failed. Logs show the concrete common root cause: `ModuleNotFoundError: No module named 'sklearn'` while collecting challenger test modules. Barrier 1 and 2 installs omitted scikit-learn; barrier 3 installed packages without scikit-learn as well. Each barrier exported `passed=false`; aggregator correctly reported all three false. Immediate defect is a missing test dependency in all barrier install lists, not merely false-output wiring. Workflow file was not located in the branch directory listing; no speculative patch or rerun was made.
- Historical workflow `.github/workflows/model-proof-historical-tournament.yml`, blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Run `50630346077`, job `156227688249`: compile, bounded tests and rights check PASS; actual collection/strict 2025–2026 holdout SKIPPED because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. Artifact `17367427526`, 816 bytes, digest `sha256:9c8ef258fe0d427e8f51a983d349771a77b2a834b1cf58c6e3a716ee9d3d04f5` is rights-gate evidence only, not a scorecard. No rights bypass.
- Shadow workflow `50624233714`: 120 forecasts, 10 settlements, 10/10 symbols, 60 gate audits appended, no fetch errors; source date 2026-12-18; pinned engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`. Latest-run audit summary reports 350 events (120 forecasts, 220 gate audits, 10 settlements), status VALID. Branch independent audit reports `PASS_LEDGER_INTEGRITY`, 350 events, zero errors/mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`, but generating-run linkage to 350-event snapshot remains NOT LOCATED. Artifact `17365128258` is only earlier 290-event snapshot, digest `sha256:b2baff705678ea5225487b9ed64130e2defa8bbd3e5514f9f3c45a4fc645e890`.
- Challenger scorecard: zero matured candidate forecasts; all 48 comparisons NOT TESTED. No promotion. Independent ledger audit checks integrity only, not accuracy; external human review NOT PERFORMED.

## TejHQ status, rights and date trigger
- Direct web retrieval of `https://api.tejhq.dev/v1/status` was inaccessible. Public docs report last ingest 2026-12-18, published 2026-12-19 01:53 IST, but do not expose live status/action feed. Latest recorded source date remains 2026-12-18; Sunday 2026-12-20 is not assumed to be a new trading date. No trigger update or settlement was made; `data/shadow/trigger.txt` remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- TejHQ terms revision 2026-11-26: https://tejhq.dev/data-terms. Personal research only; raw redistribution prohibited; TejHQ has no NSE/BSE/NSE Indices licence and exchange rights remain unconfirmed. Free Hugging Face data trails to end of month before last; adjusted API route requires a free key. No key requested. All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Render
- Forecast engine `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, exact pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint `srv-dcidcj7lot8c73adfa8g`: LIVE deploy `dep-dcidhitbedkc73ego4q0`, SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Main app `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deploy `dep-dcfrpi6gekts73e5vq40`, SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- No deploy triggered and no environment values read.

## Acceptance matrix and next action
- Exact-head focused model-proof and challenger tests: PASS.
- Three-barrier full-suite recovery: FAIL; root cause confirmed as missing scikit-learn from all three install paths; locate workflow file, add free scikit-learn dependency to all barrier install paths, ensure explicit outputs reflect real exit codes, then run exact-head checks. Do not rerun unchanged.
- Historical holdout: BLOCKED by explicit rights flag; no actual tournament metrics generated this run.
- Shadow ledger: latest_run reports VALID; branch audit PASS_LEDGER_INTEGRITY but generating-run linkage for 350 events NOT LOCATED.
- Challenger superiority: NOT PROVEN (zero matured; 48 comparisons untested).
- Historical predictive superiority: NOT PROVEN; prior exploratory scorecard remains adverse.
- Deployed 21/60 fold-size defect: unresolved; retain minimum sample rules.
- Sector/index, macro/fundamental and portfolio-level economics: NOT TESTED.
- 126/252 prospective outcomes: NOT MATURED / NOT PROVEN.
- External human review: NOT PERFORMED.
- Continue hourly; no merge/deploy/trade; $0; NO_TRADE.
