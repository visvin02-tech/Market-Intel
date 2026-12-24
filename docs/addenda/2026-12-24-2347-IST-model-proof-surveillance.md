# MarketIntel MODEL-PROOF surveillance — 2026-12-24 23:47 IST

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED  
**Decision:** NO_TRADE  
**Spend:** $0; no paid or restricted source access.

## Repository and workflow inspection

- Repository: https://github.com/visvin02-tech/Market-Intel
- Main HEAD at inspection: `447f759cab2544f4dbbf0023ad16dc1e3885a564`, committed 2026-12-24 15:16:23 UTC.
- PR #155: CLOSED/MERGED 2026-12-21; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. The prior instruction describing it as an unmerged active PR is stale; no further merge or deployment was made in this run.
- Shadow workflow file SHA: `c6b884c724d925b1f1fd7d61c485e54c66908e1c`.
- Historical tournament workflow file SHA: `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.
- Both workflow files on main retain push filters for `research/model-proof-framework-2026-12-16` and `workflow_dispatch`; neither declares a schedule trigger. Main-branch pushes therefore do not activate these workflows under the inspected filters. No dispatch, trigger-file write or workflow modification was performed.
- General Actions listing did not provide a verifiable current run for either named workflow in this inspection. Exact per-workflow run-history endpoint was rejected by the GitHub connector; no run success/failure is inferred.

## Render deployment inspection (read-only)

- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: plan Free, branch main; latest listed deployment `dep-dckcbg56e07s73fj0r9g`, LIVE at application SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: plan Free; deployment `dep-dce26ogn74is738pe56g`, LIVE at exact pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint `srv-dcidcj7lot8c73adfa8g`: plan Free; deployment `dep-dcidhitbedkc73ego4q0`, LIVE at SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Public ingress remains configured as 0.0.0.0/0 on inspected services; no security configuration was changed. No secrets or environment values were read.

## Shadow and challenger evidence

- `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Latest recorded source trading date: 2026-12-18; run timestamp: 2026-12-20T20:18:54Z.
- Recorded ledger audit: 350 events, 120 forecasts, 220 gate audits, 10 settlements, status VALID, no recorded audit errors.
- `data/shadow/challenger_scorecard.json` blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`.
- All 48 model/benchmark combinations show zero matured eligible candidate forecasts and no calculable directional accuracy, Brier score, confidence interval or date-cluster inference. Accuracy is NOT AVAILABLE, not zero percent.
- The independent ledger audit code SHA is `afa57c54e2b1bd7ef6ad3e852b252494c311ee78`; it verifies event integrity and chronology only, not predictive accuracy. The independent historical audit code SHA is `c89c1ac86b456b97abe2e3cdae2b978523e720bb`; no new historical artifact was available to recompute in this run.

## TejHQ public-source and rights check

- Official API documentation: https://tejhq.dev/docs
- Data terms: https://tejhq.dev/data-terms (page states last updated 2026-11-26).
- Terms state TejHQ has no NSE/BSE/NSE Indices data licence; MIT covers code, not exchange data; personal-use permissions do not authorize commercial/multi-user use or raw-data redistribution.
- Documentation states keyless endpoints include raw OHLCV, snapshots, corporate actions and status. Adjusted prices require a free key; universe and several other datasets require paid access. No key, paid endpoint, restricted dataset or authorization request was used.
- Direct status URL https://api.tejhq.dev/v1/status was inaccessible through the available web retrieval tool on this run. Search results did not expose a current `trading_date`. Latest source date therefore remains UNVERIFIED; no trigger was written and no new shadow run was initiated.
- Hugging Face dataset card indicates the dataset trails the API by more than a month and adjusted history is subject to access requirements. No raw dataset was downloaded in this run.

## Acceptance matrix

| Gate | Status | Evidence / residual risk |
|---|---|---|
| Main repository and PR #155 state | PASS | Main SHA and merged PR metadata inspected |
| Render engine pin | PASS | LIVE exact deployed SHA 5ec59e3f… |
| Research workflow activation | BLOCKED | Push filters exclude main; no schedule |
| Latest TejHQ source date | BLOCKED | Direct status endpoint inaccessible |
| Shadow ledger historical integrity | PASS (recorded result only) | latest_run records VALID; no fresh rerun |
| Challenger predictive accuracy | NOT PROVEN | 0 matured eligible outcomes across 48 combinations |
| Historical tournament and monthly scenarios | NOT TESTED this run | No fresh scorecard/derived forecast artifact retrieved |
| Opening-gap forecast accuracy | NOT TESTED | No verified current opens/previous closes paired with pre-open frozen forecasts |
| Portfolio economics | NOT TESTED | No accepted chronological portfolio simulation |
| 126/252-session prospective outcomes | BLOCKED pending maturity | Must remain unproven at deadline if not matured |
| External human review | NOT PERFORMED | Computational scripts are not human certification |

## Next actions

1. Restore research-only workflow activation through a reviewed change; do not merge or deploy without explicit approval.
2. Re-establish TejHQ status retrieval through the documented keyless status route; trigger at most once per genuinely new source trading date, using current blob SHA, only after verifying the date.
3. Re-run the independent shadow ledger audit after any new ledger append.
4. Run the historical tournament only if its data gate and ephemeral raw-data deletion controls remain intact; preserve exact dataset revision and hashes.
5. Build scenario and symbol/horizon accuracy tables with explicit numerators, denominators, coverage, abstentions and low-power labels.
6. Keep the 21/60-session deployed fold-size defect recorded; fix only in a separate research patch, never by weakening minimum samples.
7. Maintain NO_TRADE and PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

**Outcome:** PARTIAL / NOT ACCEPTED. No code, workflow, trigger, data, rights, security, deployment or trading state was modified. No external human review or predictive superiority is claimed.
