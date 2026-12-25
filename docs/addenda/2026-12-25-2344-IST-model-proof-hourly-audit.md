# MarketIntel MODEL-PROOF — hourly audit

**Recorded:** 2026-12-25 23:44 IST  
**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED  
**Decision:** NO_TRADE

## Repository and deployment

- Main HEAD verified: `9eed1945ac4aacafe0e515b09f8e206b14b6de8f` (commit timestamp 2026-12-25T17:18:36Z).
- PR #155: CLOSED/MERGED; research head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #171: OPEN/DRAFT; head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. It remains unmerged.
- The GitHub-connected Render service lookup returned no usable deployment fields in this run. The previously verified forecast-engine pin remains `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, but a fresh Render deployment SHA is NOT VERIFIED in this run. No deployment action was taken.
- Latest source-refresh run `51825694742` on main completed SUCCESS; no new shadow ledger write was observed. Latest post-test health run `51825553237` completed SUCCESS.
- Recovery run `51820767669`: barrier jobs `160206945513`, `160207202144`, `160207528323` all SUCCESS; final aggregator job `160207924480` FAILED at step `Consolidate outcome`. The defect remains output propagation/aggregation. No unchanged rerun.

## Shadow ledger and forecast evidence

- Ledger blob: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events: 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- Independent ledger audit blob: `8344710f20407a649c412d50df4c778adeada987`; `PASS_LEDGER_INTEGRITY`, 0 errors, 0 input reconstruction mismatches; SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This verifies event integrity, not predictive accuracy or human acceptance.
- latest_run blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e` is still timestamped `2026-12-20T20:18:54Z`, with latest trading date `2026-12-18`, zero new events, 10 settlements, and raw_market_data_persisted=false.
- No newly matured settlement or new source date was verified. No trigger was written. Opening-gap scoring remains NOT TESTED because no verified current open/previous close plus pre-open frozen forecast set was available.
- One-session diagnostic remains 60.0% (6/10), PRELIMINARY/LOW POWER, one target-date cluster. All ten official engine gates abstained. Candidate scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263` reports zero matured candidate forecasts across 48 comparisons.

## Public source and rights check

- Current TejHQ terms page: `https://tejhq.dev/data-terms`, last updated 2026-11-26. It states TejHQ has no NSE/BSE/NSE Indices data licence, the MIT licence covers code only, and raw data cannot be redistributed. Personal research restrictions remain. Exchange-level rights are independently unconfirmed.
- Current API documentation: `https://tejhq.dev/docs`, checked 2026-12-25. It documents keyless OHLCV, snapshot and corporate-actions endpoints; adjusted-price access is listed under free-key endpoints. No credentials were requested or used. No endpoint was called from this automation.
- Third-party reachability reports are not authoritative source-date evidence. The TejHQ status endpoint itself was not successfully retrieved through the available GitHub-connected route; current trading date/action feed remains BLOCKED.
- Historical tournament collection was not dispatched. The inspected workflow/collection path lacks a verified explicit fail-closed exchange-rights approval gate. Do not download or run the tournament until a safe, reviewed guard is added and all rights constraints are met. No raw market data was fetched or stored in this run.

## Acceptance matrix

| Gate | Status | Evidence / next action |
|---|---|---|
| Main logbook / addendum | PASS after commit | Append-only; verify re-read |
| Shadow ledger integrity | PASS | 350 events; independent audit zero errors |
| Diagnostic 1-session accuracy | PRELIMINARY / LOW POWER | 60.0% (6/10); one date cluster |
| Official gate | NOT PROVEN | All ten abstained |
| Candidate challenger | NOT PROVEN | 0 matured / 48 comparisons |
| Historical tournament | BLOCKED | Missing explicit fail-closed rights gate; no data fetch |
| Monthly scenario matrix | NOT TESTED | Rights-cleared point-in-time data and labels unavailable |
| Opening-gap validation | NOT TESTED | No verified open/close and pre-open frozen set |
| 5/21/60/126/252 prospective maturity | BLOCKED / NOT PROVEN | Wait for actual settlements |
| External human review | NOT PERFORMED | Computational audit is not human certification |
| Production / trading | NO_TRADE | No merge, deploy or execution |

## Next action and residual risk

1. Fix the recovery aggregator on a separate reviewed branch and test output propagation; do not rerun unchanged.
2. Add an explicit default-deny rights guard before any historical data collection; do not alter the rights flags to enable collection.
3. Retry authoritative TejHQ status and action feed next scheduled run; trigger only once if a newer trading date is positively verified.
4. Preserve only derived outputs and hashes; continue independent recomputation and paired baselines.
5. Keep all scenario and long-horizon cells NOT TESTED/BLOCKED until data, labels and maturity exist.

Residual risks: exchange licensing unresolved; data timestamp freshness unresolved; forecast superiority unproven; calibration and benchmark skill not established; no external human review. No paid/restricted data, raw bars, credentials, authorization requests, spending, merge, deployment, security weakening or investment execution.
