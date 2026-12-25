# MarketIntel MODEL-PROOF — 26 Dec 00:40 IST corrective execution audit

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED  
**Decision:** NO_TRADE; no execution.  
**Spend:** $0. No credentials or authorization requested. No restricted or paid data accessed.

## Repository and pull requests

- Main HEAD at inspection: `fd061199740529eb0afda6f6a6460f193d230f43`.
- PR #155: CLOSED/MERGED; research branch head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #171: OPEN/DRAFT; head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. No merge or deployment.

## Corrected CI diagnosis — important

- Recovery workflow run: `51827654117`, commit `fd061199740529eb0afda6f6a6460f193d230f43`, created 2026-12-25T18:15:19Z.
- Three barrier jobs were marked successful at the job level because validation steps use `continue-on-error: true`; their internal result outputs were `false`. The final aggregator accurately read false/false/false and failed.
- Barrier 1 logs show **221 tests passed and 1 failed**. Exact failing test: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. It asserts that the deployed app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` appears in `.github/workflows/production-live-acceptance-smoke.yml`, but the workflow still contains stale expected PR SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- Therefore the prior description of a pure output-propagation/aggregation defect was incomplete and incorrect. The primary cause evidenced by logs is a genuine stale-SHA test failure; the barrier job's green conclusion masks its inner test failure. Correct this diagnosis in subsequent reporting.
- No unchanged retry was started. PR #171 remains draft; no change was merged.

## Shadow ledger and scorecards

- Ledger blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- Independent audit blob SHA: `8344710f20407a649c412d50df4c778adeada987`; `PASS_LEDGER_INTEGRITY`, 0 errors, 0 reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This checks ledger integrity, not forecast accuracy or human acceptance.
- Independently joined 10 one-session forecast/settlement pairs: 6 correct, **60.0% directional accuracy (6/10)**. All target 2026-12-17; one date cluster, hence LOW POWER and no valid date-cluster bootstrap inference. Four errors: RELIANCE, INFY, MARUTI, AXISBANK. No paired majority/base-rate/zero/momentum baseline recomputation available.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 0 matured candidate forecasts, 48 comparisons; no candidate directional accuracy or bootstrap inference can be claimed.
- Historical candidate gate records include horizon-specific outputs (e.g. 5-session accuracy 62.5%, n=64; 60-session accuracy 60%, n=20; 252-session accuracy 10%, n=10), but all are tagged `USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED`. They are not accepted historical evidence; 60/126/252 samples are LOW_POWER and no external source authentication has been completed.

## Source freshness and data rights

- `latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e` records latest source trading date 2026-12-18 and no new events. The authoritative status endpoint `https://api.tejhq.dev/v1/status` could not be retrieved in this run. No new date was inferred; no trigger was written.
- TejHQ terms page, updated 2026-11-26: `https://tejhq.dev/data-terms`. It states TejHQ holds no NSE/BSE/NSE Indices licence, personal use is permitted by TejHQ's terms, and raw data redistribution is prohibited. Exchange-level reuse rights remain independently unconfirmed.
- The historical tournament script records `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED` and describes ephemeral raw-data handling, but inspection of its collection entry path did not establish an explicit fail-closed exchange-rights approval check before dataset download. Historical workflow was not dispatched; no raw data downloaded.
- Current TejHQ documentation distinguishes keyless OHLCV/snapshot/actions from adjusted-price endpoints requiring a free key; no key was requested or used.

## Render deployment evidence

- Forecast engine service `marketintel-forecast-engine`: latest live deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, finished 2026-12-11T16:24:32Z; still the pinned deployed engine.
- Research endpoint service `marketintel-research-endpoint`: latest live deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`, finished 2026-12-18T06:56:02Z. This is the deploy commit, distinct from the earlier health-reported release SHA; no environment values were inspected.

## Acceptance matrix

| Gate | Status | Evidence / residual risk |
|---|---|---|
| Shadow ledger integrity | PASS | Independent audit, 350 events, 0 errors |
| One-session diagnostic accuracy | PRELIMINARY / LOW POWER | 60.0% (6/10), one date cluster |
| Official engine gate | FAIL / INCONCLUSIVE | All ten matured one-session official gates abstained |
| Candidate comparisons | NOT PROVEN | 0 matured candidate forecasts / 48 comparisons |
| Historical tournament | BLOCKED / NOT ACCEPTED | No fail-closed rights gate verified; no run dispatched |
| Scenario monthly walk-forward | NOT TESTED | No accepted, independently authenticated licensed PIT dataset |
| Opening-gap validation | NOT TESTED | No verified current open/previous close and no eligible pre-open frozen predictions |
| 21/60/126/252 prospective maturity | BLOCKED / NOT PROVEN | Outcomes not matured; engine max horizon 60 |
| CI recovery acceptance | FAIL | 221 pass, 1 stale-SHA test failure in barrier 1; job-level continue-on-error masks step failure |
| External human review | NOT PERFORMED | Computational ledger audit is not human certification |

## Next actions

1. Keep PR #171 draft until the expected-SHA test and complete CI suite are reproducibly green; do not merge/deploy.
2. Add a reviewed default-deny rights gate before any historical dataset download; no TejHQ history collection until lawful scope is established without changing user authorization.
3. Recheck TejHQ status next run; only trigger once if a newer trading date is positively verified.
4. Preserve new matured short-horizon outcomes and independently compute paired baselines; do not backfill.
5. Leave scenario/opening-gap and unmatured long horizons NOT TESTED/BLOCKED.
6. Keep every result PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED and every decision NO_TRADE.

**Conclusion:** no new predictive acceptance milestone. The ledger integrity remains PASS; the latest CI failure is a real stale deployed-SHA test failure, not a pure output aggregation bug. Overall model proof remains NOT PROVEN.
