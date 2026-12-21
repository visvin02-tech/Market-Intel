# MarketIntel MODEL-PROOF surveillance — 2026-12-21 19:41 IST

**Scope:** Read-only repository, workflow, Render and public-source review; append-only documentation. $0 spend. No raw market bars downloaded or persisted; no data-rights or authorization changes; no trade or broker action.

## Repository and deployment state

- PR [#155](https://github.com/visvin02-tech/Market-Intel/pull/155) is now **MERGED**, observed in GitHub at 2026-12-21 12:22:17 UTC. Merge commit: `731d98fdc8abfc8931c1b5adb33c666826143126`; PR head at merge: `68a65bb20c65750968db17ce7167c6ce9492a539`; base SHA: `62c1b52488922173495cfd00c9edd06d38bdc3e2`. This run did not perform the merge. The prior instruction had said not to merge without explicit approval; this run cannot establish the approval provenance. No rollback or further merge action taken.
- The merged PR adds the model-proof, shadow and historical tournament research framework. Its historical tournament workflow is configured for pushes to the research branch or manual dispatch; no run for the merge commit was returned for that workflow. The shadow workflow is also branch-filtered to the research branch and was not run on this main-branch merge.
- Main-branch workflow run 50742362682, “Public-source India market model tournament”, completed with its bounded tests and rights check passing, but its actual EOD/strict-holdout collection step was **SKIPPED**. Artifact 17412158476 is 816 bytes, SHA-256 `eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6`; it is rights-gate evidence only, not model-performance evidence.
- Main-branch live production acceptance smoke run 50742362630 failed. Job 156582527943 waited for the expected release SHA `731d98fdc8abfc8931c1b5adb33c666826143126`, but the live app consistently reported `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` (HTTP 200) until timeout. Root cause evidenced by the log: deployed application commit mismatch, not a forecast accuracy result. No unchanged rerun started.
- Forecast-engine Render service remains pinned to live deployment `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy `dep-dce26ogn74is738pe56g`). No service config, environment values, secret or deployment was changed.

## Shadow ledger and prospective status

- `data/shadow/latest_run.json` remains dated 2026-12-18; pinned forecast engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; 10/10 symbols; 120 forecasts, 220 gate audits, 10 settlements, 350 events; zero new events and zero new gate audits in that run; raw data persistence false.
- Independent ledger record reports `PASS_LEDGER_INTEGRITY`, 350 events, 120 forecasts, 220 gate audits, 10 settlements, zero errors and zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This certifies ledger structure only, not predictive accuracy; external human review remains NOT PERFORMED.
- TejHQ `/v1/status` was attempted through the public lookup path but remained inaccessible. Therefore no newer source trading date or action feed was verified. Trigger `data/shadow/trigger.txt` remains `initial-shadow-run-2026-12-16`; no trigger was changed and no shadow workflow was started. Latest known date remains 2026-12-18, not proof that no later data/action exists.

## Predictive evidence and acceptance

- Existing candidate diagnostic at 252 sessions remains adverse and LOW_POWER_NOT_PROVEN: 10 OOS forecasts across two folds; directional accuracy 10% (1/10), ROC-AUC 0.04, Brier 0.379142 vs expanding-base-rate Brier 0.278839 (negative skill), return MAE 0.348667 vs zero-return MAE 0.291201, strategy compounded return -80.22% vs same-origin buy-and-hold -27.87%. Only three strategy trades; the simplified strategy excludes important portfolio costs and constraints. These are research diagnostics, not prospective matured outcomes.
- Candidate challenger scorecard still has zero matured prospective outcomes; directional accuracy is N/A, not 0%. No supported headline accuracy or predictive-superiority claim.
- Historical top-50 strict holdout, month-by-month scenario matrix (including Jan–Jun to July), per-symbol/horizon/regime accuracy, date-cluster bootstrap, Holm-adjusted comparisons and full constrained portfolio economics remain BLOCKED / NOT TESTED. Sector/index and event-labelled scenarios remain NOT TESTED where verified labels are absent. 126/252-session prospective outcomes remain NOT MATURED / NOT PROVEN.
- The deployed API's horizon-scaled test-fold defect (fixed test size 80, inadequate origins for 21/60-session folds) remains open for a separate research-only patch; no production change.

## Public data-rights screening

- TejHQ terms page states it was updated 2026-11-26, limits the data to personal use under its terms, prohibits raw data redistribution, and states TejHQ holds no NSE/BSE/NSE Indices licence. Exchange-level rights remain unconfirmed: https://tejhq.dev/data-terms. This source remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- OGD India licence text permits specified reuse with attribution subject to the licence: https://data.gov.in/Godl. Dataset-specific access type, release timestamps and applicability still require verification before any series is used. RBI DBIE research access was located, but series-specific reuse terms and publication timestamps remain unverified: https://www.rbi.org.in/Scripts/Righttoinfoact.aspx. No new series was ingested.
- SEC EDGAR is not Indian price data; no use made for this market-price validation.

## Status and next action

- CI bounded framework/challenger/recovery checks: PASS on the current main-branch push (runs 50742362673, 50742362648, 50742362743). This establishes code/test mechanics only.
- Historical strict holdout: BLOCKED by closed source-rights gate; no external collection attempted.
- Prospective shadow: BLOCKED pending a fresh accessible TejHQ status/action feed and next triggerable research-branch run.
- Deployment verification: FAIL due expected-release commit mismatch; no retry until the deployment state is reconciled.
- Accuracy/superiority: NOT PROVEN. External human review: NOT PERFORMED. All decisions: NO_TRADE.
- Next run: re-check TejHQ status and action feed; inspect current shadow branch and latest ledger; reconcile the live app release SHA without changing production; continue rights-compliant data-source screening. Do not weaken gates or treat the 816-byte rights artifact as a scorecard.

