# MarketIntel MODEL-PROOF hourly audit — 2026-12-26 06:40 IST

**Safety:** $0 spend; no credentials or NSE authorization requested; no restricted/chargeable datasets, raw market bars, secrets, database/security changes, source trigger, workflow dispatch, merge, deployment, trade, broker order or IPO application. Every decision remains NO_TRADE. Market-data-derived evidence remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Fresh public-source checks
- TejHQ data terms revision 2026-11-26 freshly retrieved: https://tejhq.dev/data-terms . TejHQ states it has no NSE/BSE/NSE Indices licence; MIT covers code, not data; personal use is distinguished from commercial/multi-user use; raw data redistribution is prohibited. Exchange-level reuse rights remain independently unconfirmed.
- TejHQ API status direct retrieval: https://api.tejhq.dev/v1/status returned an inaccessible/internal error through the available web retrieval route. No new trading date or action state was inferred. Repository latest source date remains 2026-12-18; no trigger or settlement was created.
- NSE official 2026 equity holiday calendar: https://www.nseindia.in/resources/exchange-communication-holidays/ lists 25-Dec-2026 Christmas; today 26-Dec-2026 is Saturday. NSE/BSE are closed over 26–27 Dec and regular trading resumes Monday 28-Dec. Opening-gap scan for today: NOT APPLICABLE / NOT TESTED, no opening data or same-day forecast scored. Source: NSE holiday page retrieved 2026-12-26.

## GitHub / workflow inspection
- Main HEAD associated with latest inspected main push: c2f7920beea48e998686ab2ee9637c1792dd804b.
- PR #155 remains historically CLOSED/MERGED per prior logbook; its exact head was not re-fetched this run.
- PR #171 remains OPEN/DRAFT; prior recorded exact head 4c59c94715e1b5981806d35b65bbd9084b0e6bfe, not re-verified in this run. PR #180 remains OPEN/DRAFT. No PR was merged.
- Latest main recovery workflow run: 51869506578, head c2f7920beea48e998686ab2ee9637c1792dd804b, completed FAILURE.
- Barrier jobs: 160363026665, 160363275570, 160363586969 all show job-level SUCCESS, but their inner test commands failed and each emitted passed=false. Final aggregator job 160363944509 failed with b1=false, b2=false, b3=false.
- Barrier 1 and 2 each reproduce exactly: 221 passed, 1 failed. Failure: tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes. Expected deployed app SHA 934af443d0e3ccb8f1d91471351f53c76b9bcfa5 is absent from expression that pins stale 8cb3cd113dd94df99a8ac8cf12649f8c6135974d for pull_request events and uses github.sha otherwise.
- Barrier 3 compile/import/API checks ran; full pytest failed on the same SHA assertion. It uploaded artifact 17881560431, name marketintel-barrier-3-diagnostics-51869506578, SHA-256 8226634cf03c6d9694ac740e63bc1f2019f51c1c6395bd54feab306fba6b63c8. Barriers 1/2 reported no artifact files. No unchanged retry.
- Exact workflow: https://github.com/visvin02-tech/Market-Intel/actions/runs/51869506578

## Shadow ledger and predictive evidence
- latest_run.json blob SHA: aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e. It records completed_at_utc 2026-12-20T20:18:54.038604Z, latest_trading_date 2026-12-18, 10/10 symbols, horizons 1/5/21/60/126/252, 350 events (120 forecasts, 220 gate audits, 10 settlements), zero new events, raw_market_data_persisted=false, trading_authorized=false, engine pin 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Ledger blob SHA b0acedac7f0824c503040211e39ae280da1e946a; its full content was retrieved but no independent ledger audit was executed in this run. Previously stored structural audit remains carried-forward only.
- No new settlement or forecast appended. Existing 1-session diagnostic remains 60.0% (6/10) from prior independent recomputation, equal to always-down majority baseline; PRELIMINARY / LOW POWER, one date cluster. No new accuracy claim, no cluster CI, no paired skill or Holm inference.
- Candidate validation remains 0 matured candidate outcomes across 48 comparisons, not evidence of zero accuracy; candidate accuracy is N/A / NOT TESTED.
- Historical tournament remains BLOCKED by the existing personal-use/exchange-rights boundary and lack of verified default-deny rights approval before download. No data downloaded. Scenario matrix, sector/event strata, and opening-gap validation remain NOT TESTED. 21/60/126/252-session prospective maturity remains BLOCKED / NOT PROVEN.

## Render deployment inspection
- Forecast engine service srv-dcai65p7lnhs73bkr7ng: live deploy dep-dce26ogn74is738pe56g, exact commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636.
- Research endpoint service srv-dcidcj7lot8c73adfa8g: live deploy dep-dcidhitbedkc73ego4q0, exact commit 1205f3dc69629eb9095812a8f9da2e5f853024ce.
- No secrets/environment values read. Main app deployment was not re-listed in this run.

## Acceptance disposition
- PASS: Render forecast-engine and research-endpoint live deploy identities inspected; NSE closed-day determination from official calendar.
- FAIL: main three-barrier recovery workflow; all inner barriers false due the stale SHA assertion (221 pass / 1 fail in barriers 1 and 2; barrier 3 full suite same failure).
- BLOCKED: TejHQ source status/action freshness; historical tournament pending rights-compliant pre-download approval gate; prospective refresh pending source date.
- NOT TESTED: current-day opening-gap scan (exchange closed); monthly top-50 symbol/horizon/regime scenario matrix; full paired baseline/bootstrap/Holm inference; portfolio economics; unsupported sector/index/event strata.
- NOT PROVEN: predictive superiority and 21/60/126/252-session prospective maturity. External human review NOT PERFORMED.
- Next actions: fix stale SHA assertion only on isolated research branch and require fresh exact-head CI; preserve rights gate; retry status/action feed on next hourly run; on 28-Dec use only verified pre-open forecasts and authorized available data. No weakened thresholds or holdout tuning.



## Append-only correction — Render main application inventory
A subsequent same-run Render deploy-list read for service `srv-dc7rcbvlk1mc73fk1j1g` confirms the main application live deploy `dep-dckcbg56e07s73fj0r9g` remains at exact commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` (deployment updatedAt `2026-12-26T00:46:29.228768Z`). This supersedes the earlier sentence saying the main app deployment was not re-listed; no secrets or environment values were accessed and no deployment was triggered.
