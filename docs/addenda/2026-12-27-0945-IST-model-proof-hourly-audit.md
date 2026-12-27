# 2026-12-27 09:45 IST — MarketIntel model-proof hourly audit

## Evidence snapshot
- Repository: `visvin02-tech/Market-Intel`; default branch `main`.
- PR #155: CLOSED/MERGED at `731d98fdc8abfc8931c1b5adb33c666826143126` (merged 2026-12-21). The original instruction to keep #155 unmerged is superseded by the observed repository state; no further merge or deployment was performed.
- PR #186: OPEN, DRAFT, non-mergeable; head `da232c342f72bdd32cafc7d2782e27ca191b9664`. Recovery run [#1204 / 52036636965](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036636965) PASS, all four jobs including aggregator; production smoke [#578 / 52036636967](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036636967) PASS.
- PR #187: OPEN, DRAFT, non-mergeable; head `0c05dc78559a98a9f754cbdd6abb116d4c1069cf`. Recovery [#1205 / 52036657632](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036657632) FAIL; production smoke [#579 / 52036657663](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036657663) FAIL; forecast smoke [#583 / 52036657616](https://github.com/visvin02-tech/Market-Intel/actions/runs/52036657616) PASS. Do not rerun unchanged failures.
- Main recovery [#1211 / 52043544734](https://github.com/visvin02-tech/Market-Intel/actions/runs/52043544734): Barriers 1–3 PASS, final aggregator FAIL. Prior diagnostic artifact recorded 221 passed / 1 failed; failure is the event-aware live smoke SHA assertion, main expected `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` versus deployed main app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. PR #186 contains the one-line CI expectation correction but is still draft and unmerged.
- Live forecast engine remains pinned at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; no Render deployment action or secret/environment read was performed this run.
- Shadow `latest_run.json` blob SHA-1 `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; completed `2026-12-20T20:18:54.038604Z`; latest trading date `2026-12-18`; 350 events, 120 forecasts, 220 gate audits, 10 settlements; structural ledger status VALID, zero errors; 0 new events and 0 gate audits. Raw market data persisted=false. This is a stored audit snapshot, not a fresh run.
- TejHQ `/v1/status` direct retrieval was attempted and failed through the available public retrieval route. Do not infer the current trading date, market opening, or absence of corporate actions; no trigger was written and no settlement was appended.
- Main logbook was fetched at blob SHA-1 `d36d931e01addc5d7bdfd5aab0c874536beef415` before this append. These Git blob identifiers are SHA-1 object IDs, not SHA-256 evidence hashes.

## Status
- PASS: PR #186 branch recovery and production smoke; stored shadow-ledger structural audit; deployed forecast-engine identity as carried in repository state.
- FAIL: main recovery final aggregator; PR #187 recovery and production smoke.
- BLOCKED: integrating #186/#187 without explicit review/approval; fresh TejHQ status/action feed; fresh shadow run.
- NOT TESTED: historical tournament completion, monthly scenario matrix, opening-gap forecast scoring, independent predictive recomputation, full portfolio simulation, external human review.
- NOT PROVEN: predictive superiority, 100% directional accuracy, and 21/60/126/252-session prospective outcomes. Candidate/official gate metrics remain diagnostic; do not convert into an accepted headline accuracy.

## Next action and residual risk
1. Review #186 and #187 on a common base, resolve conflicts, and obtain fresh exact-head checks; preserve draft/no-merge boundary absent explicit approval.
2. Restore a reliable permitted TejHQ status/action read path; trigger only once for a genuinely newer source trading date.
3. Resume historical and scenario validation only within personal-research rights; retain derived evidence and hashes only.
4. Keep every decision NO_TRADE.

Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Spend $0. No credentials, paid sources, raw-bar persistence, rights bypass, merge, deployment, or execution.
