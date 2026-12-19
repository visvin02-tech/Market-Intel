# 2026-12-19 11:47 IST — exact-head workflow, deployment and shadow review

## Summary
This review supersedes earlier assumed CI status with the live GitHub PR metadata and workflow runs fetched in this execution. PR #155 is OPEN / UNMERGED. Current PR head: `65bc60199e4d38e2c12de7177fdd311537ec5803`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`. PR metadata reports 284 commits and 99 changed files.

## Exact-head workflow evidence
Fetched pull_request workflow runs for the exact head. Four succeeded and three failed:
- PASS: model-proof framework tests, run 50447753842.
- PASS: IPO Intelligence V2 tests, run 50447753824.
- PASS: three-barrier recovery, run 50447753853.
- PASS: public-source India market model tournament software/rights-gate job, run 50447753885.
- FAIL: live production acceptance, run 50447753935, job 155658658883.
- FAIL: isolated forecast service smoke, run 50447753880, job 155658658606.
- FAIL: IPO pre-listing live route smoke, run 50447753816, job 155658658725.

### Confirmed failure details
1. Forecast smoke: `/health` response was parsed as JSON; the response body was empty/non-JSON and raised `JSONDecodeError: Expecting value: line 1 column 1 (char 0)`. Workflow file: `.github/workflows/forecast-service-smoke.yml`, blob SHA `25d8d4a86ef99e50dc4cb143547d8c547b852fb0`. Root cause in the smoke client: it unconditionally calls `json.loads` for successful responses and HTTP errors without checking body emptiness or content type. Corrective design: capture status/headers/body separately, safely decode JSON only when valid, emit bounded non-JSON diagnostics, retain exact health/schema/409 assertions. No patch or rerun performed.
2. Production acceptance: `/api/forecast-engine/health` returned HTTP 503 with `FORECAST_ENGINE_UNREACHABLE`, message `The read operation timed out`. This is a live dependency/proxy timeout, not the JSON parser issue. No assertion was relaxed and no deployment performed.
3. IPO pre-listing smoke: same empty/non-JSON body JSONDecodeError. Workflow file `.github/workflows/ipo-prelisting-live-smoke.yml`, blob SHA `487bebb52cf20bc72046fa82ffc46d027b4a143c`. Corrective design is the same guarded HTTP/JSON response handling while retaining health readiness and OpenAPI route assertions. No patch or rerun performed.

## Render deployment evidence
Render services were read through the connected Render account; no secrets or environment values accessed.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: latest LIVE deploy commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`; free plan, Singapore region, public ingress `0.0.0.0/0`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: latest LIVE deploy commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; pinned commit unchanged; public ingress `0.0.0.0/0`.
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: latest LIVE deploy commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`; free plan, Oregon region, public ingress `0.0.0.0/0`.
Public ingress remains a security-review finding. No network/security changes made.

## Shadow ledger
Fetched `data/shadow/latest_run.json`: source trading date `2026-12-16`; 60 forecasts, 160 gate audits, 220 events, zero settlements; stored ledger audit VALID with zero errors; raw_market_data_persisted=false; source rights label PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED. latest_run blob SHA `9eea92aa4c0399a0b6378390a1f0d852a0ffd668`.
Fetched `data/shadow/shadow_predictions.jsonl`; current blob SHA `3852cd87733eba6c889f1b343d89709bb49e63f7`. Latest appended 252-session AXISBANK gate audit has 10 OOS forecasts, two folds, ROC-AUC 0.04, Brier 0.379142 versus baseline 0.278839, regression MAE 0.348667 versus zero-baseline 0.291201, LOW_POWER_NOT_PROVEN and FAIL_OR_INCONCLUSIVE. Its original and reconstructed input hashes match. This is adverse diagnostic evidence, not a live-engine output; official engine gate reports NOT_SUPPORTED_BY_DEPLOYED_ENGINE. No settlement was appended.
Independent ledger audit script was inspected but not executed in this run. TejHQ status endpoint lookup failed in this run; no new trading date or action status confirmed, so no trigger or settlement created.

## Historical tournament and source rights
Tournament software tests and rights check passed, but external EOD collection and strict holdout step were SKIPPED because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. No raw data downloaded or persisted by this review.
Fresh public-source lookup: TejHQ terms revision 2026-11-26 https://tejhq.dev/data-terms state personal research is allowed, raw redistribution prohibited, and TejHQ holds no NSE/BSE/NSE Indices licence; exchange rights remain independently unresolved. RBI DBIE has downloadable historical time series; April 2026 RBI handbook documents frequencies, revisions and DBIE access. No RBI series ingested; release-vintage capture still required. Sources: https://data.rbi.org.in and https://www.rbi.org.in/Scripts/PublicationsView.aspx?id=24094.

## Acceptance
- Exact-head CI: 4 PASS / 3 FAIL.
- Historical tournament software tests: PASS; strict market-data holdout: BLOCKED by deferred rights gate.
- Shadow ledger stored integrity: PASS; fresh source status: BLOCKED; settlements: zero.
- Predictive superiority: NOT PROVEN; 252-session diagnostic adverse and low power.
- Sector/index tests: NOT TESTED; full portfolio economics: NOT TESTED.
- External human review: NOT PERFORMED.
- 126/252-session prospective outcomes: NOT MATURED.
- All data/model results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE.

## Next actions
1. Research-only patch to both smoke clients: robust status/content-type/empty-body handling; preserve original assertions.
2. Investigate forecast engine timeout with bounded read-only diagnostics; do not redeploy or weaken acceptance.
3. Fresh TejHQ status/action feed check on next run; trigger only once if a genuinely newer trading date is verified.
4. Keep rights gate closed; no credentials or authorization request.
5. Run independent shadow audit after any future ledger update.
6. Continue append-only evidence; no merge, deployment, paid access, raw-data persistence, or trade.
