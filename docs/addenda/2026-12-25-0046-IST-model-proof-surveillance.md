# MarketIntel MODEL-PROOF surveillance — 2026-12-25 00:46 IST

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED  
**Decision:** NO_TRADE  
**Spend:** $0. No paid or restricted sources, credentials, or authorization requests.

## Repository and PR inspection

- Repository: https://github.com/visvin02-tech/Market-Intel
- Main HEAD: `626ba09b398cf744cfce62889d528144aaf518ac` (verified from GitHub API; parent `447f759cab2544f4dbbf0023ad16dc1e3885a564`).
- PR #155: CLOSED/MERGED 2026-12-21; merge SHA `731d98fdc8abfc8931c1b5adb33c666826143126`. The research branch still exists at `b86788b0ccb8d26ccc27be70267feae557d4c7d3`; no branch update, merge, or deployment performed.
- The two research workflow definitions on main remain unchanged: shadow workflow blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical tournament workflow blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.
- Both workflow files restrict push events to `research/model-proof-framework-2026-12-16`; both include `workflow_dispatch`; neither declares `schedule`. Main-branch pushes do not activate these workflows under the inspected filters.
- The latest 100 Actions runs filtered to the research branch contained no matching shadow or historical tournament run. No dispatch or trigger-file write was made because a newer TejHQ trading date could not be verified.
- Latest main-branch scheduled health-monitor run inspected: run `51649162177`, workflow `439341002`, created 2026-12-24T19:03:04Z, completed SUCCESS at 19:03:36Z. This is a general health monitor, not model-proof validation.

## Render read-only inspection

- Service inventory confirms five web services; no background worker or cron service is listed.
- Main application `srv-dc7rcbvlk1mc73fk1j1g`: Free plan, LIVE deploy `dep-dckcbg56e07s73fj0r9g`, exact application SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine `srv-dcai65p7lnhs73bkr7ng`: Free plan, LIVE deploy `dep-dce26ogn74is738pe56g`, exact pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint `srv-dcidcj7lot8c73adfa8g`: Free plan, LIVE deploy `dep-dcidhitbedkc73ego4q0`, SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secrets or environment values were read. No Render configuration or deployment changed.

## Shadow and challenger evidence

- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; recorded source date remains 2026-12-18; recorded run time 2026-12-20T20:18:54Z.
- Recorded ledger audit: 350 events = 120 forecasts + 220 gate audits + 10 settlements; status VALID; zero recorded audit errors. This is a carried-forward recorded audit, not a fresh independent rerun.
- `data/shadow/shadow_predictions.jsonl` blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`; only derived events are retained.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; predeclared family size 48; all 48 combinations report zero matured eligible candidate forecasts, zero date clusters, and null accuracy/Brier/confidence intervals.
- Directional accuracy is NOT AVAILABLE (not 0%). Prospective predictive acceptance remains NOT PROVEN. 126/252-session outcomes remain BLOCKED pending maturity.

## TejHQ public-source check

- Official API docs: https://tejhq.dev/docs (searched 2026-12-25).
- Terms: https://tejhq.dev/data-terms; visible revision 2026-11-26.
- Docs confirm keyless endpoints for raw OHLCV, snapshots, corporate actions and status; adjusted prices require a free key; universe and other endpoints include paid-only operations. No key was used or requested.
- Terms state TejHQ has no NSE/BSE/NSE Indices licence; MIT covers code, not exchange data; personal use does not clear commercial/multi-user product use or raw-data redistribution.
- Direct `https://api.tejhq.dev/v1/status` retrieval failed again through the available web route. The official docs say this endpoint reports the latest loaded trading date, but the current payload/trading_date was not obtained. Therefore source date remains UNVERIFIED, no trigger update was made, and no new shadow workflow was initiated.
- Official dataset card states free Hugging Face history is delayed relative to the API; no raw dataset was downloaded in this run. Paid latest-close bulk endpoints were not used.

## Acceptance matrix

| Gate | Status | Evidence / residual risk |
|---|---|---|
| Main HEAD and PR #155 | PASS | Exact GitHub commit and merged PR metadata |
| Render engine exact pin | PASS | LIVE SHA `5ec59e3f...` |
| Main/research workflow activation | BLOCKED | Research-only push filters; no schedule |
| Current source trading date | BLOCKED | Direct status payload inaccessible |
| Recorded shadow ledger integrity | PASS (recorded only) | latest_run says VALID; no fresh audit execution |
| Prospective directional accuracy | NOT TESTED | Zero matured eligible challenger forecasts |
| Historical tournament | NOT TESTED | No matching run/artifact found in inspected recent branch runs |
| Scenario matrix and monthly strict-forward tests | NOT TESTED | No derived scenario artifact available |
| Opening-gap accuracy | NOT TESTED | No verified pre-open forecasts paired to verified opening data |
| Long-horizon prospective outcomes | BLOCKED / NOT PROVEN | 126/252-session outcomes not matured |
| External human review | NOT PERFORMED | Computational audit is not human certification |

## Next action and residual risk

1. Retry official TejHQ status and action-feed retrieval on the next run; trigger only if a genuinely newer source trading date is verified and not previously triggered.
2. Keep the workflow activation fix as a separately reviewed research-only patch; do not deploy it or alter the live engine.
3. Do not claim scenario, regime, portfolio-economic or opening-gap validation without derived reproducible artifacts.
4. Preserve all source restrictions, $0 spend and NO_TRADE.
