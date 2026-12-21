# MarketIntel model-proof surveillance — 2026-12-22 04:39 IST

## Scope and operating constraints
Private research and paper-shadow only. $0 spend. No additional NSE authorization requested or used; no restricted or chargeable data; no raw market bars persisted or published; no merge, deployment, secret change, database migration, broker order, IPO application, or investment execution. Every decision remains NO_TRADE. TejHQ-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Fresh public-source check
- TejHQ data terms: https://tejhq.dev/data-terms, page revision 2026-11-26 (fresh search on 2026-12-22). The terms say personal research/backtesting/private dashboards are free, raw data may not be published or redistributed, the MIT licence covers code but not data, and TejHQ has no NSE/BSE/NSE Indices data licence or written clarification. Exchange terms remain independently applicable.
- TejHQ dataset README: https://huggingface.co/datasets/tejhq/indian-markets. It states adjusted prices/symbol history require a free key, the dataset trails by more than a month, and the data is not covered by the pipeline's MIT code licence.
- Direct public status URL https://api.tejhq.dev/v1/status was opened in this run and was inaccessible via web retrieval. No trading date was inferred and no trigger was changed.

## GitHub source and workflow state
- Repository: visvin02-tech/Market-Intel; default branch main.
- PR #155: CLOSED/MERGED. Head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #170: OPEN, DRAFT, not merged; head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base main. Diff adds `main` to push branch filters in the shadow and historical workflow files.
- Fresh file comparison confirms the main versions still list only `research/model-proof-framework-2026-12-16` under push branches. The PR-head versions list both main and the research branch. Main shadow workflow blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; main historical workflow blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.
- PR-head commit workflow query returned four runs: 50878844542 IPO smoke PASS; 50878844555 three-barrier recovery PASS; 50878844567 isolated forecast service smoke PASS; 50878844639 live production acceptance FAIL. These passing checks are not evidence that the model-proof workflows ran on main.
- Historical wrapper run 50742362682 job 156580304891: compile/tests PASS, 9 tests passed; source-rights gate explicitly read `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`, wrote `BLOCKED_DATA_RIGHTS_REVIEW`, and skipped external data collection. Artifact 17412158476 is 816 bytes, digest `sha256:eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6`. This is gate/test evidence, not a historical performance scorecard. Do not flip the rights flag or bypass the gate.
- Production acceptance run 50878844639, job 157044828140: /api/health returned HTTP 200 but reported release SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`; workflow expected `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. The 300-second release-identity wait failed; later readiness/security assertions did not execute. No unchanged rerun or deployment was performed.

## Render deployments inspected
- marketintel-forecast-engine service `srv-dcai65p7lnhs73bkr7ng`, free plan, LIVE deploy `dep-dce26ogn74is738pe56g`, exact engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- marketintel-v12-o4qc service `srv-dc7rcbvlk1mc73fk1j1g`, free plan, LIVE deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- marketintel-research-endpoint service `srv-dcidcj7lot8c73adfa8g`, free plan, LIVE deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No service configuration or deployment was changed; no secret/environment values were read.

## Shadow ledger and challenger evidence
- Main `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; completed at 2026-12-20T20:18:54Z; latest source date 2026-12-18; 10/10 symbols loaded; zero new events; source rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED; raw_market_data_persisted=false.
- Ledger `data/shadow/shadow_predictions.jsonl` blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`; 1,070,593 bytes; 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 settlements. Recorded independent audit file SHA `8344710f20407a649c412d50df4c778adeada987` reports PASS_LEDGER_INTEGRITY, zero errors, zero reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit verifies event integrity only, not predictive accuracy or external human acceptance.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: zero matured candidate forecasts, 48 predeclared comparisons, all comparisons NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS; date-cluster bootstrap not tested; no directional-accuracy CI. Accuracy is N/A, not 0%.
- Recomputed compact summaries from the 220 gate audits (30 rows per horizon, with 10 symbol/model combinations represented across candidate families) show mean per-row, not pooled, candidate diagnostic directional accuracy: 1-session 49.67% (30/30 scored), 5-session 49.58% (30/30), 21-session 47.67% (30/30), 60-session 47.00% (20/30 scored; 10 candidate validation errors), 126-session 52.00% (20/30 scored; 10 errors), 252-session 40.00% (18/30 scored; 12 errors). These are unweighted averages of individual gate-audit rows, not a pooled cohort accuracy statistic, and are exploratory/low-power diagnostics. Official deployed gate status across the 30 rows was ABSTAIN at 1/5 sessions, INPUT_REJECTED_OR_ABSTAINED at 21/60, and NOT_SUPPORTED_BY_DEPLOYED_ENGINE at 126/252.
- Existing AXISBANK 252-session diagnostic remains 10% directional accuracy (1/10), balanced accuracy 10%, AUC 0.04, Brier 0.379142 vs expanding base-rate Brier 0.278839, return MAE 0.348667 vs zero-return MAE 0.291201. This is adverse and LOW_POWER_NOT_PROVEN. It is not a full-cohort result.

## Acceptance status
- PASS: recorded ledger integrity; exact deployed forecast-engine pin; bounded historical wrapper tests; PR #170 code diff inspected.
- FAIL: production release-identity acceptance run 50878844639.
- BLOCKED: historical data collection by explicit `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; fresh TejHQ trading-date/action-feed verification inaccessible; PR #170 remains unmerged.
- NOT TESTED: frozen top-50 monthly expanding-window scenarios, sector/index/event-labelled strata without verified licensed labels/timestamps, date-cluster bootstrap and Holm confirmatory comparisons, complete portfolio economics with taxes/slippage/constraints.
- NOT PROVEN: predictive superiority, full-cohort historical accuracy, prospective candidate accuracy, 126/252-session maturity.
- External human review: NOT PERFORMED. Computational audits are not external human certification.

## Next actions
1. Recheck TejHQ status and action feed on the next scheduled run; trigger only if a genuinely newer source trading date is confirmed and not already recorded.
2. Keep PR #170 unmerged absent explicit approval; obtain exact-head workflow CI and then follow the approved merge process if authorized.
3. Keep the historical rights gate closed. Develop only a genuinely rights-compliant alternative dataset path or non-data synthetic/unit validation; do not relabel tests as market-performance evidence.
4. Propose a separate research-only correction for the deployed API's 80-row test fold / 21- and 60-session sample defect; do not deploy or weaken minimum sample rules.
5. Continue append-only evidence and preserve NO_TRADE, $0 and personal-research-only boundaries.
