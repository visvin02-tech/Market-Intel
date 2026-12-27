# MarketIntel model-proof hourly audit — 2026-12-28 00:49 IST

**Scope:** Read-only verification plus append-only documentation. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No market bars downloaded or persisted; no spend, authorization request, restricted data access, live execution, merge, deployment, secrets, DB, or security mutation.

## Repository and PR state
- Repository: https://github.com/visvin02-tech/Market-Intel
- Latest main commit observed before this documentation update: `c1da3bb909d896f7709c7dc2612a4f71336a27e1` (2026-12-27T17:16:36Z); prior logbook blob SHA: `14428442d0242da86bb64841df5e39e5e761c29e`.
- PR #155 is CLOSED and MERGED (merged 2026-12-21T06:22:17Z), head `68a65bb20c65750968db17ce7167c6ce9492a539`, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. This is observed historical repository state; no merge action was taken in this run.
- Forecast engine Render deployment remains LIVE at exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Main application Render deployment remains LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, deploy `dep-dckcbg56e07s73fj0r9g`.

## Fresh workflow evidence
- Main merge commit workflow inventory: model-proof tests run `50742362673` PASS; three-barrier recovery `50742362743` PASS (all three barriers and final aggregator); public-source India market tournament `50742362682` workflow SUCCESS but strict data collection SKIPPED; live production acceptance `50742362630` FAIL.
- Model-proof run job `156580304742`: deterministic proof test step PASS.
- Tournament run job `156580304891`: targeted tests PASS, 9 passed in 0.13s; existing rights flag was false, emitted `BLOCKED_DATA_RIGHTS_REVIEW`, and strict 2025–2026 holdout collection was skipped. Artifact `17412158476`, 816 bytes, SHA-256 `eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6`; artifact is rights-gate evidence, not a scorecard.
- Production smoke run `50742362630`, job `156582527943`: failed because expected release SHA `731d98fdc8abfc8931c1b5adb33c666826143126` did not become live; endpoint repeatedly returned HTTP 200 but reported release `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No blind redeploy attempted.
- Recovery run success does not mean model accuracy passed; it confirms its barrier suite and final aggregation.

## Shadow ledger and scorecard
- `latest_run.json` remains dated `2026-12-20T20:18:54.038604Z`, source trading date `2026-12-18`; 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT; 0 new events; 10 symbols loaded; raw market data persisted=false.
- Ledger SHA-256 independently recorded as `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`; independent audit blob SHA `8344710f20407a649c412d50df4c778adeada987`, status PASS_LEDGER_INTEGRITY, errors=0, input reconstruction mismatches=0. This validates structure/hash relationships only, not predictive accuracy.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: matured candidate forecasts=0; eligible forecasts=0; directional accuracy=N/A (not 0%); maturity coverage=0%; confidence intervals and date-cluster bootstrap NOT TESTED; Holm family size=48, no usable matured comparisons. Keep 126/252 NOT PROVEN.
- Candidate GATE_AUDIT diagnostic records contain tiny OOS samples (typically 10–20) and label themselves LOW_POWER_NOT_PROVEN; some horizons fail/inconclusive. These are not a valid confirmatory holdout or a universal headline accuracy.

## Source and opening checks
- TejHQ public terms page fetched this run; latest terms date shown as 2026-11-26. Terms explicitly say TejHQ does not hold NSE/BSE exchange licences and data rights for redistribution/commercial use remain ungranted. Hugging Face dataset README likewise says data is personal/research use and exchange rights must be checked.
- Direct `https://api.tejhq.dev/v1/status` lookup failed twice in this run (web access returned internal error); current trading_date and action feed therefore BLOCKED/UNKNOWN. Last recorded date remains 2026-12-18. Trigger SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970` unchanged; no trigger commit or workflow dispatch.
- Opening-gap accuracy: NOT TESTED; no verified current open/previous close and no qualifying pre-open forecast cohort confirmed. No prices inferred.

## Acceptance matrix
- PASS: model-proof deterministic CI; 9 bounded tournament tests; three-barrier recovery and final aggregation; shadow ledger structural audit; Render forecast-engine pin identity.
- FAIL: live production acceptance smoke due release SHA mismatch.
- BLOCKED: strict historical holdout (rights gate false); fresh source status/action feed and new shadow date; any new shadow settlement.
- NOT TESTED: top-50 scenario/month/regime matrix, January–June→July forward scenario, opening-gap score, full portfolio simulation, comprehensive calibration/bootstrap/Holm inference on matured forecasts, independent fresh predictive recomputation, sector/index strata.
- NOT PROVEN: predictive superiority, 100% accuracy, medium/long-horizon maturity, external human acceptance (NOT PERFORMED).

## Next action and residual risk
- Keep the rights gate closed. Do not retry collection unless rights status changes through user-authorized lawful means; no authorization request in this run.
- Diagnose the deployment release mismatch through read-only deploy evidence; do not redeploy or change production.
- Retry TejHQ status and action feed next hourly run; only trigger if a newer trading_date is verified, using current blob SHA.
- Maintain NO_TRADE. Earliest honest completion for blocked historical validation is after lawful data rights are established and a reproducible strict holdout is run; prospective 126/252 outcomes require actual maturity.

