# MarketIntel model-proof surveillance — 2026-12-21 12:48 IST

## Run and repository identity
- Status: PARTIAL / MODEL PROOF NOT ACCEPTED.
- Main HEAD observed: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Research PR #155 is now CLOSED/MERGED (head `68a65bb20c65750968db17ce7167c6ce9492a539`, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`). This is a current observed repository state; no merge or deployment was performed in this run.
- Render main service `srv-dc7rcbvlk1mc73fk1j1g`: latest listed deployment `dep-dckcbg56e07s73fj0r9g`, LIVE, app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, free Oregon service.
- Render forecast service `srv-dcai65p7lnhs73bkr7ng`: deployment `dep-dce26ogn74is738pe56g`, LIVE, exact engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, free Singapore service. Pinned engine remains unchanged.
- No Render configuration, environment values, secrets, network allowlists, database, or deployment settings were read or changed.

## CI and historical holdout
- Merge-commit workflow run `50742362682`, “Public-source India market model tournament”: job `core-eod-holdout` completed successfully but its strict 2025–2026 EOD holdout collection step was SKIPPED. Job log confirms `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. This is a rights-gate result, not a completed historical tournament.
- Artifact `17412158476`, `marketintel-core-eod-holdout-20261214`, 816 bytes, SHA-256 `eb759060ddcf19fd6914d77c8e0962fcacf63dc8121debc78f497287753dfeb6`. It is gate evidence only; no derived scorecard or forecast cohort is evidenced by this artifact.
- On the merge commit, model-proof framework tests `50742362673`, challenger tests `50742362648`, and three-barrier recovery `50742362743` passed. Production acceptance smoke `50742362630` failed. On current main, read-only production acceptance smoke `50742391838`, production route smoke `50742394146`, and three-barrier recovery `50742391953` passed. These are software/route checks only, not forecast-accuracy evidence.
- No blind rerun was made: the historical data gate is still intentionally closed, and the earlier production-smoke failure has a later successful main-commit acceptance run.

## Prospective shadow and challenger
- `data/shadow/latest_run.json` blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest recorded TejHQ trading date 2026-12-18; last run completed 2026-12-20T20:18:54Z; 120 forecasts, 220 gate audits, 10 settlements; 350 total events; zero new events; raw market data not persisted; engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Independent ledger audit blob `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, zero errors, zero input reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only; it explicitly does not certify predictive accuracy and external human review remains NOT_PERFORMED.
- Challenger scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 0 matured candidate forecasts; 48 comparisons NOT TESTED; directional accuracy N/A. No accuracy percentage is supportable from zero eligible matured forecasts. Do not infer accuracy from gate-audit diagnostics.
- No new forecast was triggered or appended. The source status endpoint could not be retrieved in this run, so a newer TejHQ trading date and corporate-action feed were not verified. `data/shadow/trigger.txt` remains `initial-shadow-run-2026-12-16`; no trigger change was made. Retry the documented status endpoint next run; do not infer no corporate action from this retrieval failure.

## Current public source/rights screening
- TejHQ data terms: https://tejhq.dev/data-terms (page states last updated 2026-11-26); personal-use scope includes private historical research/backtesting/paper shadow, while TejHQ states it has no NSE/BSE/NSE Indices data licence. Exchange-level reuse rights remain unconfirmed. Classification remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- Dataset card: https://huggingface.co/datasets/tejhq/indian-markets ; public listing surfaced revision `8b41595`. Dataset description says the Hugging Face mirror trails the API and ends at the month before last. Do not treat this repository revision as a verified current daily trading date. No raw dataset was downloaded or persisted in this run.
- TejHQ's 2026-12-18 bulk-download announcement states latest-close whole parquet bulk access is Retail/Pro, so it is excluded by the $0 constraint. No paid endpoint/key was used.
- The documented keyless status endpoint was attempted at https://api.tejhq.dev/v1/status but was inaccessible through the available retrieval route. Fresh status remains BLOCKED; no date/price inference is made.

## Acceptance matrix
| Gate | Status | Evidence / blocker |
|---|---|---|
| Exact deployed engine identity | PASS | Render deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3...` |
| Current main deployment identity | PASS | Render deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443...` |
| Model-proof unit/challenger/recovery CI | PASS | Runs `50742362673`, `50742362648`, `50742362743` |
| Strict historical holdout | BLOCKED | Rights flag false; collection skipped; artifact is 816-byte gate evidence only |
| Historical predictive accuracy/superiority | NOT PROVEN | No accepted holdout scorecard; no valid directional-accuracy percentage |
| Scenario/month/regime matrix | NOT TESTED / BLOCKED | No completed rights-cleared holdout artifact; unsupported sectors/events remain unlabelled |
| Prospective ledger structural integrity | PASS | 350 events; independent hash audit zero errors |
| Prospective matured challenger accuracy | NOT TESTED | 0 matured candidate forecasts / 48 comparisons |
| 126/252-session prospective outcomes | NOT PROVEN | Not matured; no backfill |
| TejHQ daily freshness and corporate-action status | BLOCKED | Status endpoint inaccessible; no trigger update |
| External human review | NOT PERFORMED | No independent reviewer engaged |
| Deployed API fold-size defect (21/60 sessions) | OPEN | Existing hard-coded test_size=80; research patch only, not deployed |
| Trading/execution | NO_TRADE | No broker orders, IPO applications or investment execution |

## Next action
- Retry TejHQ `/v1/status` on the next hourly pass; if a genuinely newer trading date is verified, update the trigger exactly once using its current blob SHA and let the existing private shadow workflow run.
- Keep the historical data-rights gate closed. Do not access restricted/chargeable data, request NSE authorization, or substitute an unverified feed. Continue only with rights-compliant engineering and deterministic tests.
- Fix the 21/60 fold-size defect in a separate research patch without weakening minimum sample criteria; validate with untouched out-of-sample evidence when lawful data is available.
- Continue to report no 100% claim. $0 spend; PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; NO_TRADE; no deployment changes.
