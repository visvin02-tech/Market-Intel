# MarketIntel MODEL-PROOF — 2026-12-26 04:48 IST hourly audit

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. **Decision:** NO_TRADE. **Spend:** $0.

## Fresh checks
- Current TejHQ terms (last updated 2026-11-26): https://tejhq.dev/data-terms. Public terms confirm no exchange licence, no raw-data redistribution, and personal-use boundary. The data licence does not establish NSE/BSE redistribution rights.
- Current API documentation: https://tejhq.dev/docs. Keyless endpoints include OHLCV, snapshots and actions; adjusted prices and symbol history require a free key. No key was requested or used.
- A fresh web lookup and direct open of https://api.tejhq.dev/v1/status did not return status JSON. Source trading date and action-feed state therefore remain BLOCKED; no absence of corporate actions was inferred and no trigger was written.

## GitHub and CI
- Main HEAD last evidenced in the append-only logbook: 414192602f40a6127473f72b08213808ff1d8f5a. Main logbook blob before this append: 4bfe824c15e62451d806ad9cbcff0433ee132048.
- PR #171 remains open/draft per the current PR search; PR #180 and documentation PRs #183/#184 also remain open. No PR was merged or deployed in this run. Exact PR #171 head was not re-fetched by the available PR-search response and is NOT RE-VERIFIED.
- Latest push workflow run associated with the inspected main HEAD: 51842119200, completed 2026-12-25T20:18:34Z, FAILURE. Barrier jobs 160275054798, 160275371713 and 160275711223 have job-level success but each reports passed=false. Final aggregator 160276011418 fails because b1/b2/b3 are all false. Barrier 1 and 2 artifacts were absent (no files in barrier-results); barrier 3 artifact 17869713444 exists, ZIP SHA-256 f06ef3611180a66633e2eb62f557f1baa310fcc5bc85f151509387a8e040f3ea. This confirms an internal barrier-output/test failure, not successful CI. Do not rerun unchanged.
- Current main app Render live deploy: dep-dckcbg56e07s73fj0r9g, commit 934af443d0e3ccb8f1d91471351f53c76b9bcfa5. Forecast engine live deploy: dep-dce26ogn74is738pe56g, commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636. Research endpoint deploy remains dep-dcidhitbedkc73ego4q0 at 1205f3dc69629eb9095812a8f9da2e5f853024ce (last evidenced). No secrets/environment values read.

## Shadow ledger and acceptance
- latest_run.json blob aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e remains completed 2026-12-20T20:18:54Z, source date 2026-12-18, 10 symbols, 350 events, zero new events, raw_market_data_persisted=false. No newer settlement evidence was found; ledger not modified and independent audit not rerun.
- Stored ledger blob b0acedac7f0824c503040211e39ae280da1e946a; stored structural audit blob 8344710f20407a649c412d50df4c778adeada987 reports 350 events, zero structural errors and zero reconstruction mismatches. Ledger SHA-256 c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f (carried forward, not recomputed this run).
- Prior one-session diagnostic remains 60.0% (6/10), PRELIMINARY / LOW POWER, one target-date cluster. It is not a new observation. Candidate validation rows are explicitly USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED with OOS n=10–20; they are not accepted historical evidence.
- Historical tournament remains BLOCKED pending a verified default-deny exchange-rights gate before download. No raw dataset was downloaded. Monthly top-50 scenarios, event/regime strata and opening-gap accuracy remain NOT TESTED. 21/60/126/252-session prospective outcomes remain BLOCKED / NOT PROVEN. External human review NOT PERFORMED.
- Current live forecast-engine pin remains 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636. Its known 21/60-session validation-fold limitation remains an engine defect; no threshold weakening or deployment.

## Acceptance matrix
| Gate | Status |
|---|---|
| Stored ledger structural integrity | PASS (carried forward only; not rerun) |
| One-session directional accuracy | 60.0% (6/10), PRELIMINARY / LOW POWER; no new score |
| Main recovery CI | FAIL — b1/b2/b3 false; aggregator failed |
| PR #171 draft CI / release identity | NOT RE-VERIFIED this run |
| TejHQ source freshness/actions | BLOCKED |
| Historical tournament | BLOCKED — rights guard not proven |
| Monthly scenario / regime validation | NOT TESTED |
| Opening-gap validation | NOT TESTED |
| Predictive superiority | NOT PROVEN |
| Long-horizon prospective maturity | BLOCKED / NOT PROVEN |
| External human review | NOT PERFORMED |

## Next actions and residual risk
1. Reinspect the barrier job step logs and artifact payloads to locate why all three internal outputs are false; repair only on a research branch and require exact-head CI.
2. Retry TejHQ status/action feed on a later run; only trigger once if a newer trading date is positively verified.
3. Add and test a default-deny historical rights guard before any download, without changing rights flags or using adjusted-price endpoints requiring a key.
4. Keep all scenario cells and opening-gap results NOT TESTED until eligible, timestamped, pre-frozen forecasts and verified outcomes exist.
5. Preserve immutable forecasts and only append complete, action-safe settlements.

No spending, credentials, raw bars, restricted data, trigger, workflow dispatch, merge, deployment or investment execution. Every decision remains NO_TRADE.
