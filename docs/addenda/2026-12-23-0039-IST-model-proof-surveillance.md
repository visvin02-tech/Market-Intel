# Model-proof surveillance — 2026-12-23 00:39 IST

## 2026-12-23 00:39 IST — scheduled MODEL-PROOF surveillance

Main HEAD observed: `d8a4d43d20b173d5eeb8d9e8e255453ef1df88b1` (latest commit timestamp 2026-12-22T18:16:27Z). PR #155 is CLOSED/MERGED at `731d98fdc8abfc8931c1b5adb33c666826143126`; the research branch's workflows remain scoped to `research/model-proof-framework-2026-12-16`, not main. Current main workflow blobs: shadow `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. PR #170 remains OPEN/DRAFT at `67012dc59d8abbbf64ce32714352b40afc6fcb54`; PR #171 OPEN/DRAFT at `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; PR #168 OPEN at `0630a3101e4b8b81dce247b73151c3a74489079c`. No merge or deployment performed.

Main shadow `latest_run.json` remains source trading date 2026-12-18, completed 2026-12-20T20:18:54Z; 10/10 symbols loaded; 350 ledger events (120 forecasts, 220 gate audits, 10 settlement events); 0 new events; 0 gate audits appended; raw_market_data_persisted=false; trading_authorized=false; deployed forecast engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. The settlement count is not matured candidate forecast outcomes. The ledger was inspected but no new independent audit was run in this turn; prior recorded structural audit SHA-256 is `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. Candidate scorecard remains 48 comparisons, 0 matured candidate forecasts/eligible outcomes, directional accuracy N/A, maturity coverage 0%; bootstrap/CI NOT TESTED.

Workflow activation blocker confirmed directly from current main YAML: both `model-shadow-validation.yml` and `model-proof-historical-tournament.yml` push filters name only the research branch. PR #170 proposes adding main but remains draft/open; no push trigger was changed. Historical workflow therefore has not been newly activated from main in this run. Historical data collection also remains behind the closed NSE rights gate; no flag or access control changed. The shadow workflow cannot be triggered by a main-branch trigger-file push until the branch filter is repaired and approved. No trigger was written.

TejHQ public terms page (last updated 2026-11-26) confirms keyless status availability, usually next-morning publication, no SLA on free plans, no raw redistribution, and no exchange licence; exchange-level reuse rights remain unconfirmed. TejHQ's own 2026-12-18 bulk-download announcement confirms latest-close whole parquet is a Retail/Pro feature, excluded by the $0 constraint. The direct status endpoint could not be read in this run; third-party service scans last observed it reachable on 2026-12-21, which is not a current trading-date confirmation. No date/action absence inferred and no settlement triggered.

Render forecast engine service `srv-dcai65p7lnhs73bkr7ng` remains LIVE on exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`, Free plan, branch `marketintel-forecast-engine-deploy`. No secrets/environment values read. The deployed API max horizon/test-fold limitation remains an engine defect; no deployment patch applied.

PASS: exact deployed engine pin; repository/PR/workflow/ledger state inspected; public data-terms review. BLOCKED: TejHQ current status/action freshness; main activation of shadow/historical workflows; historical dataset collection under the closed rights gate. NOT TESTED: fresh independent recomputation this run, scenario matrix (including strict Jan–Jun→July), untouched confirmatory holdout, complete paired benchmark/bootstrap/Holm evaluation, verified sector/index/event strata, full cost-aware portfolio simulation. NOT PROVEN: predictive superiority and 126/252-session prospective outcomes. External human review NOT PERFORMED. All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0; NO_TRADE. Next action: verify exact-head PR #170/171 checks and seek no merge absent approval; keep trigger unchanged until a newer source trading date is verifiable and main workflow activation is approved; continue only derived-data audit.

Evidence:
- https://github.com/visvin02-tech/Market-Intel/commit/d8a4d43d20b173d5eeb8d9e8e255453ef1df88b1
- https://github.com/visvin02-tech/Market-Intel/pull/170
- https://github.com/visvin02-tech/Market-Intel/pull/171
- https://github.com/visvin02-tech/Market-Intel/blob/main/.github/workflows/model-shadow-validation.yml
- https://github.com/visvin02-tech/Market-Intel/blob/main/.github/workflows/model-proof-historical-tournament.yml
- https://tejhq.dev/data-terms
- https://tejhq.dev/blog/bulk-parquet-downloads
