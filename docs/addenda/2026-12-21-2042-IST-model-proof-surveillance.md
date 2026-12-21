# MarketIntel model-proof surveillance — 2026-12-21 20:42 IST

**Scope:** Read-only repository, workflow, ledger and deployment inspection; public-source rights screening; append-only documentation; minimal draft CI activation fix. No raw market data downloaded, no trigger changed, no merge/deployment, no spending or investment execution.

## Repository and workflows

- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) is confirmed CLOSED/MERGED. Research head: `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit: `731d98fdc8abfc8931c1b5adb33c666826143126`.
- Main branch at inspection: `3b296f47702371f8615d521cd77b2107b45da7b2`.
- Main-branch bounded checks: framework tests 50742362673 PASS; challenger tests 50742362648 PASS; recovery checks 50742362743 PASS; historical tournament wrapper 50742362682 SUCCESS with strict data collection skipped by the rights gate. Live production acceptance smoke 50742362630 FAIL: app release SHA mismatch. The failure was not blindly retried.
- Main merge commit combined status endpoint returned no status entries.
- Root cause found: both `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml` have push branch filters limited to `research/model-proof-framework-2026-12-16`. Consequently, post-merge main-branch trigger-file pushes do not auto-launch these workflows. Both retain `workflow_dispatch`.
- Draft [PR #170](https://github.com/visvin02-tech/Market-Intel/pull/170) adds `main` to both branch filters. Head `bd180ee5724f552e6865e4dfd2da89047d2cb798`; base main `3b296f47702371f8615d521cd77b2107b45da7b2`. It is draft, unmerged, undeployed; CI and workflow-dispatch verification remain pending.

## Render deployment pins

- Forecast engine: LIVE deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint: latest listed LIVE deploy `dep-dcidhitbedkc73adfa8g`? No: service ID `srv-dcidcj7lot8c73adfa8g`, deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secrets or environment values read; no deployment action performed.

## Prospective shadow ledger

- Ledger blob: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- Latest run blob: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; source trading date 2026-12-18; zero new events and zero new gate audits.
- Independent audit blob: `8344710f20407a649c412d50df4c778adeada987`; PASS_LEDGER_INTEGRITY, zero errors and zero reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only, not accuracy certification or external human review.
- Challenger scorecard blob: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; zero matured candidate forecasts, all 48 predeclared comparisons NOT TESTED. Candidate directional accuracy N/A (no eligible matured outcomes), not 0%.
- Existing AXISBANK 252-session diagnostic: 1/10 correct = 10% directional accuracy; balanced accuracy 10%; ROC-AUC 0.04; Brier 0.379142 versus base 0.278839 (negative skill); return MAE 0.348667 versus zero baseline 0.291201. LOW_POWER_NOT_PROVEN; caller/source data not independently authenticated; not pooled or confirmatory.

## Source freshness and rights

- Attempt to open `https://api.tejhq.dev/v1/status` returned an internal access error from the web retrieval service. No current `trading_date` or corporate-action feed was established.
- Repository latest date remains 2026-12-18. Trigger file blob `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970` was not changed; no duplicate or speculative run triggered.
- TejHQ data terms: https://tejhq.dev/data-terms (last updated 2026-11-26). Terms restrict use to personal research; provider states it holds no NSE/BSE exchange licence. Exchange-level reuse rights remain independently unconfirmed.
- Hugging Face dataset card: https://huggingface.co/datasets/tejhq/indian-markets. It describes adjusted-price and corporate-action trees, but data derives from exchange-published files and provider cannot grant exchange rights.
- NSE raw research portal: https://data.nseindia.com/raw-data. NSE first-basket data list: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/Data%20list%20under%20NSE%20Data%20Sharing%20Policy%20for%20Research%20and%20Analysis_20250728.pdf. These sources help identify public EOD reports but do not by themselves establish complete adjusted total-return history, a point-in-time frozen top-50 cohort, all event publication timestamps, or unrestricted bulk reuse.
- SEBI 2022-02-25 circular: https://www.sebi.gov.in/sebi_data/attachdocs/feb-2022/1645780830035.pdf. Free public disclosure/download policy does not remove separately identified chargeable datasets or exchange-specific conditions.
- No restricted/chargeable dataset accessed, no authorization requested, no paid source used.

## Acceptance matrix

| Gate | Status | Evidence / blocker |
|---|---|---|
| Deterministic framework tests | PASS | Run 50742362673 |
| Challenger primitive tests | PASS | Run 50742362648 |
| Recovery checks | PASS | Run 50742362743 |
| Historical tournament bounded wrapper | PASS | Run 50742362682; strict data collection skipped |
| Historical adjusted top-50 holdout | BLOCKED | Source-rights gate; no complete rights-cleared PIT dataset |
| Shadow append-only integrity | PASS | 350 events; independent audit zero errors |
| Candidate prospective accuracy | NOT TESTED | 0 matured candidate forecasts; 48 comparisons untested |
| 252-session diagnostic | LOW_POWER_NOT_PROVEN | 1/10 correct (10%); adverse Brier/MAE versus baseline |
| Monthly expanding-window scenario matrix | NOT TESTED | No complete derived forecast matrix |
| Sector/index scenario strata | NOT TESTED | Verified sector/index point-in-time inputs unavailable in current source entitlement |
| Full portfolio economics | NOT TESTED | Existing per-forecast cost proxy is not portfolio simulation |
| Main-branch automatic workflow trigger | BLOCKED / PATCH PROPOSED | Draft PR #170; not merged or verified |
| External human review | NOT PERFORMED | Computational audit is not human review |
| 126/252 prospective maturity | NOT PROVEN | Outcomes not matured |

**Overall:** no predictive-superiority acceptance. Every signal remains NO_TRADE. Research results are PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend.
