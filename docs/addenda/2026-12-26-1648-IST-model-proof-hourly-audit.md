# MarketIntel MODEL-PROOF hourly audit — 2026-12-26 16:48 IST

## Scope and immutable references
- Repository main inspected at `22351e3cd8468981b1e3fdc9ea638ed74b913193`; documentation-only branch based on that exact SHA: `docs/model-proof-hourly-2026-12-26-1648`.
- PR #155 is CLOSED/MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126` (21 Dec 2026). This is an observed repository state; the authorization trail remains unresolved. No merge was performed in this run.
- PR #170 remains OPEN/DRAFT at head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; its main-branch workflow trigger repair is not active on main.
- Forecast engine deployment remains `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, Render deployment `dep-dce26ogn74is738pe56g`, status LIVE. No deploy, secret or environment-value access.

## Recovery CI: root cause corrected from prior diagnosis
- Workflow run: https://github.com/visvin02-tech/Market-Intel/actions/runs/51933837274
- Commit: `22351e3cd8468981b1e3fdc9ea638ed74b913193`; run created 2026-12-26 10:20:13 UTC.
- Jobs: barrier 1 SUCCESS, barrier 2 SUCCESS, barrier 3 SUCCESS, final-status FAILURE.
- The three barrier jobs are wrapper jobs using `continue-on-error`; their job conclusion SUCCESS only means the wrapper and reporting steps completed. Each sets explicit output `passed=false` when validation failed. The final aggregator correctly receives false and fails. This is NOT an output-propagation defect.
- Barrier 1 and 2 logs: 221 passed, 1 failed. Exact failing test: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`.
- Assertion compares deployed main app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` against stale PR-event literal `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` in `.github/workflows/production-live-acceptance-smoke.yml`.
- Barrier 3: compile=0, import=0, tests=1, API=0. Same failing test; no evidence of a separate aggregator failure.
- Barrier 3 artifact: https://github.com/visvin02-tech/Market-Intel/actions/runs/51933837274/artifacts/17906757267
- Artifact ZIP SHA-256: `97989b6b8cb307b9edab8eecb6a790f2c84898b3fa42ea2c1b8962fb8aec109b`.
- Correct diagnosis: stale SHA assertion causes each validation barrier's explicit pass output to be false; final aggregator behaves correctly. PR #180/#171 require exact-head review and isolated validation. No code changes or reruns made.

## Shadow evidence and source freshness
- `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Latest recorded trading date: 2026-12-18; recorded run completed 2026-12-20T20:18:54.038604Z.
- Ledger: 350 events (120 forecasts, 220 gate audits, 10 settlements), structural audit VALID, zero errors; no new events in recorded run; raw market data persisted=false; trading_authorized=false.
- Challenger scorecard blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; 48 comparisons, zero unique matured forecast origins, status `NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS`. Directional accuracy is null/not measurable, not 0%; bootstrap and calibration inference remain untested.
- TejHQ public docs and terms were rechecked: https://tejhq.dev/docs and https://tejhq.dev/data-terms (revision 2026-11-26). Terms state personal research use, no raw redistribution, and no NSE/BSE exchange licence. Search confirmed status endpoint is keyless, but direct status JSON retrieval failed in this run. Exact current source trading_date therefore remains BLOCKED; no trigger was written and no absence of corporate actions inferred.
- Hugging Face dataset documentation says parquet trails API by more than a month and adjusted parquet is present; use remains personal research only, with exchange reuse rights independently unconfirmed: https://huggingface.co/datasets/tejhq/indian-markets.

## Historical/scenario/opening acceptance
- Main workflow definitions still restrict push triggers to the research branch; PR #170 is open/draft. Historical workflow has workflow_dispatch, but no tournament run was started in this run. No dataset revision or historical output is claimed.
- Frozen top-50 monthly scenario matrix: NOT TESTED.
- Index/stock opening-gap validation: NOT TESTED (Saturday; no verified open or previous-close data and no new pre-open forecast set).
- 21/60-session fold-size defect remains recorded; 126/252-session horizons are diagnostic only.
- Independent shadow audit validates ledger structure, not predictive accuracy. External human review NOT PERFORMED.

## Acceptance status
- PASS: exact Render deployment identity; stored ledger structural audit (carried-forward repository record); repository provenance and CI logs inspected.
- FAIL: all three recovery validation barriers' actual test suites, due to the stale deployed-SHA assertion (221 pass / 1 fail in barriers 1 and 2; barrier 3 test suite fails).
- BLOCKED: fresh TejHQ trading date/action feed; new shadow trigger; historical tournament dispatch/rights confirmation; active main workflow triggers.
- NOT TESTED: monthly scenario matrix, opening-gap metrics, full portfolio economics, fresh independent forecast-score recomputation.
- NOT PROVEN: candidate predictive superiority and long-horizon maturity.
- External human review: NOT PERFORMED.

## Safety and next action
No paid resources, authorization requests, restricted data, raw bars, merge, deployment, secret change, database migration, or investment execution. All outputs PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE.
Next: fix the stale-SHA test only on an isolated branch while preserving mismatch rejection; require exact-head tests; obtain status JSON before a once-per-date shadow trigger; dispatch historical tournament only under existing rights gate and ephemeral raw-cache deletion controls. Residual risks: exchange-level rights unconfirmed, no matured challenger origins, missing scenario strata, and no external human review.
