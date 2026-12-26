# MarketIntel MODEL-PROOF hourly audit — 2026-12-26 08:41 IST

## Scope and safety
- PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend. No credentials or additional NSE authorization requested. No paid/restricted data, raw-bar download, raw-data persistence, redistribution, merge, deployment, DB migration, secret access/change, or investment execution. Every decision remains NO_TRADE.
- Public source screening performed this run. TejHQ terms revision 2026-11-26 states TejHQ has no NSE/BSE/NSE Indices data licence; MIT applies to pipeline/SDK code, not exchange data; personal-use limits and no raw redistribution remain binding. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://huggingface.co/datasets/tejhq/indian-markets .
- Direct GET/open of https://api.tejhq.dev/v1/status failed through the available web route (internal retrieval error). Latest repository source date remains 2026-12-18 in data/shadow/latest_run.json. No new date inferred, no trigger written, and no absence of corporate actions inferred.

## GitHub exact-head and workflow evidence
- Main SHA last freshly established: 45ab6ec087d323efa8843261483fdc87c8636c54. Latest main recovery run for that SHA: 51875689622, completed FAILURE.
- Run 51875689622 jobs: barrier 1 job 160382975236, barrier 2 job 160383320476, barrier 3 job 160383539651 each job-level SUCCESS; final aggregator job 160383866994 FAILURE. The barrier validation steps did not set passing outputs; the final aggregator rejected the run. Do not interpret job-level green as test acceptance. Diagnostic artifact 17884185436, 7,065 bytes, SHA-256 6f83698fed71a01e09edddf2c5776611fd58ed181bbdf74c56ca4eaca4b380ad. No unchanged retry.
- PR #180 remains OPEN/DRAFT, exact head f896017cd07908c72d65212ac94428538fd7e341. Exact-head three-barrier run 51450468428 completed SUCCESS; jobs 158990341495, 158990907558, 158991349075 and aggregator 158991895284 all completed SUCCESS. Live read-only acceptance run 51450468491 completed SUCCESS; job 158996665440 passed. This is a verified engineering/release-identity milestone on a draft branch only, not main acceptance.
- The separate isolated forecast-service smoke run 51450468333 was CANCELLED. Therefore PR #180 does not establish the forecast-service smoke gate.
- PR #171 remains OPEN/DRAFT; exact head from prior inspection 4c59c94715e1b5981806d35b65bbd9084b0e6bfe; not re-fetched this run, so exact-head status is NOT RE-VERIFIED.
- PR #155 is historically CLOSED/MERGED; the deployed forecast engine must still be treated as pinned to 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636, not a newer branch head.

## Render deployment identity
Fresh Render deploy-list reads:
- Forecast engine service srv-dcai65p7lnhs73bkr7ng: LIVE deploy dep-dce26ogn74is738pe56g, exact commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Research endpoint service srv-dcidcj7lot8c73adfa8g: LIVE deploy dep-dcidhitbedkc73ego4q0, exact commit 1205f3dc69629eb9095812a8f9da2e5f853024ce.
- Main application service srv-dc7rcbvlk1mc73fk1j1g: LIVE deploy dep-dckcbg56e07s73fj0r9g, exact commit 934af443d0e3ccb8f1d91471351f53c76b9bcfa5.
- No secrets or environment values read; no deployment initiated.

## Shadow and scorecard
- data/shadow/latest_run.json blob SHA aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e; completed_at_utc 2026-12-20T20:18:54.038604Z; latest_trading_date 2026-12-18; 350 events (120 forecasts, 220 gate audits, 10 settlements); new_events_appended=0; gate_audits_appended=0; raw_market_data_persisted=false; source rights PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED.
- data/shadow/shadow_predictions.jsonl blob SHA b0acedac7f0824c503040211e39ae280da1e946a. Only first three lines were sampled this run to inspect immutable forecast structure; no full-ledger audit was run.
- Previously stored independent ledger audit is carried forward only, not freshly recomputed. Do not claim a new integrity PASS.
- data/shadow/challenger_scorecard.json blob SHA 579bdfa624cecb070b95f1cb8b6fd1e4b2af4263: candidate_forecasts_with_matured_settlements=0; predeclared family_size=48; status NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS; candidate directional accuracy, Brier, confidence intervals and date-cluster bootstrap are null/NOT TESTED; candidate probability abstentions remain recorded. No candidate accuracy can be reported from this scorecard.
- Earlier diagnostic one-session result 6/10 = 60.0% and equal majority-down baseline is prior evidence only, PRELIMINARY/LOW POWER, one date cluster; not recalculated in this run and no predictive superiority inferred.

## Historical, scenario and opening gates
- Historical tournament remains BLOCKED: no verified default-deny pre-download exchange-rights gate/authorization basis. No dataset downloaded this run. TejHQ rights remain personal-only with exchange-level reuse rights unconfirmed.
- Frozen top-50 monthly walk-forward scenario matrix, Jan-Jun→Jul strict forward test, bull/bear/sideways/shock/sector/earnings/news/low-liquidity strata, complete paired benchmark inference, portfolio simulation and cost/turnover/drawdown analysis: NOT TESTED or BLOCKED as applicable; no coverage inferred.
- Opening-gap validation: 26 Dec is Saturday; no regular NSE session. Next expected regular session is 28 Dec. No prices/gaps inferred. On 28 Dec only score pre-open frozen forecasts against verified opens and previous closes, with action exclusions.
- 21/60/126/252-session prospective maturity remains BLOCKED/NOT PROVEN until genuine complete settlement. Engine test_size=80 defect remains; do not weaken the minimum five test origins.
- External human review NOT PERFORMED. Independent computational audit is not human certification.

## Acceptance matrix
- PASS: PR #180 three-barrier CI and live read-only acceptance, exact draft head only.
- FAIL: main recovery workflow 51875689622 final aggregator.
- PASS (deployment identity only): current Render service deploy SHAs listed above.
- NOT TESTED this run: fresh full shadow ledger audit, new settlement, paired predictive superiority, monthly scenario matrix, opening-gap accuracy (market closed), portfolio economics, external human review.
- BLOCKED: TejHQ source freshness/action feed; historical tournament rights gate; long-horizon maturity.
- Overall acceptance: NOT PROVEN. No 100% claim.

## Documentation integrity and next action
- Existing documentation branch: docs/model-proof-2026-12-26-0740. The main logbook was fetched and its latest 07:40 record inspected; blob SHA at fetch was 2148e7bf146c0389a32d75384bdb597ce0411815.
- A safe full-file append to the logbook was not performed in this run because the large file could not be reconstructed completely from the bounded line-range retrieval in this execution. Main-logbook append status is therefore BLOCKED for this run. This addendum is the dated evidence record; do not claim the main logbook was updated or fully ready.
- Next actions: retry TejHQ status and source action availability; preserve one trigger per genuinely newer trading date; inspect PR #180 exact head and forecast smoke status; diagnose main barrier output/aggregator; do not merge/deploy; keep historical rights gate closed; prepare the 28 Dec actual evidence pack and acceptance matrix.
