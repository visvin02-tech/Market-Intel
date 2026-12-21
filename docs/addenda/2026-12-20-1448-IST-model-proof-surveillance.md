# 2026-12-20 14:48 IST — MODEL-PROOF surveillance addendum

## Repository and workflow evidence

- PR #155: OPEN / UNMERGED; branch `research/model-proof-framework-2026-12-16`; exact head `a52d61e094d19ff27a7f4f9b0077966b3b18c30d`; base/main SHA `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Exact-head pull_request workflows: 7/7 completed SUCCESS. Run IDs: 50600924701 (IPO Intelligence V2), 50600924661 (model-proof framework tests), 50600924663 (production acceptance smoke), 50600924708 (IPO pre-listing smoke), 50600924667 (forecast service smoke), 50600924648 (public-source India market model tournament), 50600924642 (three-barrier recovery).
- Historical tournament run 50600924648; job 156135622170. Compile/targeted tests and rights gate passed; step “Collect official EOD and evaluate strict 2025-2026 holdout” was SKIPPED. Log explicitly records `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; no external data collection attempted.
- Artifact 17355244953, name `marketintel-core-eod-holdout-20261214`, 816 bytes. This is a rights-gate/environment artifact, not historical scorecard evidence. Workflow log reports artifact ZIP SHA-256 `b22a4b8e31627dae05f15d2e2eea0bf10f2c7ef5fd5b7e11de189edfa9eec5bd`.
- Current shadow `latest_run.json` blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`; source/latest trading date remains 2026-12-16, 60 forecasts, 160 gate audits, 220 events, zero settlements, stored status VALID, no raw market data persisted. Ledger blob SHA `3852cd87733eba6c889f1b343d89709bb49e63f7`; trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- Independent shadow audit source SHA `5ca83121e21d480484832324baf5f2d7e51ef98f`. It recomputes event hashes and append-only relationships; it does not certify predictive accuracy or constitute external human review. A separate local recomputation was not accepted in this run because the independent JS canonicalization did not match Python JSON number serialization; no ledger-integrity failure is inferred from that incompatible check.
- Render latest deployment inspection: research endpoint `1205f3dc69629eb9095812a8f9da2e5f853024ce` LIVE; forecast engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` LIVE; main application `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` LIVE. No deploy/configuration/secret/database/security changes.

## Public source and rights review

- Fresh TejHQ terms page remains revision 2026-11-26: https://tejhq.dev/data-terms . TejHQ states personal-use research/backtesting/paper use is permitted under its terms, raw data redistribution is prohibited, and TejHQ has no NSE/BSE/NSE Indices licence; exchange-level rights remain independently unconfirmed.
- Fresh Hugging Face dataset card: https://huggingface.co/datasets/tejhq/indian-markets . The dataset is month-lagged; latest visible daily partition metadata is not a substitute for API status or a complete current action feed. A public commit page showed revision 519711479b936fdeb4517aa5c0d1e27ba3911afb; exact usable dataset revision and complete action coverage were not validated for this run.
- Direct GET https://api.tejhq.dev/v1/status failed via available web and container retrieval routes. Therefore no source trading date or action-feed completeness is inferred; no trigger update and no new shadow run were initiated.
- NSE Data & Analytics page: https://www.nse.in/static/nse-data-and-analytics/data-information-vending (updated 2026-04-24) lists real-time, EOD/historical and corporate-data products and pricing effective 2026-04-01. NSE data policy: https://www.nseindia.in/static/market-data/nse-data-policy . No restricted or chargeable data accessed.

## Acceptance state

- Exact-head engineering CI: PASS 7/7.
- Historical tournament workflow execution: PASS; actual collection/holdout: BLOCKED by the closed rights flag. Historical predictive superiority: NOT PROVEN.
- Shadow ledger stored integrity: PASS as recorded in latest_run only; fresh independent Python-script audit: NOT RUN. Shadow freshness/action feed: BLOCKED. Settlements: 0.
- 21/60-session deployed validation defect remains; do not lower sample thresholds. 126/252 horizons remain diagnostic-only and long-horizon prospective outcomes are NOT MATURED.
- Full portfolio economics, turnover/drawdown/risk-adjusted simulation, verified sector/index tests: NOT TESTED.
- External human review: NOT PERFORMED.
- All outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE. Spend $0. No merge, deployment, rights bypass, credential request, live execution or raw-data persistence.

Next action: retry status/action-feed retrieval on the next hourly run; if a newer source trading date is verified, trigger exactly once using the current trigger blob SHA. Continue bounded engineering checks without repeating unchanged failed jobs. Historical scorecard remains blocked until eligible data access is independently established; do not claim 100%.
