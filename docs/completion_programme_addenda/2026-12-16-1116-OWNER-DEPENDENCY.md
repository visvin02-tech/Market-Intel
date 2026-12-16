# Owner dependency and smoke evidence correction — 2026-12-16 11:16 IST

## Confirmed blocker

- Post-test monitor run [49724162924](https://github.com/visvin02-tech/Market-Intel/actions/runs/49724162924) checked main API health at 05:10:46Z: HTTP 200; PostgreSQL configured; market data NOT CONNECTED; app-side token configured; release SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- That same workflow log explicitly reports GitHub Actions secret `MARKETINTEL_API_TOKEN` as MISSING.
- Source refresh run [49727427213](https://github.com/visvin02-tech/Market-Intel/actions/runs/49727427213) explicitly skipped adapter refresh with warning `MARKETINTEL_API_TOKEN missing; source refresh skipped`.

**Owner action:** add the already-authorised existing Render token as a GitHub Actions repository secret named exactly `MARKETINTEL_API_TOKEN`. Do not send its value in chat, logs or issue comments. After the owner confirms the key exists, run a presence-only health monitor, then a bounded, rights-approved ingestion. Separate approval for internal NSE EOD research use remains required.

## Production smoke evidence

- [49721109074](https://github.com/visvin02-tech/Market-Intel/actions/runs/49721109074) passed against expected release SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- HTTP 200: health, system readiness, storage, market-data status, exchange-intelligence health, backtest health, forecast-engine health, historical health, IPO health, IPO prelisting health, IPO demand health and IPO outcome summary.
- Expected fail-closed behavior: stored RELIANCE historical decision HTTP 422 `INSUFFICIENT_HISTORICAL_BARS`; unauthenticated historical POST, development-logbook GET and development-logbook POST all HTTP 401.
- Readiness reports persistent PostgreSQL CONNECTED in Oregon, schema >=v3, canonical development_logbook >=7 rows. `trade_permission=NO_TRADE`; `broker_execution=false`.
- This smoke accepts the currently deployed old release only. Main is 60 commits ahead of that release and includes runtime code, so the main release remains unaccepted and undeployed.

## Restore branch comparison

- Neon restore-drill branch `br-bitter-fire-arwvbl3a`: v3, development_logbook 9 rows, exchange bars 0, evidence 0.
- Production primary: v3, development_logbook 22 rows, exchange bars 0, evidence 0.
- The branch is an older snapshot; no writes were made and this does not constitute an independent encrypted backup/restore acceptance.

Status remains RESEARCH ONLY / NO TRADE. No secret value was accessed, and no production or database mutation was performed.