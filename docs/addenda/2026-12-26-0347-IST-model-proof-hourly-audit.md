# MarketIntel MODEL-PROOF — 26 Dec 03:47 IST hourly audit

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. **Decision:** NO_TRADE. **Spend:** $0.

## Fresh public source checks
- TejHQ terms revision 2026-11-26: https://tejhq.dev/data-terms. TejHQ states it has no NSE/BSE/NSE Indices licence; MIT covers code, not market data; raw responses may not be redistributed; business/multi-user use is outside self-serve personal terms.
- Current API documentation: https://tejhq.dev/docs. Keyless endpoints include OHLCV, snapshots and corporate actions. Adjusted prices require a free API key. No key was requested or used.
- Direct retrieval of https://api.tejhq.dev/v1/status failed in this run. Source freshness is BLOCKED; no trading date or corporate-action absence was inferred.

## GitHub and CI
- Main logbook HEAD before this addendum: 414192602f40a6127473f72b08213808ff1d8f5a. This run appended the main logbook record in commit 34badf7158310bbb23603fab7b8c5452ac615d2b.
- PR #155 remains historically closed/merged. PR #171 and #180 remain OPEN/DRAFT. Documentation PRs #183 and #184 are open/draft and are not treated as merged main evidence.
- Latest main recovery run available from inspected commit: 51842119200, FAILURE at aggregator 160276011418; b1/b2/b3 outputs false. PR #171 run 50962099202 passed three-barrier CI on its draft branch only; live acceptance run 50962099184 failed due stale expected release SHA. No merge/deployment.

## Shadow ledger and validation
- latest_run.json blob: aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; completed 2026-12-20T20:18:54Z; source date 2026-12-18; 10 symbols; 350 events; zero new events; raw persistence=false; source rights PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- Ledger blob: b0acedac7f0824c503040211e39ae280da1e946a. Stored independent audit blob: 8344710f20407a649c412d50df4c778adeada987; 350 events (120 forecasts, 220 gate audits, 10 settlements), zero structural errors and zero reconstruction mismatches. Ledger SHA-256: c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f. This is carried-forward structural integrity, not a fresh accuracy recomputation.
- No new settlement/event is evidenced. Prior one-session diagnostic remains 60.0% (6/10), PRELIMINARY/LOW POWER, one target-date cluster. Paired baseline superiority, date-cluster bootstrap and Holm inference are NOT TESTED.
- Supplemental candidate metrics in the ledger are explicitly USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED and LOW_POWER_NOT_PROVEN with OOS samples of 10–20. They are not accepted historical tournament evidence or proof of forecast skill. Do not promote candidate gate PASS labels to overall acceptance.

## Rights, scenarios and maturity
- Historical tournament remains BLOCKED because a verified default-deny exchange-rights approval gate before download has not been established. No historical data was downloaded.
- Monthly top-50 scenario matrix, regime/event strata and opening-gap scoring remain NOT TESTED. No verified pre-open forecast/open/previous-close set was available.
- 21/60/126/252-session prospective outcomes remain BLOCKED/NOT PROVEN until genuinely settled. Deployed engine pin remains 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- External human review remains NOT PERFORMED.

## Acceptance matrix
| Gate | Status |
|---|---|
| Stored ledger structural integrity | PASS (carried forward; not rerun) |
| One-session direction | 60.0% (6/10), PRELIMINARY / LOW POWER |
| PR #171 three-barrier CI | PASS on draft branch only |
| Main recovery CI | FAIL |
| PR #171 live release identity | FAIL |
| TejHQ source freshness | BLOCKED |
| Historical tournament | BLOCKED |
| Monthly scenarios / regime strata | NOT TESTED |
| Opening-gap validation | NOT TESTED |
| Predictive superiority | NOT PROVEN |
| Long-horizon prospective maturity | BLOCKED / NOT PROVEN |
| External human review | NOT PERFORMED |

## Next actions and residual risks
1. Retry authoritative TejHQ status/action feed; trigger at most once only after a newer trading date is positively verified.
2. Reconcile release identity and main barrier outputs on a research branch; require exact-head CI. Do not merge/deploy.
3. Implement and test a default-deny rights guard before any historical download, without changing authorization flags.
4. Preserve only immutable settlements with complete price/action evidence.
5. Keep unsupported scenario and opening-gap cells NOT TESTED; do not imply comprehensive coverage.

No key, raw bars, restricted/paid data, spending, merge, deployment or investment execution. Every decision remains NO_TRADE.
