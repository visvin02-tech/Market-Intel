# MarketIntel MODEL-PROOF surveillance — 2026-12-23 06:44 IST

Scope: private personal research / paper shadow only. $0 spend. No live execution. Every decision remains NO_TRADE. TejHQ-derived evidence remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; exchange-level reuse rights are unconfirmed.

## GitHub exact-head observations
- Repository: visvin02-tech/Market-Intel.
- PR #168 head `0630a3101e4b8b81dce247b73151c3a74489079c`, open, ready for review, not merged. Its five exact-head workflows were independently retrieved by commit SHA and all completed successfully: recovery run 50744915825; forecast smoke 50744915834; production acceptance 50744915840; IPO route smoke 50744915864; release gate 50744915957. This proves PR-branch checks only; it does not mean the correction is on main.
- PR #169 head `c1f21d02fd418462641a87742cfa098a622ba0e9`, open, not merged. Forecast engine CI run 50800500661 and access-hardening CI run 50800500804 completed successfully. It targets `marketintel-forecast-engine-deploy`, not main, and is not the deployed engine.
- PR #170 head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, draft, open, not merged. Exact-head pull_request workflow lookup returned no runs. It proposes main activation of shadow and historical workflows.
- PR #171 head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`, draft, open, not merged. Exact-head pull_request workflow lookup returned no runs.
- PR #172 head `44bda3cf5d7d0533526ae8bbe1f132e84410566c`, draft, open, not merged.
- Main workflow files currently fetched from main still list only `research/model-proof-framework-2026-12-16` under push branches for both `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml`. A push to main does not trigger these workflows under the current configuration. No workflow_dispatch was run.
- No PR was merged, no workflow was retried, and no production deployment was triggered.

## Render deployment observations
- Forecast engine: service `srv-dcai65p7lnhs73bkr7ng`; latest deployment `dep-dce26ogn74is738pe56g` is LIVE at exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Deployment record updated 2026-12-22 09:34:03Z; deployment completed 2026-12-11 16:24:32Z.
- Main app: service `srv-dc7rcbvlk1mc73fk1j1g`; latest deployment `dep-dckcbg56e07s73fj0r9g` is LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Deployment record updated 2026-12-23 00:11:17Z; deployment completed 2026-12-21 06:23:50Z.
- Render account service listing also contains research endpoint and two preview web services. No secrets or environment values were read.

## Shadow state
- Main `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Its recorded run completed 2026-12-20 20:18:54Z and reports latest trading date 2026-12-18; 10/10 requested symbols loaded; 0 new events; 0 gate audits appended; forecast engine pin matches; raw_market_data_persisted=false; trading_authorized=false.
- Recorded ledger audit: VALID, 350 events, 120 forecasts, 220 gate audits, 10 settlements, no recorded audit errors.
- Main `data/shadow/independent_audit.json` reports PASS_LEDGER_INTEGRITY, 350 events, 120 forecasts, 220 gate audits, 10 settlements, zero input reconstruction mismatches. This is a structural/hash audit only, not accuracy certification or external human review.
- Main `data/shadow/challenger_scorecard.json` reports zero matured candidate settlements; directional accuracy and calibration metrics are null/not tested; bootstrap has zero date clusters. No prospective accuracy percentage is available.
- Trigger file blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970` still contains `initial-shadow-run-2026-12-16`; no trigger was changed.
- Direct public status endpoint https://api.tejhq.dev/v1/status was inaccessible to the web retrieval attempt. Current source trading date and action feed are therefore BLOCKED / NOT VERIFIED. Do not infer no corporate action; no forecast settlement or new-date trigger was made.

## Source-rights check
- TejHQ terms URL: https://tejhq.dev/data-terms; displayed revision 2026-11-26, retrieved 2026-12-23.
- Terms state personal research/backtesting/paper use is free, raw data redistribution is prohibited, and TejHQ holds no NSE/BSE/NSE Indices licence. Exchange terms apply independently. Source data remains personal research only and not product-cleared.
- No Aswin dataset, Yahoo automated scraping, restricted endpoint, paid dataset or paid infrastructure was used.

## Acceptance matrix
- PASS (PR branch only): PR #168 five required exact-head workflow runs.
- PASS (PR branch only): PR #169 two forecast/access CI runs.
- PASS (recorded, not rerun in this hour): structural shadow ledger audit.
- PASS: Render latest deployment records show forecast engine and main app LIVE at the commits above.
- BLOCKED: main shadow/historical automatic push activation; current TejHQ status/action freshness.
- NOT TESTED: fresh historical tournament, full frozen top-50 scenario matrix, Jan–Jun to July strict forward scenario, per-symbol/month/regime accuracy, full paired baselines, date-cluster bootstrap, Holm-adjusted inference and chronological portfolio simulation.
- NOT PROVEN: predictive superiority and 126/252-session prospective outcomes.
- NOT PERFORMED: external independent human review.

## Next actions and residual risks
1. Obtain appropriate review/approval for PR #168; do not merge automatically.
2. Review PR #170/171 exact-head changes and checks; do not promote drafts without passing checks and approval.
3. Keep deployed forecast engine pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; PR #169 calibration remains undeployed.
4. Retry documented TejHQ status/action check on the next scheduled run; only trigger once for a positively verified newer trading date.
5. Keep the 21/60-session deployed validation fold-size defect open; do not relax minimum samples.
6. No raw bars in repository/artifacts, no data-rights changes, no spending, no production deployment, no trading.
