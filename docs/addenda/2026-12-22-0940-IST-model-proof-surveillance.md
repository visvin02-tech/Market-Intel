# MarketIntel model-proof surveillance — 2026-12-22 09:40 IST

## Verified milestone

PR #171 exact-head three-barrier recovery CI passed. Workflow run 50962099202 completed successfully on commit 4c59c94715e1b5981806d35b65bbd9084b0e6bfe. All three barrier jobs and final status passed. The isolated forecast smoke (50962099205) and IPO route smoke (50962099177) also passed. This validates the narrow stale-SHA test correction on the PR branch only.

## Production acceptance remains failed

Workflow run 50962099184 failed in its live read-only acceptance step, “Verify current Render deployment and fail-closed production routes.” No artifact was produced. The PR test correction did not resolve the production release/readiness mismatch. No deployment or retry was initiated.

## Repository and workflow state

- Main: 70365def5302a58af8b75400f18c83803467a51a.
- PR #155: closed/merged; head 68a65bb20c65750968db17ce7167c6ce9492a539.
- PR #170: open/draft; head 67012dc59d8abbbf64ce32714352b40afc6fcb54; base 3b296f47702371f8615d521cd77b2107b45da7b2. Both workflow changes remain unmerged; main workflow push filters omit main.
- PR #171: open/draft; head 4c59c94715e1b5981806d35b65bbd9084b0e6bfe; base 70365def5302a58af8b75400f18c83803467a51a.
- Main workflow blob SHAs: shadow c6b884c724d925b1f1fd7d61c485e54c66908e1c; historical 21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4.

## Shadow evidence

latest_run.json: 350 events, 120 forecasts, 220 gate audits, 10 settlements; latest trading date 2026-12-18; no new events. Independent audit: PASS_LEDGER_INTEGRITY, zero errors and zero reconstruction mismatches; it does not certify accuracy. Ledger SHA-256: c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f.

Challenger scorecard: 48 comparisons, zero unique forecast origins and zero matured candidate forecasts. Directional accuracy and confidence intervals are N/A/NOT TESTED. No candidate predictive claim is supportable.

## Data rights and source freshness

TejHQ terms revision 2026-11-26 states free API key quota 1,000 calls/day and 300/minute; adjusted prices/symbol history require a free key; keyless status, OHLCV, snapshots and actions are documented. No key was requested or used. Underlying exchange data rights remain unconfirmed; raw data stays out of repository/artifacts. Direct keyless status URL attempt failed with internal access error. No trading date/action state verified; no trigger or settlement changed.

Historical tournament remains gated by MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false. PR #160's 20-stock/72-comparison ablation is exploratory, not an untouched holdout; it lacks verified per-row publication timestamps, official sector/index coverage and portfolio simulation.

## Deployment pins

- Forecast engine: 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636, deploy dep-dce26ogn74is738pe56g.
- Research endpoint: 1205f3dc69629eb9095812a8f9da2e5f853024ce, deploy dep-dcidhitbedkc73ego4q0.
- Main application: 934af443d0e3ccb8f1d91471351f53c76b9bcfa5, deploy dep-dckcbg56e07s73fj0r9g.

No secrets/environment values accessed; no deployment changes.

## Acceptance matrix

| Gate | Status | Evidence / residual risk |
|---|---|---|
| PR #171 three-barrier CI | PASS | Run 50962099202, exact head |
| Forecast and IPO smoke checks | PASS | Runs 50962099205 and 50962099177 |
| Production live acceptance | FAIL | Run 50962099184, live read-only acceptance step failed |
| Main workflow activation | BLOCKED | PR #170 unmerged; main filters omit main |
| Shadow ledger integrity | PASS | 350 events, zero errors/mismatches |
| Candidate directional accuracy | NOT TESTED | 0 matured candidate forecasts, 0 eligible |
| Historical tournament | BLOCKED | Rights gate remains false; no bypass |
| Top-50 monthly scenario matrix | NOT TESTED | No admissible untouched holdout artifact |
| Sector/index/event scenarios | NOT TESTED | Verified labels, publication times and rights absent |
| Full portfolio economics | NOT TESTED | No chronological cost-aware portfolio simulation |
| Predictive superiority | NOT PROVEN | No matured prospective candidate or confirmatory historical evidence |
| 126/252-session prospective outcomes | NOT PROVEN | Not mature by deadline |
| External human review | NOT PERFORMED | Computational audits only |

All decisions remain NO_TRADE. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend. No raw market bars persisted, no credentials requested, no merge/deployment, no trade or IPO execution.
