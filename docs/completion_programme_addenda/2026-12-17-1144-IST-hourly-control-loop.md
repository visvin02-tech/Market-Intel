# MarketIntel hourly control-loop addendum — 2026-12-17 11:44 IST

## Evidence and status

- PR #155: OPEN, UNMERGED. Head branch `research/model-proof-framework-2026-12-16`, exact head `18b88cd6b8035b3ce838bfd880aa64a43f121863`; base/main SHA `62c1b52488922173495cfd00c9edd06d38bdc3e2`. PR: https://github.com/visvin02-tech/Market-Intel/pull/155
- Historical tournament workflow 49967244466: SUCCESS. Job `historical-tournament` completed chronological evaluation, independent mechanical audit, raw-cache deletion and derived-only artifact publication. Artifact 17078060776; SHA-256 `9b68bd9792dd5cb9344baaced7a8528815ee4786610bc77ffce65dee7dede525`. Run: https://github.com/visvin02-tech/Market-Intel/actions/runs/49967244466
- Dataset revision `30ddb6488a6fe41309ac0d78d7f346a3281f2a2b`; manifest hash `b1749ef59271c7ca51f8891b4d615dc9d4ed455407b482f6318a2622d90217b2`. Artifact is exploratory, personal-research-only, not product-cleared. Independent audit is mechanical reproducibility, not accuracy certification or external human review.
- Latest_run.json blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`; source trading date `2026-12-16`; 220 ledger events (60 forecasts, 160 gate audits, zero settlements), audit VALID, raw data persisted false. Latest source terms URL https://tejhq.dev/data-terms. Ledger remains unchanged; no settlement was justified.
- Direct TejHQ status URL https://api.tejhq.dev/v1/status could not be retrieved through the available web request in this run. Therefore no newer source trading date is established; no trigger was pushed; no inference about corporate-action absence was made. Retry next hourly run.
- Render forecast service `srv-dcai65p7lnhs73bkr7ng`: live deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Main service `srv-dc7rcbvlk1mc73fk1j1g`: live deploy `dep-dcfrpi6gekts73e5vq40`, commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. Current GitHub main/base SHA is `62c1b52488922173495cfd00c9edd06d38bdc3e2`; thus the main app deploy is behind current main. This is recorded as a release synchronization gap, not permission to deploy. No deployment or configuration change.
- Main SHA evidence: https://github.com/visvin02-tech/Market-Intel/commit/62c1b52488922173495cfd00c9edd06d38bdc3e2 . Live deploy records were read through Render; no secrets or environment values accessed.
- Current NSE terms retrieved 2026-12-17 prohibit systematic/automated website data collection and use of website content for virtual trading/simulation: https://www.nse.in/static/nse-terms-of-use . TejHQ terms last updated 2026-11-26 confirm personal-use limits and no NSE/BSE/NSE Indices licence: https://tejhq.dev/data-terms . OGD GODL applies only to qualifying shareable datasets with attribution: https://data.gov.in/Godl . No new dataset approved or integrated.
- Historical scorecard remains adverse versus zero-return; predictive superiority FAIL / NOT PROVEN. Extended independent recomputation of bootstrap, Holm, calibration, log loss and cost sensitivity OPEN. Portfolio backtest and sector/index tests NOT TESTED. Rights-cleared holdout BLOCKED. External human review NOT PERFORMED.
- Deployed API validation-window defect remains: hard-coded test_size=80 yields insufficient test origins for 21/60-session gates. No threshold weakened and no production patch deployed.
- All outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend; no NSE authorization request; no restricted data; no merge, deploy, trade, broker order or IPO application. Every decision NO_TRADE.

## Next actions

1. Retry TejHQ status and action feed; only update trigger once per genuinely new source trading date using current blob SHA.
2. Keep ledger immutable; independently audit after any permitted update.
3. Extend independent statistical recomputation without importing model_proof.py or forecast engine.
4. Preserve adverse historical findings; investigate model specification only on research folds, not the holdout.
5. Keep long-horizon prospective settlements BLOCKED / NOT PROVEN until actual maturation and complete action-adjusted evidence.
