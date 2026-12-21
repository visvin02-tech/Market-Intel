# 2026-12-21 05:48 IST — MODEL-PROOF surveillance

## Current research state
- Research branch: `research/model-proof-framework-2026-12-16`; PR #155 remains open and unmerged. Latest exact PR head SHA was not independently returned by the available branch-search response in this run; no merge or deployment performed.
- Live Render forecast engine service `srv-dcai65p7lnhs73bkr7ng`: latest deployment `dep-dce26ogn74is738pe56g`, status LIVE, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Render service is on free plan, Singapore region; no environment values or secrets inspected.

## Shadow ledger and scorecard
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; completed UTC `2026-12-20T20:18:54.038604+00:00`; latest trading date `2026-12-18`.
- Structural audit status VALID: 350 events, 120 forecasts, 220 gate audits, 10 settlements; 0 new events and 0 new gate audits; raw market data persisted=false.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48/48 comparisons `NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS`; matured challenger forecasts 0; directional accuracy, balanced accuracy and MCC N/A. Do not report 0% accuracy.
- A separate GATE_AUDIT candidate-validation diagnostic for AXISBANK at 252 sessions records directional accuracy 10% (1/10), balanced accuracy 10%, ROC-AUC 0.04, Brier 0.3791424 versus baseline 0.2788391 (Brier skill -35.97%), MAE 0.348667 versus zero-return MAE 0.291201. It is low-power (10 OOS forecasts, 2 folds), source/corporate-action adjustment not independently authenticated, and is not a matured prospective challenger settlement or certified holdout. Preserve as adverse preliminary diagnostic only.
- Candidate-validation gate records lack point-in-time factor features and identify missing market, sector, macro, liquidity, fundamentals and event fields. Scenario strata relying on those fields remain NOT TESTED.

## Workflow inspection
- Run 50681442850, job `core-eod-holdout`: bounded dependencies and targeted research tests PASS; rights-approval check PASS; official EOD collection step SKIPPED. Artifact `marketintel-core-eod-holdout-20261214` (816 bytes). No historical holdout result was produced.
- Run 50681443040 model-proof tests PASS.
- Run 50681442907 probability-challenger tests PASS.
- Run 50681442864 all three recovery barriers and final status PASS.
- Run 50681442870 forecast service smoke FAIL: `/health` returned an empty/non-JSON response, causing JSONDecodeError in the public-contract check. This is a service/health-response issue, not a measured model-accuracy result.
- Run 50681442860 live application smoke FAIL: `/api/forecast-engine/health` returned HTTP 503 `FORECAST_ENGINE_UNREACHABLE` due upstream read timeout. This is an application-to-engine availability issue, not a predictive accuracy result. No retries or deploys were triggered because no verified safe code fix or new deployed build was established.

## Public source screening
- Current web search rechecked TejHQ terms (last updated 2026-11-26), TejHQ dataset README, NSE Raw Data for Research portal, NSE Data for Research page (updated 2026-11-04), NSE Data & Analytics vending/tariff pages and SEBI equity cash-market disclosure links.
- NSE's research portal says approved academic/non-commercial projects only; its Raw Data for Research portal advertises EOD CSVs but the public page does not establish a complete free adjusted point-in-time universe with action and timestamp coverage.
- SEBI disclosure pages identify security-wise price/volume sources, but completeness and usage rights for the required adjusted total-return dataset remain unverified.
- TejHQ public README says adjusted prices/symbol history require a free API key, bulk latest-close files require Retail/Pro, dataset lags to end of month before last, and data terms do not grant exchange rights. No key, paid access, restricted source or raw data was used.
- Direct status endpoint `https://api.tejhq.dev/v1/status` could not be opened by the web retrieval route; latest repository date remains 2026-12-18. No trigger changed.

## Acceptance
- PASS: bounded research tests; challenger primitive tests; three-barrier recovery checks; latest structural ledger audit.
- BLOCKED: rights-compliant full adjusted historical dataset / collection gate.
- NOT PROVEN: challenger accuracy, historical predictive superiority, long-horizon prospective outcomes.
- NOT TESTED: complete scenario matrix, index/sector/event strata, full chronological portfolio economics.
- NOT PERFORMED: external independent human review. Computational ledger audit is not human certification.

## Next action and residual risk
Continue only with personal-research-bound TejHQ use already permitted by the user's constraints; no new key request, rights flag change, paid access or data redistribution. Retry source status next run. Preserve forecast IDs and append-only settlements. Investigate health response and upstream timeout only in a separate research patch; do not deploy. All decisions remain NO_TRADE. $0 spend. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
