# MarketIntel MODEL-PROOF surveillance — 22 December 2026, 08:49 IST

## Verified repository state
- Main HEAD: `70365def5302a58af8b75400f18c83803467a51a`.
- PR #170 remains OPEN/DRAFT, exact head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; comparison against main is DIVERGED, 3 commits ahead / 22 behind. Its two workflow diffs add `main` to the push filters, but the current main versions of `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml` still only name `research/model-proof-framework-2026-12-16`. No merge or deployment.
- Exact PR #170 source: https://github.com/visvin02-tech/Market-Intel/pull/170
- Live forecast engine remains `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; research endpoint `1205f3dc69629eb9095812a8f9da2e5f853024ce`; main application `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Render deploy records were freshly inspected; no secrets/environment values read and no deploy triggered.

## Newly diagnosed CI root cause and research patch
- Main three-barrier recovery run #1039, workflow run ID `50951947622`, head `70365def5302a58af8b75400f18c83803467a51a`: final status FAIL. Barriers 1 and 2 each show 221 passed / 1 failed. Barrier 3 summary: compile=0, import=0, tests=1, api=0.
- Exact failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes` asserts that the most recently logged deployed application SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` must appear literally in `EXPECTED_APP_SHA`. The production workflow correctly uses a pinned SHA only for pull_request events and `${{ github.sha }}` for push/manual events. The test is stale; no acceptance threshold or product behavior is being relaxed.
- The 7,065-byte diagnostic artifact `marketintel-barrier-3-diagnostics-50951947622` has SHA-256 `c169f22aa78b10cb74bb5f1be9ed367d00c835e482ebc2645c6791def3814209`. It confirms 221 passed, 1 failed; compile/import/API contract checks succeeded.
- Created separate draft PR #171 from current main, head `77dd3a0a43894b62ab92333ad70b1f6a3db003e6`, changing only the test to validate the event-aware expression shape and separately validate the logged deployed SHA. No merge/deploy. PR: https://github.com/visvin02-tech/Market-Intel/pull/171
- PR #171 checks at inspection: `live-read-only-acceptance` IN_PROGRESS; `forecast-public-contract` IN_PROGRESS; `Barrier 1 - primary checks with bounded retry` IN_PROGRESS; `ipo-prelisting-contract` FAIL. The failed IPO contract job (ID `157326034318`) raised JSONDecodeError on a non-JSON response while reading the live Render API. This is separate from the test change and remains unresolved; no unchanged rerun.
- Exact CI run links: https://github.com/visvin02-tech/Market-Intel/actions/runs/50961878435 ; https://github.com/visvin02-tech/Market-Intel/actions/runs/50961878513

## Shadow and historical evidence
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed 2026-12-20T20:18:54.038604Z; latest trading date 2026-12-18; 10/10 symbols; zero new events; engine pin `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; source rights `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`; raw market data persisted=false.
- Ledger has 350 events (120 forecasts, 220 gate audits, 10 settlements). Independent shadow audit is PASS_LEDGER_INTEGRITY with zero errors and zero reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit does not certify predictive accuracy.
- Challenger scorecard: zero matured candidate forecasts, 48 predeclared comparisons not tested, directional accuracy null, bootstrap/date-cluster intervals not tested. No candidate accuracy claim.
- Historical model-proof collection remains BLOCKED by the existing `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false` gate. No flag changed, no restricted data fetched, no raw bars persisted. Top-50 monthly scenario matrix and full historical holdout remain NOT TESTED/BLOCKED.
- Source refresh run #419 (workflow run ID `50933717522`) completed but skipped the refresh step because `MARKETINTEL_API_TOKEN` was absent. No credentials requested or added; no source data refreshed through that workflow.

## Source freshness and rights
- Direct retrieval of https://api.tejhq.dev/v1/status failed on this run. Latest repository trading date remains 2026-12-18. No trigger update, settlement, or inference about corporate-action absence.
- TejHQ terms page: https://tejhq.dev/data-terms, revision dated 2026-11-26. Personal research/backtesting/paper shadow use is distinguished from commercial/multi-user use; TejHQ has no NSE/BSE exchange licence; exchange-level rights remain independently unconfirmed. All outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- New alternative-source screen: Government Open Data License India page https://data.gov.in/Godl describes royalty-free reuse for datasets actually published under that licence, subject to attribution and exclusions. RBI DBIE provides reusable time-series downloads and release information (April 2026 handbook: https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24094; DBIE URL change notice: https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=58132). Candidate macro covariates only: individual series licence/terms and publication timestamps still require verification. No price/index substitute accepted yet.

## Acceptance
- PASS: deployed engine pin; existing shadow ledger structural integrity; compile/import/API checks in run #1039.
- FAIL: full three-barrier suite due stale production-SHA test; separate live IPO contract check failed on non-JSON response.
- BLOCKED: main workflow activation pending PR #170 reconciliation/CI; source freshness; historical data collection behind rights gate.
- NOT TESTED: full top-50 monthly scenario matrix, unsupported sector/index/event strata, full paired benchmark inference, date-cluster bootstrap/Holm confirmatory family and full portfolio economics.
- NOT PROVEN: predictive superiority and prospective 126/252-session outcomes. External human review NOT PERFORMED.
- All operations $0, research/shadow only, no live execution; every decision NO_TRADE.

## Next actions
1. Await and inspect exact-head PR #171 checks; diagnose the non-JSON live endpoint failure without blind retries.
2. Reconcile PR #170 against current main and require exact-head CI before any merge consideration.
3. Retry TejHQ status/action freshness on next scheduled pass; trigger only once if a newer source trading date is verified.
4. Keep historical rights gate closed; continue series-level licence/timestamp screening for genuinely reusable alternatives.
5. Preserve all prospective long-horizon outcomes as NOT PROVEN until maturity.
