# 2026-12-27 10:41 IST — MarketIntel model-proof hourly audit

## Evidence snapshot
- Repository: `visvin02-tech/Market-Intel`, default branch `main`.
- Main logbook fetched; pre-append Git blob SHA-1: `8f5a8a162edcafaaa1879a4b3ba43802aa62cb62` (Git object ID, not SHA-256).
- PR #155 remains CLOSED/MERGED at `731d98fdc8abfc8931c1b5adb33c666826143126`; this is observed state, not a merge action in this run.
- PR #186 and #187 remain OPEN/DRAFT. Recorded heads: #186 `da232c342f72bdd32cafc7d2782e27ca191b9664`; #187 `0c05dc78559a98a9f754cbdd6abb116d4c1069cf`.
- PR #186 forecast public-contract smoke run `52036636962`, job `160895524670`, failed in public contract verification. Log shows a JSONDecodeError while decoding an HTTP response body. The final trace does not retain the response body or exact endpoint response headers; classify as response parsing/content-type or empty/non-JSON response, not a predictive accuracy failure.
- PR #187 recovery run `52036657632`, final aggregator job `160896417998`, failed because it received Barrier 1/2/3 values all `false`; individual barrier job summaries were success. This indicates output propagation/aggregation defect. PR #187 production smoke run `52036657663`, job `160896068464`, reached live service (HTTP 200, health status ok) but failed because workflow expected `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` while live app reported `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- PR #186 recovery `52036636965` and production smoke `52036636967` passed; its isolated forecast smoke `52036636962` failed. PR #187 forecast smoke `52036657616` passed. No unchanged rerun.
- Render forecast engine `marketintel-forecast-engine` latest LIVE deploy `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, updated 2026-12-27T01:15:05Z. Main app `marketintel-v12-o4qc` latest LIVE deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, updated 2026-12-27T04:51:52Z. No secrets or environment values read.
- Shadow `latest_run.json` Git blob SHA-1 `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; completed `2026-12-20T20:18:54.038604Z`; latest trading date `2026-12-18`; 350 events, 120 forecasts, 220 gate audits, 10 settlements; zero structural errors; zero new events and zero gate audits. Raw market data persisted=false. This is stale stored evidence, not a fresh run.
- Model code SHA-256 recorded in latest_run: `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`. Forecast engine commit: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Independent ledger audit hash previously recorded in the master logbook: `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. No fresh SHA-256 of the complete ledger was computed in this run.
- TejHQ status lookup `https://api.tejhq.dev/v1/status` was attempted and inaccessible through the current web retrieval route. No current trading date, opening, or corporate-action absence is inferred. No trigger or settlement appended. Sunday 2026-12-27 is not a regular NSE/BSE trading session; opening-gap scoring NOT TESTED.
- Current TejHQ terms state personal-use restrictions and explicitly say TejHQ has no NSE/BSE/NSE Indices licence; exchange rights remain unresolved. Terms updated 2026-11-26: https://tejhq.dev/data-terms.

## Validation interpretation
- Stored ledger structure: PASS as recorded in latest_run; not freshly re-executed this run.
- Prospective candidate accuracy: NOT CALCULABLE. Latest stored candidate scorecard was previously recorded as 0 matured candidates / 0 eligible / 0% maturity coverage. This is not a 0% accuracy result.
- Historical tournament, scenario/month walk-forward matrix, independent predictive recomputation, date-cluster bootstrap, Holm correction, full cost-aware portfolio simulation and external human review: NOT TESTED / NOT PERFORMED.
- 21/60-session deployed API fold-size defect remains open; 126/252 are diagnostic extensions only.
- Main-branch workflow trigger enablement remains unresolved in the available evidence. PR #187 is draft and failed; no dispatch or trigger update was made.

## Status and next action
- PASS: current Render deploy identities retrieved; exact failing CI job logs inspected; latest_run and logbook fetched.
- FAIL: PR #186 forecast public-contract smoke; PR #187 recovery aggregator and production smoke.
- BLOCKED: TejHQ live status/action freshness; fresh shadow execution; PR integration and main workflow triggers.
- NOT TESTED: historical tournament, scenario register, Sunday opening-gap accuracy, independent predictive recomputation, external human review.
- NOT PROVEN: predictive superiority, accepted headline directional accuracy, and long-horizon prospective outcomes.
- Next: repair response parsing/content-type handling, fix aggregator output propagation, reconcile #186/#187 on a common base, then run fresh exact-head bounded CI. Retry TejHQ status next scheduled run; trigger only once if a newer source date is verifiably returned.
- Residual risks: exchange rights unconfirmed; source and shadow snapshots stale; no eligible matured candidate sample; statistical skill and trading economics remain unproven.

Classification: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Spend $0. No credentials, paid sources, raw-bar persistence, rights bypass, merge, deployment, or execution. Every decision remains NO_TRADE.
