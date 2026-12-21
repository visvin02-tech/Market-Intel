# 2026-12-21 13:41 IST — MODEL-PROOF surveillance

## Scope and immutable controls
- $0; no paid endpoints, subscriptions, trials, upgrades, or infrastructure.
- No additional NSE authorization requested; no restricted or paid dataset accessed.
- PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; raw bars not committed or uploaded as artifacts.
- Research/shadow only; NO_TRADE; no broker or IPO execution.
- Deployed forecast engine remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.

## Repository and deployment
- Main SHA observed: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- PR #155 is now CLOSED and MERGED (correcting stale earlier logbook entries that described it as open); its recorded head is `68a65bb20c65750968db17ce7167c6ce9492a539`. No new merge or deployment was performed in this run.
- Render forecast engine deploy `dep-dce26ogn74is738pe56g` remains LIVE at exact pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Render main service deploy `dep-dckcbg56e07s73fj0r9g` remains LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Latest main post-test health monitor run 50754796657 completed SUCCESS. This is operational health evidence, not predictive proof.

## Historical tournament
- Main workflow run 50742362682, job 156580304891, completed SUCCESS as a workflow wrapper.
- Job log explicitly records `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false` and “Source-rights approval is not set; external data collection was skipped.”
- Derived artifact 17412158476 is 816 bytes; ZIP SHA-256 `eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6`. It is rights-gate evidence only, not a historical holdout or tournament result.
- No raw market data collection or holdout acceptance occurred. Historical predictive superiority remains NOT PROVEN.

## Prospective shadow ledger
- `data/shadow/latest_run.json` blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e` still records latest source date 2026-12-18 and completion 2026-12-20 20:18:54 UTC; no new events on the latest recorded run.
- 350 events: 120 forecasts, 220 gate audits, 10 settlements. Recorded audit status VALID; raw_market_data_persisted=false.
- Independent ledger audit blob `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 0 errors, 0 input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only, not accuracy certification.
- Challenger scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: status NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS; zero matured candidate forecasts; 48 comparisons not tested; directional accuracy percentage N/A, not 0%.
- Trigger blob remains `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`, content `initial-shadow-run-2026-12-16`; no trigger update was made.

## TejHQ status and rights
- Fresh public lookup of `https://api.tejhq.dev/v1/status` was attempted via web and direct network access; web retrieval returned an internal access error and runtime DNS resolution failed. Current source trading_date and action feed therefore remain BLOCKED / UNKNOWN. Do not infer absence of corporate actions.
- Current terms page says updated 2026-11-26; personal use includes private research/backtesting/paper shadow, raw redistribution is prohibited, and TejHQ has no NSE/BSE/NSE Indices licence. Exchange-level rights remain independently unconfirmed.
- Public Hugging Face dataset page surfaced revision `8b41595`; its public data remains subject to personal-use-only boundaries. TejHQ's 18-Dec-2026 announcement says latest-close bulk parquet is Retail/Pro-only, so no paid bulk route used.
- No data trigger was pushed because a newer source date was not verified.

## Scenario and statistical acceptance
- Scenario matrix (symbol × horizon × month × regime) remains NOT TESTED comprehensively. January–June → July strict forward evaluation, monthly expanding windows, regime and event strata, paired baselines, date-cluster bootstrap, Holm correction, calibration and portfolio economics are not established by current evidence.
- Existing scorecard cannot support a pooled accuracy headline. Every accuracy percentage must retain numerator, denominator, coverage, abstentions, confidence intervals and LOW_POWER_NOT_PROVEN where sample/power is inadequate.
- The deployed API's fixed test_size=80 remains a validation-design defect for 21/60-session horizons under the current horizon-stepped fold scheme. Keep minimum sample rules; research patch only, no deployment.
- External human review NOT PERFORMED. Computational audit does not substitute for it.
- 126/252-session prospective outcomes NOT MATURED / NOT PROVEN.

## Evidence URLs and next actions
- PR #155: https://github.com/visvin02-tech/Market-Intel/pull/155
- Historical workflow: https://github.com/visvin02-tech/Market-Intel/actions/runs/50742362682
- TejHQ terms: https://tejhq.dev/data-terms
- TejHQ dataset: https://huggingface.co/datasets/tejhq/indian-markets/tree/main
- Next: retry the keyless TejHQ status endpoint; only trigger one shadow run if a strictly newer trading_date is verified. Continue rights-compliant scenario-engineering and statistical tests without raw data in repository/artifacts. Preserve all current restrictions.

## Acceptance
- Operational deployment identity: PASS.
- Historical wrapper/rights gate: PASS as a gate; historical data collection and holdout: BLOCKED.
- Latest recorded ledger structural integrity: PASS (not rerun in this hour; no ledger change).
- Predictive accuracy/superiority: NOT PROVEN.
- Scenario coverage: NOT TESTED.
- External human review: NOT PERFORMED.
- Overall MODEL-PROOF: NOT ACCEPTED / NOT 100%.
