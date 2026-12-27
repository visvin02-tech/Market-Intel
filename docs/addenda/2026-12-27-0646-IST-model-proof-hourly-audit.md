# MarketIntel MODEL-PROOF follow-up — 2026-12-27 06:46 IST

## New CI evidence after the 06:43 audit
- PR #186 remains a draft CI-only correction for the stale deployed-app SHA expectation: https://github.com/visvin02-tech/Market-Intel/pull/186.
- Recovery run 52036636965: Barrier 1 completed SUCCESS; Barrier 2 was still IN_PROGRESS at the time of inspection; final result not yet available.
- Production live acceptance smoke run 52036636967 was still IN_PROGRESS.
- Isolated forecast service smoke run 52036636962 completed FAILURE. Job: forecast-public-contract, job ID 160895524670.
- Exact job-log exception: Python json.decoder.JSONDecodeError at the request helper's json.loads() while processing the /health response. The helper parses HTTPError response bodies as JSON without preserving/logging the HTTP status first. Thus the observed defect is that the response was non-JSON; exact HTTP status and body were not captured. Do not assert a 404/502 or infer service outage from this trace alone.
- The current public web retrieval route could not open https://marketintel-forecast-engine.onrender.com/health or /openapi.json. Render control-plane still reports the forecast service as not suspended and the pinned deploy as LIVE. No deploy or retry was performed.

## Interpretation and next action
- The stale EXPECTED_APP_SHA test failure is independently confirmed and the one-line PR #186 correction remains appropriate.
- The separate forecast smoke failure is a diagnostic gap in the smoke script: its HTTPError handler assumes an error response body is JSON, obscuring the actual HTTP status/content type. A follow-up change should capture status and a bounded text snippet before attempting JSON parsing, and retry only explicitly transient HTTP statuses; do not mask genuine 4xx contract failures.
- Do not rerun the failed forecast smoke unchanged. Wait for current recovery/production checks to complete, then create a separately reviewed diagnostic patch if the endpoint response issue persists.
- No secrets read, no endpoint credentials, no raw market data, no deployment, merge, spend, rights bypass or investment execution. Every decision remains NO_TRADE.
- Model-proof evidence remains unchanged: latest_run 2026-12-20T20:18:54.038604Z; 350 ledger events; 0 matured candidate forecasts; source date unverified; historical tournament and full scenario matrix NOT TESTED; long-horizon outcomes NOT PROVEN; external human review NOT PERFORMED.
