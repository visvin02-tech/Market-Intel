# MarketIntel MODEL-PROOF — hourly audit

**Recorded:** 2026-12-25 19:46 IST  
**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED  
**Trading state:** NO_TRADE

## Fresh repository and deployment inspection

- Main HEAD at start of this audit: `7b6a706124480371465919c62ef54ace384a5dfe` (logbook blob `3a3c551830b7b471eecf03afa63fa16628535f5a`).
- PR #155: CLOSED/MERGED, exact head `68a65bb20c65750968db17ce7167c6ce9492a539`, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. The research branch was inspected through the PR's exact head; do not treat it as the deployed forecast engine.
- PR #171: OPEN/DRAFT, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Its stated fix addresses stale expected SHA in production smoke tests. No merge or deployment.
- Render service/deploy listing returned no structured detail through the connected Render route in this check. Last independently recorded live forecast-engine pin remains `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; this run could not freshly verify the live deploy SHA. Mark current Render deploy inspection BLOCKED, not passed.
- Latest main recovery workflow run `51795384934` (25 Dec 13:53:01Z) again had all three barrier jobs SUCCESS and final aggregator FAILURE. Jobs: `160126080784`, `160126384580`, `160126667153`; aggregator job `160126988618`. This is a repeated output propagation/consolidation defect. No unchanged rerun initiated.
- Prior public-data tournament run `50740896972` had official EOD collection skipped by the rights gate; it is not historical proof. No new accepted tournament evidence found in the current workflow listing.

## Prospective ledger and accuracy checkpoint

- Latest run manifest: Git blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; manifest completed `2026-12-20T20:18:54.038604Z`, source trading date `2026-12-18`, no new events appended, no gate audits appended. Pinned engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; raw data persisted=false; rights status `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`.
- Ledger blob `b0acedac7f0824c503040211e39ae280da1e946a`: 350 events (120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT). No new forecast or settlement event was recorded in this check.
- Independent ledger audit blob `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 0 errors, 0 input reconstruction mismatches, 10 settlements; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is integrity evidence only, not an accuracy certificate.
- Existing one-session diagnostic result remains 60.0% (6/10), PRELIMINARY / LOW POWER / NOT PROVEN; balanced accuracy 62.5%, MCC 0.250, Brier 0.248866, log loss 0.690881. One target-date cluster prevents meaningful date-cluster bootstrap inference. Official gate outputs for those ten forecasts were all abstentions. Challenger scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263` still reports 0 matured candidate forecasts across 48 comparisons. No new paired benchmark result was produced.
- Source status endpoint `https://api.tejhq.dev/v1/status` was inaccessible through both the current web open route and the available GitHub/Render connectors. The source's own terms say this endpoint is the authoritative latest-date check and has no SLA on free plans. Thus latest trading date remains unverified beyond 18 Dec; no trigger was written and no absence of corporate actions was inferred.

## Current public source-rights screen

- TejHQ terms page was opened directly: `https://tejhq.dev/data-terms`, current page says updated 26 Nov 2026. It explicitly says TejHQ has no NSE/BSE/NSE Indices licence or written clarification (lines 12-15, 26-31); personal use includes private research/backtesting/paper trading (lines 32-37); raw redistribution is prohibited (lines 56-58); free endpoint has rate limits and no SLA (lines 38-42, 65-71). Preserve the existing personal-only boundary; do not integrate into any user-facing product.
- Current TejHQ homepage search confirms keyless API and parquet positioning, but does not resolve exchange-level rights. No source permission was expanded.
- India OGD's Government Open Data License page states a royalty-free worldwide reuse licence for eligible shareable non-sensitive public datasets, subject to its conditions and attribution: `https://data.gov.in/Godl`. This is a potential source route only dataset-by-dataset; it is not blanket permission for exchange data or every OGD catalogue item.
- RBI's DBIE is a public historical macro/financial statistics portal with downloadable time series, confirmed by RBI's official pages `https://data.rbi.org.in` and `https://rbi.org.in/Scripts/PublicationsView.aspx?id=24094` (April 2026 handbook). However, the exact licence, per-series revision timestamps and publication-time metadata have not yet been verified. RBI series therefore remain NOT TESTED for model feature ingestion. OGD/RBI macro inputs must not be used until dataset-specific terms and release timestamps are verified.
- SEC EDGAR is not an Indian equity price source; no use for Indian prices.

## Acceptance status

| Gate | Status |
|---|---|
| Logbook/addendum append-only update | PASS after commit |
| Shadow ledger integrity | PASS |
| 1-session diagnostic accuracy | 60.0% (6/10), LOW POWER / NOT PROVEN |
| Official gate acceptance | FAIL / INCONCLUSIVE — abstentions |
| Challenger benchmark superiority | NOT PROVEN |
| Historical tournament | NOT TESTED / RIGHTS-GATED |
| Scenario monthly/regime matrix | NOT TESTED / INCOMPLETE |
| Opening-gap validation | NOT TESTED |
| 5/21/60/126/252 prospective maturity | BLOCKED / NOT PROVEN |
| TejHQ latest trading date/action feed | BLOCKED — endpoint unavailable |
| Render current deploy SHA | BLOCKED — connected listing returned no deploy details |
| External human review | NOT PERFORMED |
| Production / live execution | NO_TRADE |

## Next actions and residual risks

1. Retry TejHQ status and action-feed checks on next hourly run; only trigger a newly verified trading date once.
2. Preserve the immutable ledger; independently score any newly matured one-session forecast only with complete price and corporate-action evidence.
3. Repair the recovery workflow output propagation in a reviewed branch; do not rerun unchanged and do not merge PR #171 without approval.
4. Continue rights-compliant RBI/OGD screening only after verifying dataset-level licence and publication timestamps.
5. Historical/scenario/opening-gap and long-horizon evidence remain NOT TESTED or NOT PROVEN. Publish the full evidence pack and acceptance matrix on 28 Dec.

No raw bars were fetched or persisted in this audit. No paid/restricted source, credential, authorization, spending, data-rights bypass, merge, deployment, database migration, security change, live trade or investment execution was used.
