# 2026-12-19 02:49 IST — hourly model-proof acceptance review

## Scope and controls
Read-only evidence review plus append-only documentation. $0 spend. No key/credentials requested, no restricted/paid dataset access, no raw market data fetched or retained, no merge, deployment, service/config mutation, broker action or investment execution. All outcomes remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; NO_TRADE.

## Exact repository state
- PR #155: OPEN, UNMERGED, mergeable.
- Branch: `research/model-proof-framework-2026-12-16`.
- Exact PR head: `7b9cb93da7e6e865434c873f5b2d1756092bc5ab`.
- PR base/main SHA: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Current main README blob SHA: `914e418e68ecc0fff786a033f68dbbd4ed8f18e1`; research branch README blob SHA: `8c1e22ec280a2248abb732bca9d4e40abb0996eb`. Different blob SHAs alone do not prove branch ancestry/divergence; use commit ancestry, not blob equality, for synchronization.
- PR has 271 commits / 92 changed files; no rebase/merge attempted.

## Current-head CI
Exact-head PR workflow runs:
| Workflow | Run | Conclusion |
|---|---:|---|
| Three-barrier recovery | 50378863744 | SUCCESS |
| Public-source India market tournament | 50378863765 | SUCCESS |
| Forecast service smoke | 50378863781 | FAILURE |
| Live production acceptance smoke | 50378863812 | FAILURE |
| IPO Intelligence V2 | 50378863739 | SUCCESS |
| IPO pre-listing live route smoke | 50378863829 | FAILURE |
| Model-proof framework tests | 50378863725 | SUCCESS |

The three failures each occur in the single HTTP verification step after Python setup. Job metadata provides no log URL/log excerpt, so the exact response bytes/status causing the prior JSONDecodeError diagnosis cannot be freshly confirmed. Do not label it a confirmed transport root cause from job metadata alone. The forecast and IPO workflow sources parse JSON without validating content-type/empty body first. A safe research-only test-harness improvement is to capture HTTP status, content-type, bounded response excerpt and retry idempotent GET on transient 5xx/empty/non-JSON; preserve strict route assertions and do not weaken gates. Not implemented in this run.

Historical/public-source workflow conclusion SUCCESS establishes only its test/rights-gate behavior; external collection/strict holdout may still be skipped by the explicit rights gate. No new market scorecard is inferred from this run.

## Render live deploy verification
Render list_deploys confirms currently LIVE commits:
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, deploy `dep-dcfrpi6gekts73e5vq40`.
No service changed. Research endpoint public ingress review remains outstanding; no network/security change made.

## Prospective shadow ledger
- `latest_run.json` source date: 2026-12-16; completed 2026-12-16T15:12:55Z.
- 60 FORECAST events, 160 GATE_AUDIT events, 220 total, 0 settlements.
- Stored audit: VALID, zero errors, zero input reconstruction mismatches. Audit JSON reports `NOT_CERTIFIED_BY_THIS_AUDIT` for predictive accuracy. This was inspected, not freshly rerun.
- Ledger blob SHA: `3852cd87733eba6c889f1b343d89709bb49e63f7`; ledger SHA-256 from stored independent audit: `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`.
- Latest run blob SHA: `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
- The latest 252-session GATE_AUDIT for AXISBANK has reconstructed input hash matching original hash; deployed engine gate reports `NOT_SUPPORTED_BY_DEPLOYED_ENGINE`. Candidate diagnostic: 10 OOS observations, two folds, AUC 0.04, Brier 0.379142 vs baseline 0.278839, balanced accuracy 0.10, regression MAE 0.348667 vs zero-baseline MAE 0.291201, R² -0.4179. It is LOW_POWER_NOT_PROVEN, adverse/inconclusive, not a confirmatory test.
- Current status endpoint fetch was attempted via public web open and direct runtime HTTPS request; web returned inaccessible/internal error and runtime DNS failed. No fresh source trading date can be confirmed. No trigger or settlement appended; no inference that corporate actions are absent.

## Fresh public-source/licensing screen
- TejHQ terms page states last updated 2026-11-26, no NSE/BSE/NSE Indices licence, personal research/backtesting/paper use permitted, raw data redistribution prohibited, and exchange terms apply independently: https://tejhq.dev/data-terms
- Current TejHQ docs: keyless OHLCV/snapshot/actions; free key (₹0) for adjusted prices/delivery/symbol history; paid tiers for index membership/universe and other extended endpoints: https://tejhq.dev/docs and https://tejhq.dev/keys. No key requested. Parquet dataset trails the API to end of month before last: https://huggingface.co/datasets/tejhq/indian-markets
- NSE Data Sharing & Usage Policy describes formal terms for use/sharing/distribution: https://www.nseindia.in/static/market-data/nse-data-policy
- NSE EOD/historical order and trade data is offered through subscription: https://www.nse.in/static/market-data/eod-historical-data-subscription
- RBI DBIE offers downloadable time series for analysis, but a dataset-specific licence/reuse statement and point-in-time vintage/release timestamp were not verified in this review: https://data.rbi.org.in and https://www.rbi.org.in/scripts/aboutusdisplay.aspx/AboutUsDisplay.aspx?pg=AllPublications.htm
- No external price/macro data was collected or ingested. No Aswin or Yahoo automated data used.

## Acceptance matrix
- Model-proof deterministic evaluator CI: PASS (software tests only).
- Historical tournament execution mechanics: PASS; rights gate may skip actual collection, so no new empirical run evidenced here.
- Historical independent reproducibility: prior run-41 mechanical PASS; not a fresh recomputation in this run.
- Statistical superiority: NOT PROVEN.
- Class-weight/prior correction ablation and chronological calibration: NOT TESTED.
- Untouched confirmatory holdout: BLOCKED; inspected 2022+ holdout cannot be reused as confirmatory.
- Shadow ledger integrity: stored PASS; fresh audit NOT RUN.
- Shadow freshness: BLOCKED; status endpoint unavailable.
- Full portfolio economics, sector/index tests: NOT TESTED.
- External independent human review: NOT PERFORMED.
- 21/60-session deployed API validation has known test_size=80 insufficiency; 126/252 are diagnostic extensions and not deployed outputs.
- Long-horizon prospective outcomes: NOT MATURED / NOT PROVEN.

## Next action
1. Add robust response diagnostics to smoke-test scripts/workflows on the research branch only, retaining fail-closed assertions.
2. Run controlled unweighted vs balanced logistic and prior-correction ablations on identical chronological development folds; calibrate only from pre-holdout out-of-fold predictions.
3. Run independent recomputation and preserve hashes.
4. Retry TejHQ status next scheduled review; trigger only on a strictly newer source date, once.
5. Keep production and trading disabled; retain NO_TRADE.
