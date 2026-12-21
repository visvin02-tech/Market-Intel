# 2026-12-21 11:40 IST — MODEL-PROOF surveillance

## Scope
$0; read-only repository/deployment verification and public-source review. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No NSE authorization request, restricted/chargeable data access, raw bars, secrets/configuration change, merge, deployment, live trading or IPO application. Every decision remains NO_TRADE.

## Exact repository / CI
- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) remains OPEN / UNMERGED. Exact head: `18ae44d75d0d3d6aa6fe0bc6bd49ef0a2ce16d1b`; base/main SHA: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Exact-head run 50734174513 model-proof framework tests: PASS.
- Exact-head run 50734174562 probability challenger tests: PASS.
- Exact-head run 50734174517 three-barrier recovery: all three barriers PASS.
- Exact-head run 50734174595 live read-only production acceptance: PASS, including current Render deployment and fail-closed production route checks. This is a verified improvement over the previous failed production smoke; it does not establish predictive accuracy or historical superiority.
- Exact-head run 50734174510 public-source tournament: wrapper SUCCESS, targeted tests and rights check PASS; strict official EOD/2025–26 holdout collection step 8 SKIPPED because source-rights approval remains false. Artifact 17409523446 is 816 bytes, SHA-256 `cb468aed33aae50ffcb7bc8ec70863643473e7ea72a01edc8d100eeb95b0cc89`; it is gate evidence only, not a scorecard.
- No push-triggered workflow runs found for this head. No workflow rerun or data collection initiated.

## Render deployment verification
- Forecast engine live deploy `dep-dce26ogn74is738pe56g`: exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app live deploy `dep-dcfrpi6gekts73e5vq40`: commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- No deployment performed. The deployed forecast engine remains pinned to the specified commit; its 21/60-session test-fold sizing defect remains unresolved.

## Shadow ledger / freshness
- Latest run file blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest source trading date 2026-12-18; completed 2026-12-20T20:18:54Z; 350 events (120 forecasts, 220 gate audits, 10 settlements), zero new events, zero new gate audits; 10/10 symbols; no raw market data persisted.
- Independent audit blob SHA: `8344710f20407a649c412d50df4c778adeada987`; PASS_LEDGER_INTEGRITY, zero errors and zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit checks structural integrity, not accuracy.
- Candidate scorecard blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; 0 matured candidate forecasts, 48 comparisons NOT TESTED, eligible denominator 0. Directional accuracy is N/A, not 0%.
- Trigger file remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- Fresh direct retrieval of `https://api.tejhq.dev/v1/status` failed in this run. No newer trading date or action feed established. Do not infer no actions, do not update trigger, retry next scheduled run.

## Public-source and rights check
- Hugging Face dataset card currently surfaces revision `8b41595` (retrieved 2026-12-21). It documents seven trees and says adjusted prices require a free key; latest-close whole-file bulk access is for paid Retail/Pro. No key or paid access used: https://huggingface.co/datasets/tejhq/indian-markets
- TejHQ terms page remains updated 2026-11-26 and says derived results can be retained for personal research, while exchange rights are not granted by TejHQ: https://tejhq.dev/data-terms
- TejHQ's 2026-12-18 bulk-download announcement explicitly limits latest-close bulk files to Retail/Pro; it does not create a free alternative: https://tejhq.dev/blog/bulk-parquet-downloads
- RBI's 2026-10-08 WSS handbook points to DBIE reusable-format historical series, but this review did not verify the specific series licence/release timestamps needed for a model input. Treat RBI macro integration as NOT TESTED pending series-level provenance review: https://rbi.org.in/scripts/PublicationsView.aspx?Id=24095
- No raw data was downloaded or retained.

## Acceptance
- PASS: deterministic model-proof tests; challenger primitive tests; three-barrier checks; read-only production acceptance smoke; shadow ledger structural audit.
- BLOCKED: strict historical holdout and comprehensive monthly expanding-window scenario matrix (rights gate and complete rights-cleared point-in-time data).
- NOT TESTED: sector/index strata, full portfolio simulation, full symbol × horizon × regime × month scenario register.
- NOT PROVEN: historical predictive superiority, calibrated probability edge, prospective challenger accuracy; no eligible matured challenger outcomes.
- NOT PROVEN / NOT MATURED: 126/252-session prospective outcomes.
- NOT PERFORMED: external human review.

## Next action / residual risk
Continue hourly status and CI checks. Keep trigger unchanged until a newer source date is directly verified. Historical/scenario proof requires a rights-cleared, complete point-in-time dataset with corporate actions and publication timestamps; no current $0 source is established. Preserve NO_TRADE and do not change rights gates.
