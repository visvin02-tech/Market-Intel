# 2026-12-20 17:39 IST — scheduled MODEL-PROOF surveillance

## Exact-head CI
PR #155 is OPEN/UNMERGED. Exact head: `f5dd13474d7d7fc581125a6fbc0694bfcb96e662`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`. Seven pull_request workflows tied to this exact head completed SUCCESS:
- 50617897149 — Public-source India market model tournament
- 50617897131 — three-barrier recovery
- 50617897151 — deterministic model-proof tests
- 50617897160 — IPO Intelligence V2
- 50617897145 — production read-only acceptance
- 50617897116 — isolated forecast service smoke
- 50617897120 — IPO pre-listing smoke

Model-proof job 156188830648: `python -m py_compile model_proof.py tests/test_model_proof.py`; 21 tests passed. Forecast job 156188731593: health HTTP 200; `/decision` returned HTTP 409 `MODEL_DECISION_GATE_DISABLED`; live market data false; broker execution false. This is contract/safety verification, not predictive accuracy.

## Historical tournament
Run 50617897149, job 156188859877, succeeded its bounded checks: compilation and 9 tests passed. The log explicitly sets `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`, writes `BLOCKED_DATA_RIGHTS_REVIEW`, and states no external data collection was attempted. Strict holdout and actual tournament remain NOT EXECUTED. Artifact 17363235096, 816 bytes, SHA-256 of uploaded ZIP `f88cb5af1f0ab8313f434ac164088cde8c5eb6bf58547a3043d99b6a45342da0`; it is rights-gate/environment evidence only, not a scorecard. Do not interpret workflow SUCCESS as a historical backtest.

## Shadow ledger
`latest_run.json` remains source date 2026-12-16, 60 FORECAST events, 160 GATE_AUDIT events, 220 total, zero settlements, stored status VALID, raw_market_data_persisted=false. latest_run blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`; ledger blob SHA `3852cd87733eba6c889f1b343d89709bb49e63f7`; trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`. No ledger update occurred, so no new audit artifact was produced in this run. The stored integrity state is not a fresh audit and does not certify accuracy.

The public TejHQ docs page currently states last ingest 2026-12-18, published 2026-12-19 01:53 IST, but direct retrieval of `https://api.tejhq.dev/v1/status` failed in this run. Therefore the required API `trading_date` is NOT VERIFIED, action feed completeness is NOT VERIFIED, and no trigger or settlement was fabricated. Retry next run. The API docs say `/v1/status` is keyless and exposes the authoritative `trading_date`; use only documented endpoints.

## Candidate diagnostics and data provenance
The ledger contains candidate-validation diagnostics across horizons, but records label their data provenance `USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED`. They are not acceptable independent historical proof. Results are mixed; the stored 252-session AXISBANK diagnostic remains adverse (AUC 0.04; Brier 0.3791 versus baseline 0.2788). Do not average these diagnostics into an accuracy percentage or claim superiority. Date-cluster bootstrap, Holm-corrected family-level acceptance, calibration acceptance, and full portfolio economics remain NOT PROVEN/NOT TESTED. Sector/index tests remain NOT TESTED.

## Render
Read-only deploy listing confirms all three services LIVE:
- research endpoint `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`;
- forecast engine pinned `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`;
- main application `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, deploy `dep-dcfrpi6gekts73e5vq40`.
No deployment, merge, environment, secret, database, or security changes.

## Rights and source screening
TejHQ terms page revision 2026-11-26 confirms personal-use-only terms, no raw-data redistribution, and no NSE/BSE/NSE Indices licence; exchange rights remain independently unconfirmed. URL: https://tejhq.dev/data-terms. NSE's official data-vending page lists EOD/historical data as separate products; page updated 2026-04-24: https://www.nse.in/static/nse-data-and-analytics/data-information-vending. No paid/restricted source accessed; no credentials requested.

## Acceptance
- Exact-head engineering CI: PASS (7/7).
- Historical collection and holdout: BLOCKED by false rights-approval flag; no rights bypass.
- Historical predictive superiority: NOT PROVEN.
- Shadow stored ledger integrity: VALID (stored prior result only); fresh audit NOT RUN.
- Shadow freshness/action feed: BLOCKED pending direct API status/action confirmation.
- Deployed 21/60-session validation design defect: unresolved; do not weaken sample thresholds.
- Portfolio economics and sector/index tests: NOT TESTED.
- 126/252-session prospective outcomes: NOT MATURED.
- External human review: NOT PERFORMED; independent scripts are computational checks only.

Next actions: retry documented TejHQ status endpoint; trigger at most once only if its verified trading_date is newer than 2026-12-16; continue immutable shadow collection; retain research-only historical gate; investigate validation design separately without deploying. $0; PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE.
