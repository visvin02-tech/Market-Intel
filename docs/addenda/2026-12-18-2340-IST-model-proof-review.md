# 2026-12-18 23:40 IST — hourly MODEL-PROOF review

## Current-head CI
PR #155 is OPEN and UNMERGED. Head: `72db771c1ae7926a8197d9bb73f9581b61c3869e`; comparison previously recorded against base `62c1b52488922173495cfd00c9edd06d38bdc3e2`. The main README blob currently resolves to `914e418e68ecc0fff786a033f68dbbd4ed8f18e1`; this is a blob SHA, not a branch commit SHA, so it must not be misrepresented as the main commit. Explicit compare against that blob returned 404. Branch synchronization status is therefore NOT RESOLVED in this run.

Current-head workflow runs:
- Model-proof framework tests: run 50347346191, job 155315402079, SUCCESS.
- IPO Intelligence V2: 50347346137, SUCCESS.
- Forecast service smoke: 50347347138, SUCCESS.
- Three-barrier recovery: 50347346152, SUCCESS.
- Public-source India market model tournament: 50347346121, job 155315568415, job SUCCESS but collection step SKIPPED.
- Live production acceptance smoke: 50347346284, SUCCESS.
- IPO pre-listing route smoke: 50347346365, SUCCESS.

Model-proof workflow had one deterministic-proof-tests job. Public-source job logs prove:
- 9 targeted tests passed in 0.14s.
- `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`.
- Strict 2025–2026 external collection/evaluation step was SKIPPED; no external market collection was attempted.
- Artifact 17249591914, 816 bytes, SHA-256 `13fcb8f8af03eb24b02c9572bf1cd0f6bffcfad504f0122bf9c98bcf59e27d55`. This is a small rights/environment evidence artifact, not a new scorecard or holdout result.
Workflow URL: https://github.com/visvin02-tech/Market-Intel/actions/runs/50347346121

## Render deployments
Latest observed live deployments:
- Research endpoint `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deployment `dep-dcidhitbedkc73ego4q0`.
- Forecast engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deployment `dep-dce26ogn74is738pe56g`.
- Main application `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, deployment `dep-dcfrpi6gekts73e5vq40`.
No deployment, merge or production change was made.

## Prospective shadow
Fetched `data/shadow/latest_run.json` from the research branch:
- Latest recorded trading date 2026-12-16.
- 60 forecasts, 160 gate audits, 0 settlements, 220 events.
- Stored audit status VALID, zero errors.
- Model code hash `ee4264a1408e5ae48f538e8806bc786e3817bd78ff6e6ace808ef1c4a91315f7`.
- Ledger SHA-256 previously recorded `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`.
The public status URL was attempted via web retrieval but is inaccessible in this run. Search-indexed third-party checks are not a substitute for the endpoint. No new trigger, settlement, or corporate-action inference was made. Stored ledger audit was inspected; independent script was not rerun in this run.

## Current public-source findings
TejHQ documentation and terms were freshly searched:
- Free key unlocks adjusted prices, delivery and symbol history, with 1,000 requests/day and 300/min; no card required: https://tejhq.dev/keys
- Terms updated 2026-11-26: personal use permitted, no NSE/BSE/NSE Indices licence held by TejHQ, exchange rights remain independent, raw data redistribution prohibited: https://tejhq.dev/data-terms
- Free keyless OHLCV/snapshot/actions/status; adjusted prices require free key; paid endpoints explicitly excluded: https://tejhq.dev/docs
- The TejHQ site says parquet runs to end of month before last, while API has newer data. This creates a freshness limitation for historical parquet backtests.
- NSE's own policy requires a relevant agreement for subscriber market data and restricts redistribution; its market-data vending pages list EOD/historical data as subscription products. Sources: https://nseindia.in/static/market-data/nse-data-policy and https://www.nse.in/static/nse-data-and-analytics/data-information-vending
- SEBI circular on public regulatory-mandated disclosures and free access/value-add use was found, but it does not by itself resolve exchange rights for the particular adjusted dataset/API: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/SEBI_Circular_25022022_1.pdf
No key was requested, no restricted/paid dataset accessed, no raw data persisted, and no authorization bypass attempted.

## Historical model evidence
Prior run-41 evidence remains the only completed full historical tournament in this programme. Its mechanical independent recomputation passed, but predictive superiority did not. No new historical scorecard was produced in this run because the latest tournament's data/evaluation step was skipped at the rights gate. Candidate ablations (unweighted vs balanced logistic, prior correction, chronological calibration, nonlinear challenger) remain NOT TESTED. Current 2022+ holdout remains exploratory/previously inspected, not an untouched confirmatory holdout.

## Acceptance
- Current-head CI: PASS (seven workflow runs above).
- Public-source test suite: PASS (9 tests); actual collection: BLOCKED / SKIPPED by rights gate.
- Historical reproducibility: PASS for prior run-41 mechanical audit only.
- Predictive superiority: NOT PROVEN.
- Shadow stored ledger integrity: PASS as previously recorded; no new audit execution.
- Shadow freshness/settlements: BLOCKED; source date not verified; 0 settlements.
- Sector/index and full portfolio economics: NOT TESTED.
- External human review: NOT PERFORMED.
- Long-horizon prospective outcomes: NOT MATURED.
- Data rights: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; exchange-level rights unconfirmed.
- Spend: $0. Decisions: NO_TRADE.

Next actions: continue current-head CI; resolve correct main commit reference before branch sync; run development-only candidate ablations without touching holdout; retry TejHQ status next run; preserve append-only forecasts and settle only with complete adjusted price and corporate-action evidence.
