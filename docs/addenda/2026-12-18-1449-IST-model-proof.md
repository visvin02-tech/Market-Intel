# Model-proof surveillance addendum — 2026-12-18 14:49 IST

**Repository:** visvin02-tech/Market-Intel  
**PR:** https://github.com/visvin02-tech/Market-Intel/pull/155  
**Branch:** research/model-proof-framework-2026-12-16  
**Scope:** Scheduled read-only verification. No merge, deployment, rights change, paid access, data download, broker action or trading.

## Repository and CI
- PR #155 remains OPEN and UNMERGED. Exact head: `2f693419c76fc1c3170ff3819fdcae6dd3d9f66f`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Exact-head framework run `50255053547`: PASS. Three-barrier `50255053521`, forecast smoke `50255053531`, production smoke `50255053536`, IPO pre-listing `50255053624`, IPO V2 `50255053620`: PASS. These are software/route tests, not predictive proof.
- Historical wrapper `50255053622`: workflow SUCCESS, but job `core-eod-holdout` step “Collect official EOD and evaluate strict 2025-2026 holdout” was SKIPPED after the source-rights gate. Artifact `17208330889`, 816 bytes, SHA-256 `ffcf19d447b1f1619738814553cf984584517ad30bb91432eb2059e66f8f5c7c`; receipt only, no historical metrics. Status: BLOCKED / NOT TESTED. No rights flag changed.
- Render forecast engine latest deployment remains LIVE: `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Logs show /health 200 and /decision 409 (fail-closed decision contract). No environment values/secrets read.

## Prospective shadow
- `latest_run.json` blob `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`: source date 2026-12-16; 10/10 symbols; 60 new forecasts and 60 gate audits in recorded run; cumulative ledger 220 events (60 forecasts, 160 gate audits, 0 settlements); source rights PERSONAL_USE_ONLY / EXCHANGE_RIGHTS_UNCONFIRMED; no raw market data persisted.
- Independent ledger audit blob `4d0b33700517420775a9347c3de9cd992a386fd9`: PASS_LEDGER_INTEGRITY, zero errors, zero input reconstruction mismatches; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. This does not certify predictive accuracy.
- Trigger file unchanged: `initial-shadow-run-2026-12-16`, blob `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- Direct public status URL https://api.tejhq.dev/v1/status was inaccessible in this run. No newer source trading date established; no trigger update, collection or settlement. Corporate actions are not assumed absent.

## Public source and rights review
- Current public Hugging Face dataset README shows revision `8a5612e` and explains that parquet lags API by more than a month; adjusted price/action/universe trees are available, but exchange rights remain independently unresolved. Source: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md
- TejHQ data terms are updated 2026-11-26. They state no NSE/BSE/NSE Indices licence, MIT applies to code not data, private personal research is permitted, and raw-data publication/redistribution is prohibited. Source: https://tejhq.dev/data-terms
- Dataset/API data must remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No raw data downloaded, stored in repository/artifacts, or redistributed.

## Acceptance matrix
- Engineering/route CI: PASS (software only).
- Shadow ledger integrity: PASS (not accuracy).
- Historical holdout: BLOCKED / NOT TESTED (rights gate skips collection).
- Prospective source freshness/new append: BLOCKED (status endpoint inaccessible; latest recorded date remains 2026-12-16).
- Predictive superiority: NOT PROVEN.
- Portfolio economics: NOT TESTED.
- 126/252-session outcomes: NOT MATURED.
- External human review: NOT PERFORMED.
- Every decision remains NO_TRADE; spend $0.

## Next actions
Retry the documented public status endpoint next scheduled pass. Continue only if a newer trading date is observed; preserve one trigger per date. Historical testing must remain blocked until a genuinely rights-permitted data route is available; do not bypass NSE authorization. Keep 21/60-session deployed-engine fold-size defect open and do not relax minimum sample requirements.
