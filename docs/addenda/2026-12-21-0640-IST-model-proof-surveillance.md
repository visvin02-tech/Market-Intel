# MarketIntel MODEL-PROOF surveillance — 2026-12-21 06:40 IST

Scope: read-only evidence inspection, public-source screening, and append-only documentation. No raw market data was downloaded or retained. No spend, authorization request, rights bypass, merge, deployment, secret/config change, or investment execution.

## Exact repository state
- PR #155: OPEN / UNMERGED; head branch `research/model-proof-framework-2026-12-16`; exact head SHA `d5a00cbc4194475347a426379dc379ea24987309`; base/main SHA `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- PR URL: https://github.com/visvin02-tech/Market-Intel/pull/155
- Render forecast engine deployment `dep-dce26ogn74is738pe56g`: LIVE, exact deployed commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No research branch was deployed.

## Current workflows
- Model-proof framework tests: run 50700084953 PASS on exact PR head.
- Probability challenger research tests: run 50700084836 PASS on exact PR head.
- Three-barrier recovery checks: run 50700084771 PASS on exact PR head.
- IPO regression / route smoke: runs 50700084764 and 50700084757 PASS; outside the predictive model-proof acceptance claim.
- Public-source India market model tournament: run 50700084749 reports SUCCESS, but job 156446701860 explicitly SKIPPED step 8, “Collect official EOD and evaluate strict 2025-2026 holdout”, because the existing source-rights approval gate remains closed. Its only artifact is 816 bytes, artifact ID 17395951885, SHA-256 `b892ac7bd98906f9d9283136a6954673f80d62d0338f7bdaeb48173b402dc7da`; this is gate/environment evidence, not a historical scorecard or holdout.
- Isolated forecast service smoke: run 50700084765 FAIL; job 156446702204 receives empty/non-JSON body from forecast engine `/health`, causing JSONDecodeError. No blind rerun.
- Live production acceptance smoke: run 50700085062 FAIL; job 156446703836 receives HTTP 502 from `/api/forecast-engine/health`, upstream Render response status 502/UNAVAILABLE. This is an availability failure, not a predictive-accuracy result. No blind rerun.
- Exact run URLs: https://github.com/visvin02-tech/Market-Intel/actions/runs/50700084749 ; https://github.com/visvin02-tech/Market-Intel/actions/runs/50700084765 ; https://github.com/visvin02-tech/Market-Intel/actions/runs/50700085062

## Shadow ledger and accuracy
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest source trading date 2026-12-18; 350 events (120 forecasts, 220 gate audits, 10 settlements); zero new events; structural ledger status VALID; no raw market data persisted; source rights PERSONAL_USE_ONLY / EXCHANGE_RIGHTS_UNCONFIRMED.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY; 350 events; zero errors and zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is a computational structural audit only, not predictive certification or external human review.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: zero matured challenger settlements; all 48 predeclared candidate comparisons remain NOT TESTED; challenger directional accuracy N/A, not 0%.
- Additional existing `candidate_validation_v3` gate-audit diagnostics: 120 records = two diagnostic versions for each of 10 symbols × six horizons. Per horizon, each version is a diagnostic rather than an independently authenticated market proof. Among the 20 records at each horizon, PASS_RESEARCH_BENCHMARKS counts are 0/20 at 1, 0/20 at 5, 0/20 at 21, 3/20 at 60, 0/20 at 126, and 0/20 at 252. These counts must not be treated as pooled independent forecasts.
- The three 60-session passing rows are limited to ICICIBANK (60% directional accuracy, n=20, Brier skill +0.45%) and AXISBANK (55%, n=20, +6.29%; and 60%, n=20, +3.55%). All remain source-declared `USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED`; the research gate itself says live use remains blocked pending source authentication and independent review. They do not override the scorecard's zero matured prospective challenger outcomes or establish cohort-wide superiority.
- The AXISBANK 252-session diagnostic remains adverse: 1/10 correct (10% directional accuracy), balanced accuracy 10%, AUC 0.04, Brier skill -35.97%, return MAE 0.348667 vs zero-return MAE 0.291201; LOW_POWER_NOT_PROVEN. It is not a matured prospective settlement.
- Historical return forecast MAE is distinct from directional accuracy. No aggregate date-cluster confidence interval / Holm family result was established for these per-symbol diagnostics.

## Source freshness and rights
- Fresh web retrieval of https://api.tejhq.dev/v1/status failed: endpoint inaccessible through the available public retrieval route. Therefore no newer source trading_date was verified and no trigger was written.
- TejHQ terms page, last updated 2026-11-26: https://tejhq.dev/data-terms. It states no NSE/BSE exchange licence; code MIT terms do not license market data; personal/research use only; exchange reuse rights remain unconfirmed.
- TejHQ dataset README: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md. It says the public dataset stops at the end of the month before last; adjusted prices and symbol history require a free key; latest-close bulk downloads require paid Retail/Pro. No key or paid access used.
- NSE Raw Data for Research portal: https://data.nseindia.com/raw-data advertises EOD CSV downloads for academic and market research, but does not establish a complete free entitlement for adjusted, point-in-time total-return history, corporate-action continuity, and frozen universe. NSE Data for Research page https://betanseapi.nseindia.com/static/research/initiatives-data-for-research states approved academic/non-commercial projects and application requirements. No application or authorization request made.
- NSE historical EOD subscription page https://www.nse.in/static/market-data/eod-historical-data-subscription and data-vending page https://www.nseindia.in/static/nse-data-and-analytics/data-information-vending identify paid historical-data products/tariffs. No chargeable data accessed.

## Acceptance matrix
- Bounded model-proof / challenger / recovery tests: PASS.
- Shadow ledger structural integrity: PASS.
- Prospective challenger directional accuracy: NOT TESTED (0 matured matched challenger outcomes).
- Historical predictive superiority: NOT PROVEN.
- Rights-compliant complete historical holdout: BLOCKED by `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; tournament collection step skipped.
- Scenario matrix, sector/index strata, full portfolio economics: NOT TESTED.
- 126/252-session prospective maturity: NOT PROVEN; do not infer maturity.
- External human review: NOT PERFORMED.
- 21/60-session deployed API validation-fold sizing defect remains unresolved; do not lower minimum sample criteria.
- All decisions remain NO_TRADE; research results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Next action and residual risk
Continue hourly checks. Retry source status and action feed; trigger only once if a genuinely newer source trading_date is verified. Diagnose forecast-engine health/502 availability separately before any bounded smoke rerun. Do not collect rights-gated historical data. Preserve all forecast IDs, thresholds, event hashes, and prior logbook entries.