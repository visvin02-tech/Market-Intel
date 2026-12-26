# MarketIntel MODEL-PROOF hourly audit — 2026-12-26 20:40 IST

## Scope and safety
- Status: PARTIAL / acceptance NOT PROVEN. Research and shadow only; PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE.
- Spend: $0. No paid sources, credentials, NSE authorization request, restricted-data access, raw-bar persistence, merge, deployment, workflow dispatch, secret/environment read, database mutation or live execution.
- Main HEAD observed: `bffb83af9f457024d8410a89d5ea642ffbb31084` (GitHub Actions run 51959385872 head SHA).
- PR #155: CLOSED/MERGED; merge SHA previously recorded as `731d98fdc8abfc8931c1b5adb33c666826143126`; authorization trail not independently established in this run.
- PR #170: OPEN/DRAFT; proposes adding main to shadow and historical workflow push branch filters.
- PR #171: OPEN/DRAFT; proposes replacing stale literal expected SHA test with event-aware assertion.
- PR #180: OPEN/DRAFT; older stale production smoke SHA correction.
- PR #185: OPEN/DRAFT documentation-only surveillance record.

## Workflow recovery diagnosis
- Main recovery workflow run: https://github.com/visvin02-tech/Market-Intel/actions/runs/51959385872
- Barrier jobs 160648925330, 160649134995 and 160649459500 concluded SUCCESS, but their explicit `passed` outputs were false.
- Final aggregator job 160649795502 failed because it read `b1=false`, `b2=false`, `b3=false`. This is not a false-positive green pipeline.
- Downloaded diagnostic artifact: https://github.com/visvin02-tech/Market-Intel/actions/runs/51959385872/artifacts/17916337428
- Artifact SHA-256 digest reported by GitHub: `193222c2d315efcc432c4b65e738b2994a259334a5d4ab411633696d3eb5c1d3`.
- Artifact contents show compile=0, import=0, tests=1, api=0. The test suite collected 222 tests: 221 passed, 1 failed.
- Exact failing assertion: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. It requires deployed SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` to occur in the PR expected-SHA expression, but the workflow expression is `github.event_name == 'pull_request' && '8cb3cd113dd94df99a8ac8cf12649f8c6135974d' || github.sha`. This confirms the stale expected-SHA assertion persists on main. No unchanged rerun; PR #171 remains the isolated proposed fix and must pass exact-head CI before any merge consideration.
- Artifact metadata: workflow run 51959385872, head branch main, head SHA `bffb83af9f457024d8410a89d5ea642ffbb31084`, artifact ID 17916337428.

## Render and deployed engine
- Render service `marketintel-forecast-engine`, service ID `srv-dcai65p7lnhs73bkr7ng`, remains on Free plan and branch `marketintel-forecast-engine-deploy`.
- Latest live deployment `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; no deployment action taken.
- Existing public IP allowlist remains 0.0.0.0/0; no network/security change made.

## Shadow and scorecard
- Main-branch `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded trading date remains 2026-12-18, completed_at_utc 2026-12-20T20:18:54.038604+00:00.
- Ledger blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events = 120 forecasts, 220 GATE_AUDIT events, 10 settlements. Existing recorded structural audit status VALID with no errors; it was not independently re-executed in this run.
- Challenger scorecard blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; 0 matured eligible candidate forecasts across the predeclared 48-comparison family. Directional accuracy is null / NOT CALCULABLE, not 0%; confidence intervals and date-cluster bootstrap are not tested because there are zero matured eligible observations. Long horizons remain NOT PROVEN.
- Shadow workflow and historical tournament workflow on main still show push branch filters limited to `research/model-proof-framework-2026-12-16`. PR #170 remains open/draft. No dispatch or trigger update occurred.
- Historical tournament: NOT TESTED this run; no current run/artifact inspected as a completed tournament. Rights and publication-time limitations remain unresolved.

## Source freshness and opening checks
- TejHQ status URL https://api.tejhq.dev/v1/status was retried through web retrieval and returned an inaccessible/internal-error response. Source trading date and corporate-action feed freshness therefore remain BLOCKED; no absence of corporate actions was inferred and no trigger was pushed.
- NSE/BSE are closed Saturday 2026-12-26; the next regular session is Monday 2026-12-28. Opening-gap validation is NOT TESTED today; do not infer opens, previous closes or gap direction. Public supporting references: https://nsearchives.nseindia.com/content/circulars/CMTR71775.pdf and https://www.indiatoday.in/business/market/story/indian-stock-market-holiday-nse-bse-mcx-closed-christmas-reopen-december-28-3068572-2026-12-25
- Scenario/monthly walk-forward matrix and independent historical recomputation remain NOT TESTED in this run.

## Acceptance matrix
| Gate | Status | Evidence / residual risk |
|---|---|---|
| Main recovery barriers | FAIL | Three barrier jobs conclude success but each output false; aggregator fails |
| Stale SHA test | FAIL | 221 passed, 1 failed; exact assertion above |
| PR #171 remediation | BLOCKED | Open/draft; exact-head CI and review not passed |
| Main workflow branch trigger | BLOCKED | PR #170 open/draft; main absent from current push filters |
| Render deployed SHA | PASS (identity only) | Exact live commit verified; not a predictive acceptance |
| Shadow ledger structure | PASS (previous recorded audit only) | 350 events; no fresh audit run |
| Matured challenger accuracy | NOT TESTED | 0 eligible matured forecasts / 48 comparisons |
| TejHQ source freshness/actions | BLOCKED | Status endpoint inaccessible |
| Historical tournament | NOT TESTED | No run/artifact this cycle; rights boundary unchanged |
| Monthly/regime scenario matrix | NOT TESTED | No reproducible scenario artifact |
| Opening-gap accuracy | NOT TESTED | Market closed; no eligible opening |
| External human review | NOT PERFORMED | Computational audit is not human certification |
| Predictive superiority / 100% accuracy | NOT PROVEN | No eligible matured sample |

## Next actions and residual risks
1. Keep PR #171 isolated; verify its exact head and complete CI, preserving the test's mismatch rejection. Do not merge without explicit approval.
2. Review PR #170's exact-head CI and verify main workflow trigger behavior only after approved merge; no dispatch workaround or trigger push.
3. Retry TejHQ status/action feed on the next scheduled check; trigger at most once only if a newer trading date is positively verified.
4. Run the independent shadow audit after a genuine ledger update; settle only with complete verified price and action data.
5. Run historical and scenario tournaments only under the existing rights gate and exact dataset revision; no raw data in repository/artifacts.
6. On 2026-12-28, score opening gaps only against pre-open frozen forecasts and verified opens/previous closes; keep long horizons blocked until mature.
7. Independent computational scripts do not constitute external human review. No predictive superiority claim is permitted from this run.
