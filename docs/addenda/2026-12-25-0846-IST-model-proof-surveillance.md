# MarketIntel MODEL-PROOF surveillance — 2026-12-25 08:46 IST

## Scope and safety

Read-only surveillance of GitHub Actions, repository evidence, Render service/deploy metadata, TejHQ public terms/status and official NSE holiday information. No secrets or environment values read. No workflow dispatch, trigger update, raw market-data fetch, settlement, merge, deployment, credentials, authorization changes, spending or investment execution. All decisions remain NO_TRADE. All TejHQ-derived work remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## GitHub workflow evidence

- Main-branch workflow files were freshly fetched:
  - `.github/workflows/model-shadow-validation.yml`, blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`.
  - `.github/workflows/model-proof-historical-tournament.yml`, blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.
- Both still restrict push branches to `research/model-proof-framework-2026-12-16`; neither contains a schedule. PR #170 remains open/draft, so main-branch push activation is BLOCKED pending review.
- Current open-PR search still shows PR #170 (workflow activation), PR #180 (stale production release-SHA correction), PR #183 (documentation) as open. No merge was performed.
- Actions runs associated with the latest inspected documentation/logbook commit `9dfda96c8adf1af54c9764508f4936500d611a6d`:
  - Three-barrier recovery run `51707781615` (run #1123): all three barrier jobs concluded SUCCESS, but final consolidation job `159845467927` failed. Its log shows `b1=false`, `b2=false`, `b3=false` despite successful job conclusions. This confirms a job-output propagation/consolidation defect; it is not evidence that the three barrier jobs failed. Inspect the workflow's step/job output wiring before any rerun. Do not repeat the unchanged run.
  - Production acceptance run `51707781586` (run #567): failed in job `159844346987` because the workflow expected release SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while the live application reported `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` over HTTP 200. This is a stale expected-release identity assertion, not an outage.
  - Forecast public-contract smoke run `51707782208` (run #571): failed in job `159844348214` at `json.loads(raw.decode())` while handling an HTTP error with an empty response body. Root cause: error-body parsing is not guarded for empty/non-JSON bodies. This is a test-client robustness defect; retain strict HTTP/status assertions after safe parsing.
- No failed jobs were rerun because no code correction was merged or newly verified in this run.

## Render deployment identity

Fresh Render service and deploy inspection:

- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: latest LIVE deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: latest LIVE deploy `dep-dcidhitbedkc73ego4q0`, exact commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: latest LIVE deploy `dep-dckcbg56e07s73fj0r9g`, exact commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.

No deploy was triggered. Service metadata confirms the forecast engine remains on the exact pinned commit.

## Shadow ledger and challenger scorecard

Fresh main-branch file reads:

- `data/shadow/latest_run.json`, blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: latest recorded trading date 2026-12-18; completed 2026-12-20T20:18:54Z; 350 events (120 forecasts, 220 gate audits, 10 settlements); zero new events; zero new gate audits; 10 symbols loaded; raw market data persisted=false; rights status `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`.
- `data/shadow/independent_audit.json`, blob SHA `8344710f20407a649c412d50df4c778adeada987`: `PASS_LEDGER_INTEGRITY`, zero hash errors and zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only, not predictive certification or external human review.
- `data/shadow/challenger_scorecard.json`, blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared comparisons, zero matured candidate forecasts, zero unique eligible origins, 0% maturity coverage. Directional accuracy and confidence intervals remain null/NOT TESTED. Candidate probabilities/abstentions are not matured outcomes.

No settlement or new shadow run was performed because the source trading date and action-feed completeness were not verified.

## TejHQ rights and source freshness

- TejHQ terms page was freshly opened; revision shown is 2026-11-26. It states TejHQ has no NSE/BSE/NSE Indices licence; MIT covers code, not market data; personal research is permitted; raw data redistribution is prohibited; exchange terms apply independently. Terms: https://tejhq.dev/data-terms
- The page states keyless OHLCV/snapshot/actions/status rate limits and that free Hugging Face history runs through the end of the month before last. Adjusted prices and symbol history require a free API key. No key was requested or used; no paid endpoint accessed.
- Direct `https://api.tejhq.dev/v1/status` retrieval was retried via public web access and remains inaccessible. Source trading_date freshness and action-feed completeness therefore remain NOT VERIFIED. No trigger update; no inference that there were no corporate actions.

## Opening-gap disposition

NSE's official 2026 equities holiday page confirms 25 December 2026 is Christmas holiday. No opening-gap test is applicable today. Next regular trading session is Monday 28 December 2026. Official calendar: https://www.nseindia.in/resources/exchange-communication-holidays

## Acceptance disposition

- PASS: previously recorded shadow ledger structural integrity; current Render deploy identities freshly verified.
- FAIL / OPEN ENGINEERING: recovery consolidation falsely reads all three successful barriers as false; production release-SHA check still expects stale SHA; forecast public-contract smoke parser crashes on empty/non-JSON HTTP error bodies.
- BLOCKED: main-branch shadow/historical push activation pending PR #170; source trading date/action feed; adjusted-return historical data path subject to rights.
- NOT TESTED: frozen top-50 historical tournament, strict Jan–Jun → July forward scenario, monthly expanding windows, regime/event strata, independent historical recomputation, date-cluster bootstrap/Holm inference, portfolio economics, opening-gap accuracy today.
- NOT PROVEN: prospective predictive accuracy (zero matured eligible candidate forecasts); 126/252-session maturity. External human review NOT PERFORMED.
- Residual risk: exchange-level data rights remain unconfirmed; 21/60-session deployed API fold-size defect remains; no evidence of predictive superiority.

## Next actions

1. Inspect and correct the recovery workflow's barrier output wiring; job conclusions must be passed explicitly to final consolidation.
2. Harden the forecast smoke HTTP error parser for empty/non-JSON bodies without weakening endpoint status/schema checks.
3. Correct release-SHA validation using deployment ancestry/event-aware identity, not a stale literal.
4. Review PR #170 before any main workflow activation; no merge without approval.
5. Recheck TejHQ status/action feed next run; trigger only once if a genuinely newer trading date is verified.
6. Keep all decisions NO_TRADE and retain no raw bars or parquet.
