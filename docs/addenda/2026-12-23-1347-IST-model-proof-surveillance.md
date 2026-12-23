# MarketIntel MODEL-PROOF surveillance — 23 December 2026, 13:47 IST

## Verified repository and deployment state

- PR #155 is CLOSED / MERGED at merge commit `731d98fdc8abfc8931c1b5adb33c666826143126` (merged 2026-12-21 06:22:17Z). Current open PR search confirms #168 and #169 are open, #170 and #171 are drafts. #171 describes the stale production-SHA test correction; #168 describes both the ancestry-aware release smoke and use of step `conclusion` rather than `outcome` for continue-on-error barriers. Neither is merged. No PR head SHA was independently enumerated in this check; no merge or rerun.
- Render deploy lists freshly fetched. Main app service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Forecast service `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Research endpoint service `srv-dcidcj7lot8c73adfa8g`: LIVE deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`. No secrets or environment values read.
- Main shadow workflow file blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical tournament workflow blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Both push filters still list only `research/model-proof-framework-2026-12-16`; PR #170 remains draft. Main-branch push activation is BLOCKED. Workflow dispatch remains in each workflow.
- Historical PR #161 is still open/draft research scope. Its declared first-stage sample is 20 stocks, 20 OOS forecasts, 1/5/21-session horizons, and already-inspected 2022+ data. It explicitly says no cost-aware portfolio simulation or prospective confirmation. It is not evidence of the required frozen top-50 scenario tournament or untouched holdout.

## Shadow ledger and candidate diagnostics

- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest recorded trading date 2026-12-18; 350 ledger events (120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT); zero new events; zero new gate audits; 10 symbols loaded; no raw market data persisted; rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 350 events, zero hash/reconstruction errors; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit checks ledger integrity only, not predictive accuracy, and is not external human review.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: status NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS; 48 predeclared comparisons; zero matured candidate forecasts and zero unique eligible origins; maturity coverage 0%; directional accuracy, balanced accuracy, MCC, Brier, intervals and bootstrap remain null/NOT TESTED. Ten candidate probabilities per comparison are not settled observations.
- A separate 252-session GATE_AUDIT diagnostic embedded in the ledger records candidate_validation_v3 with 10 OOS forecasts, 1/10 directional accuracy (10%), balanced accuracy 10%, Brier 0.3791 vs base-rate Brier 0.2788, ROC-AUC 0.04 and LOW_POWER_NOT_PROVEN. Its provenance is explicitly USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED; it is not an eligible matured prospective scorecard and must not be promoted as verified accuracy. It is adverse preliminary diagnostic evidence only.
- Shadow trigger file remains `initial-shadow-run-2026-12-16` (blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`). No trigger write or workflow dispatch was performed.

## Public data-source check

- Current TejHQ terms page reports revision 2026-11-26. It permits private personal research, prohibits raw data redistribution/publication and states TejHQ holds no exchange licence. Dataset card states free Hugging Face history extends only through the end of the month before last; adjusted prices and symbol history require a free API key; latest-close bulk is paid and excluded. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://huggingface.co/datasets/tejhq/indian-markets . Exchange-level rights remain unconfirmed.
- Current API status URL https://api.tejhq.dev/v1/status was retried through public web access and remained inaccessible. Therefore source trading_date freshness and corporate-action feed completeness are NOT VERIFIED. Do not infer no actions; no settlement/trigger.
- No paid endpoint, paid tier, trial, additional NSE authorization, Yahoo scraping or Aswin data was used.

## Acceptance disposition

- PASS: PR #155 merged; three Render service deploy identities freshly verified; prior independent shadow ledger integrity audit.
- FAIL / OPEN ENGINEERING: recovery main workflow remains subject to the stale-SHA/step-result corrections described in PR #168/#171; these PRs are unmerged and no new code test was run here.
- BLOCKED: main-branch shadow/historical workflow activation pending PR #170; current TejHQ source-date/action freshness; exchange-level reuse rights.
- NOT TESTED: full frozen top-50 historical tournament; Jan–Jun → July strict forward scenario; monthly expanding-window matrix; regime/event strata; untouched confirmatory holdout; independent historical recomputation; date-cluster bootstrap and Holm family; full portfolio economics.
- NOT PROVEN: predictive superiority and prospective 126/252-session maturity. External human review NOT PERFORMED. Deployed API 21/60-session fold-size defect remains; do not weaken sample criteria.
- Next action: inspect exact PR #168/#171 heads and checks, approve integration only through normal review; keep main workflow filters unchanged until #170 is reviewed and merged; obtain source status/action evidence before any new trading-date trigger; keep every decision NO_TRADE.
- Residual risk: no verified forecast skill; one unverified low-power 252-session diagnostic is adverse; all data-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0 spend.

