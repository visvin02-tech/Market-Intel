# MarketIntel MODEL-PROOF — 26 Dec 01:45 IST hourly audit

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. **Decision:** NO_TRADE. **Spend:** $0. No credentials, authorization, paid/restricted data, raw bars, merge, deployment or execution.

## Repository and CI
- Repository: `visvin02-tech/Market-Intel`. PR #155 is recorded as CLOSED/MERGED at merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; its research branch is not treated as the deployed engine. PR #171 remains OPEN/DRAFT at `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. No merge/deploy action.
- New recovery run `51834453068` completed FAILURE. Jobs: barriers 1–3 are job-level SUCCESS, final aggregator job `160251662351` FAILURE. Barrier jobs again report inner validation false; do not interpret job-level green as test pass.
- Barrier 1 and 2 both reproduce the exact stale-SHA test failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`, expected deployed SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` missing from workflow expression that still hard-codes `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. The same single-test failure is repeated; no unchanged rerun initiated. Barrier 3 uploaded diagnostics artifact ID `17866568876`, ZIP SHA-256 `39e4a5bd6dd05fe001867723feba07fda3d13a84ee23deb90850a7d9cafca4dc`; barrier 1/2 reported no files for their artifact path.
- Workflow run URL: https://github.com/visvin02-tech/Market-Intel/actions/runs/51834453068
- Exact deployed forecast engine remains Render LIVE deploy `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, finished 2026-12-11T16:24:32Z. Research endpoint remains LIVE deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`, finished 2026-12-18T06:56:02Z. No secrets or environment values inspected.

## Prospective shadow and validation
- `latest_run.json` blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e` still records trading date 2026-12-18, 350 events, 120 forecasts, 220 gate audits, 10 settlements, zero new events; no source date advanced.
- Ledger blob `b0acedac7f0824c503040211e39ae280da1e946a`; SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. Last independent integrity result remains PASS with zero errors/mismatches; this is integrity only, not predictive certification. One-session directional accuracy remains 60.0% (6/10), PRELIMINARY/LOW POWER, one target-date cluster; paired baselines and cluster-bootstrap inference NOT TESTED. Candidate maturity remains 0/48.
- The deployed gate's 252-session audit is NOT_SUPPORTED_BY_DEPLOYED_ENGINE; candidate metrics in the event are explicitly USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED and LOW_POWER. Do not promote them as historical evidence.
- No matured outcome was safely added. No pre-open frozen prediction plus verified opening/previous-close source was available; opening-gap test NOT TESTED. Monthly scenario matrix and historical tournament remain NOT TESTED/BLOCKED. 21/60/126/252 prospective maturity remains BLOCKED/NOT PROVEN.

## Data rights and source freshness
- Current TejHQ terms page fetched this run: https://tejhq.dev/data-terms, updated 2026-11-26. It states TejHQ has no NSE/BSE/NSE Indices licence; exchanges' terms apply independently; personal research is allowed by TejHQ's terms, while raw data publication/redistribution and business/product use are not covered. Source terms do not establish exchange-level rights.
- Authoritative status URL https://api.tejhq.dev/v1/status remains inaccessible in this retrieval attempt. No newer trading date is inferred and no trigger is written. Existing trigger remains `initial-shadow-run-2026-12-16`. Retry on next scheduled check.
- Exact source trading date in latest repository record: 2026-12-18. Raw market data was not downloaded or persisted.

## Acceptance snapshot
| Gate | Status | Evidence |
|---|---|---|
| Shadow ledger integrity | PASS (carried-forward audit) | 350 events; SHA-256 above; not an accuracy audit |
| 1-session direction | PRELIMINARY / LOW POWER | 6/10 = 60.0%; one date cluster |
| Official engine gate | FAIL / INCONCLUSIVE | 10/10 official one-session decisions abstained (prior record) |
| Candidate paired superiority | NOT PROVEN | 0 matured outcomes / 48 comparisons |
| Recovery CI | FAIL | run 51834453068; stale SHA test persists |
| Historical tournament | BLOCKED / NOT ACCEPTED | rights gate not proven fail-closed before download |
| Monthly scenarios / regime strata | NOT TESTED | no accepted PIT licensed dataset |
| Opening gaps | NOT TESTED | no verified pre-open forecasts + open/previous-close |
| Long horizons | BLOCKED / NOT PROVEN | outcomes not matured; deployed max horizon 60 |
| External human review | NOT PERFORMED | computational checks are not human certification |

## Next action and residual risk
1. Correct the stale-SHA test/workflow contract in a reviewed research change, then run exact-head CI once; do not deploy.
2. Add and test a default-deny rights guard before any historical data download; do not change authorization flags.
3. Retry TejHQ status next hour; trigger at most once only after a newer date is positively verified.
4. Continue immutable shadow settlement only with complete verified price and action data.
5. Keep all scenario, opening-gap and unmatured long-horizon claims blocked/not tested.

**Conclusion:** no new model-proof milestone. Ledger integrity remains PASS; CI remains FAIL; predictive superiority remains NOT PROVEN.
