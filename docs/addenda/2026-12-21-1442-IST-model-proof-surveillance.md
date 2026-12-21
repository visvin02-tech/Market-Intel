# MODEL-PROOF surveillance — 2026-12-21 14:42 IST

## Scope and safety
Scheduled inspection of repository, exact deployed Render revisions, historical workflow evidence, prospective shadow ledger and current public source/terms. No spend, restricted data access, credential request, authorization change, raw market data download, merge, deployment, DB migration, secret change or execution. All decisions remain NO_TRADE. TejHQ-derived work remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; exchange-level reuse rights remain unconfirmed.

## Repository and deployment identity
- PR #155 was observed CLOSED/MERGED at 2026-12-21 06:22 UTC (11:52 IST), merge commit 731d98fdc8abfc8931c1b5adb33c666826143126. This run did not perform that merge.
- Current main: 934af443d0e3ccb8f1d91471351f53c76b9bcfa5.
- Main Render service latest live deployment: dep-dckcbg56e07s73fj0r9g, commit 934af443d0e3ccb8f1d91471351f53c76b9bcfa5; free plan; live.
- Forecast service latest live deployment: dep-dce26ogn74is738pe56g, exact commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; free plan; live. The deployment pin is unchanged.
- PR #168 remains OPEN, unmerged, head 0630a3101e4b8b81dce247b73151c3a74489079c. No action taken on it.
- Main push workflows 50742394146, 50742391838 and 50742391953 completed SUCCESS. PR #155 head checks 50740897012, 50740896968, 50740897109, 50740896972, 50740896983, 50740897033, 50740896991 and 50740897056 completed SUCCESS. These are engineering/route checks, not model-accuracy proof.

## Historical tournament
- Workflow file: .github/workflows/model-proof-historical-tournament.yml, blob 21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4.
- PR #155 workflow run 50740896972; job 156575791704. Bounded CPU tests and compile passed. Step “Collect official EOD and evaluate strict 2025-2026 holdout” was SKIPPED because MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false.
- Artifact 17412341941, 816 bytes, SHA-256 43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd. This is gate/environment evidence, not a historical holdout or accuracy evidence.
- No attempt to change the rights flag or rerun the same blocked collection.

## Prospective shadow ledger
- Latest committed latest_run.json blob: aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; it records latest trading date 2026-12-18, completed 2026-12-20T20:18:54Z, forecast engine pin 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636, 10/10 symbols loaded, 0 new events, 0 gate audits appended, 350 events total, raw_market_data_persisted=false and trading_authorized=false.
- Ledger blob: b0acedac7f0824c503040211e39ae280da1e946a; 350 lines: 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- Independent audit blob: 8344710f20407a649c412d50df4c778adeada987; PASS_LEDGER_INTEGRITY, zero errors, zero input reconstruction mismatches; ledger SHA-256 c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f. Audit explicitly says predictive accuracy NOT_CERTIFIED_BY_THIS_AUDIT and external human review NOT_PERFORMED.
- Challenger scorecard blob: 579bdfa624cecb070b95f1cb8b6fd1e4b2af4263; 48 predeclared comparisons, 0 matured candidate forecasts, all 48 status NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS; directional accuracy fields null, not 0% or 100%.
- No settlements appended. The 10 existing settlements do not establish matured challenger comparisons; scorecard reports zero matched matured candidate forecasts.

## TejHQ status and public source review
- Direct lookup of https://api.tejhq.dev/v1/status was attempted through the available web retrieval route but returned an access/internal error. No current source trading_date or corporate-action feed was established. latest_run.json remains dated 2026-12-18; no trigger change and no shadow dispatch were made.
- Public dataset page: https://huggingface.co/datasets/tejhq/indian-markets/tree/main; surfaced revision 8b41595 (verified). It is not evidence of a new trading date in the API.
- Terms: https://tejhq.dev/data-terms, last updated 2026-11-26 per the page. Data terms and dataset card state personal/research use and that TejHQ has no exchange licence; exchange rights remain unconfirmed.
- TejHQ 2026-12-18 bulk-parquet announcement: https://tejhq.dev/blog/bulk-parquet-downloads; latest-close bulk downloads are Retail/Pro tier, so not used.
- RBI DBIE: https://data.rbi.org.in and April 2026 RBI DBIE handbook https://rbi.org.in/SCRIPTs/PublicationsView.aspx?id=24094 provide official macro series context, but this run did not establish a series-specific licence and release timestamp matrix; macro feature ingestion remains NOT TESTED.
- OGD GODL-India terms: https://data.gov.in/Godl permit reuse for datasets actually carrying the licence; no suitable verified Indian equity price/index series with point-in-time publication timestamps was established in this run.

## Acceptance matrix
- Engineering CI and live deployment identity: PASS (does not imply model proof).
- Shadow ledger structural integrity: PASS.
- Historical holdout: BLOCKED by explicit source-rights approval gate; artifact is gate-only.
- Candidate directional accuracy and challenger superiority: NOT PROVEN; 0 matured candidate comparisons.
- Scenario matrix (Jan-Jun -> Jul, rolling monthly, regime/sector/news/liquidity strata): NOT TESTED.
- Sector/index tests: NOT TESTED where verified labels/index source and rights are absent.
- Portfolio economics (chronological weights, turnover, fees, slippage, taxes, drawdown, risk-adjusted comparison): NOT TESTED.
- 21/60-session deployed validation fold-size defect: OPEN; no production change.
- 126/252-session prospective maturity: NOT PROVEN; horizons have not matured.
- External human review: NOT PERFORMED. Independent scripts are computational checks only.
- Overall 100% proof: NOT ACCEPTED.

## Next action
Retry TejHQ status on the next scheduled run. If a newer trading_date is verified, compare it to latest_run.json and update data/shadow/trigger.txt once using the current blob SHA; otherwise leave it unchanged. Continue rights-compliant engineering and scenario harness work without accessing restricted/chargeable data. Keep NO_TRADE and do not deploy or merge research changes.
