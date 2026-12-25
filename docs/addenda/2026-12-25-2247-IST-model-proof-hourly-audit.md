# MarketIntel MODEL-PROOF hourly audit — 2026-12-25 22:47 IST

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED  
**Decision:** NO_TRADE. No orders, applications or execution.

## Repository and deployment

- Main HEAD at inspection: `4d3e8b888744345350be7895ae13d3389a88e8aa` (2026-12-25T16:16:37Z). This is the latest docs-only commit from the previous checkpoint; no code change made in this run.
- PR #155: CLOSED/MERGED, research head `68a65bb20c65750968db17ce7167c6ce9492a539`, merge commit previously recorded as `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #171: OPEN/DRAFT at `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; no merge.
- Render forecast service latest listed deployment: `dep-dce26ogn74is738pe56g`, LIVE, exact deployed commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No deployment initiated.
- Recent source refresh run `51815829248` on main completed SUCCESS, but its `Refresh configured market/news adapters` step was SKIPPED. Official NSE history backfill run `51820020955` was SKIPPED. Neither constitutes new market-data ingestion.

## Prospective shadow

- Ledger Git blob: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events (120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT). No newer ledger than prior checkpoint.
- `latest_run.json` blob: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded trading date 2026-12-18, completed 2026-12-20T20:18:54Z; zero new events on that run; pinned forecast engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; raw_market_data_persisted=false; source rights status PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- Independent audit blob `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 350 events, zero errors, zero input reconstruction mismatches, 10 settlements; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This verifies ledger integrity, not forecast accuracy.
- Candidate scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: zero matured candidate settlements, 48 comparison family, directional accuracy and date-cluster bootstrap NOT TESTED for candidate forecasts.
- No new trading date positively verified. Direct REST status URL `https://api.tejhq.dev/v1/status` could not be retrieved by web/container access in this run. A third-party MCP registry scan captured 25 Dec 2026 reports the TejHQ MCP endpoint reachable/healthy at its check, but this is not an authoritative REST `trading_date` response and cannot trigger a run. No trigger file changed. No new price/action data used.

## Public source/rights recheck

- TejHQ terms page `https://tejhq.dev/data-terms`, last updated 2026-11-26, states TejHQ has no NSE/BSE/NSE Indices data licence, exchange-level reuse clarification is absent, market data is not covered by the MIT code licence, raw data may not be redistributed, and personal-use limitations apply. Terms also say the API status endpoint exposes latest loaded trading date and free plans have no SLA. These restrictions remain binding; no dataset fetched in this run.
- Public documentation `https://tejhq.dev/docs` confirms keyless OHLCV/snapshot/actions/status endpoints and separately gated adjusted/delivery/symbol/results endpoints. No credentials requested and no gated endpoint accessed.
- Third-party service scan is availability context only; it does not establish rights, completeness, accuracy or market-date freshness.
- Exact source terms revision/date preserved above. Any TejHQ research remains personal-only, not product-cleared.

## Historical workflow and engineering

- Historical tournament workflow file SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`; scenario/rights gate remains unresolved. No tournament dispatched and no raw parquet fetched.
- Public-data/official backfill run `51820020955` was SKIPPED at its only ingest job. This is not a historical model validation.
- The earlier inspected collection path lacked an explicit machine-enforced exchange-rights approval gate. Remains BLOCKED; do not bypass or weaken.
- Existing CI aggregator defect remains open: three barriers passed but final aggregator consumed false outputs. PR #171 remains draft. No unchanged retry.
- Engine validation design defect remains: max horizon 60 and test_size=80 yield insufficient test origins for 21/60 horizons; do not relax minimum samples.

## Accuracy and acceptance

- Prospective one-session diagnostic result remains 60.0% (6/10), PRELIMINARY/LOW POWER, one target-date cluster; balanced accuracy 62.5%, MCC 0.250, Brier 0.248866, log loss 0.690881, descriptive Wilson 95% interval 31.3%–83.2%. This is ungated diagnostic output, not accepted official signal accuracy; all ten official gates abstained. No paired naive baselines were independently recomputed in this run.
- Candidate scorecard has 0 matured outcomes / 48 comparisons. No candidate accuracy claim.
- Historical/scenario/monthly walk-forward: NOT TESTED. Opening-gap accuracy: NOT TESTED (no verified opening/previous-close data and no qualifying pre-open frozen forecasts). Sector/index and event-timestamp strata: NOT TESTED.
- 5/21/60/126/252-session prospective outcomes remain immature or unsupported; longer horizons BLOCKED/NOT PROVEN.
- External human review NOT PERFORMED. Independent computational ledger audit is not human certification.

## Status / next action

| Gate | Status |
|---|---|
| Main logbook and this dated addendum | PASS after commit and re-read |
| Ledger integrity | PASS |
| One-session diagnostic accuracy | PRELIMINARY / LOW POWER |
| Official gate / predictive superiority | NOT PROVEN |
| Candidate validation | NOT TESTED — no matured outcomes |
| Historical tournament | BLOCKED — rights gate not satisfied; ingest skipped |
| Scenario matrix / monthly walk-forward | NOT TESTED |
| Opening-gap scoring | NOT TESTED |
| Long-horizon maturity | BLOCKED / NOT PROVEN |
| External human review | NOT PERFORMED |

Next: retry authoritative TejHQ status on next hourly run; only trigger on a positively verified newer date. Correct rights gating and workflow output propagation on reviewed research branches only. Preserve ledger append-only and publish the actual evidence pack/acceptance matrix on 28 Dec. Residual risks: exchange rights unconfirmed, market source unavailable through this check, incomplete data and scenario coverage, single-date prospective sample, unproven candidate skill and immature horizons.

**No spend, restricted-data access, authorization request, raw-data persistence, merge, deployment, secret change or execution occurred.**
