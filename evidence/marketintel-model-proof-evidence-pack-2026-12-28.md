# MarketIntel MODEL-PROOF evidence pack — 28 December 2026

**Disposition: PARTIAL / NOT ACCEPTED.** This pack records the evidence actually available at 04:45 Asia/Kolkata on 28 December 2026. It is not a claim of 100% completion, predictive superiority, product clearance, or investment readiness.

**Operating constraints:** $0 spend; public/free sources only; no additional NSE authorization requested; no restricted or chargeable data; no raw market bars retained; no live trades, broker orders, IPO applications or investment execution. All decisions remain `NO_TRADE`. All TejHQ-derived results are `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; exchange-level reuse rights remain unconfirmed.

## 1. Identity and reproducibility

| Item | Exact evidence |
|---|---|
| Repository | `visvin02-tech/Market-Intel` |
| Main HEAD inspected before this documentation update | `3b2311ad6fe03d27cb9a8752dddfc7d8d018f91f` |
| PR #155 | CLOSED/MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126` |
| Research branch | `research/model-proof-framework-2026-12-16` (still exists) |
| Deployed forecast engine | Render deploy `dep-dce26ogn74is738pe56g`, SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` |
| Main application | Render deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` |
| Shadow workflow definition blob | `c6b884c724d925b1f1fd7d61c485e54c66908e1c` |
| Historical workflow definition blob | `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4` |
| Current logbook/addendum | [Completion logbook](../docs/COMPLETION_PROGRAMME_LOGBOOK.md); [04:45 IST addendum](../addenda/2026-12-28-0445-IST-model-proof-hourly-audit.md) |

The live forecast service remains pinned to the exact deployed engine commit above; research-branch code is not treated as deployed code. No merge or deployment was performed.

## 2. Prospective shadow evidence

Latest `data/shadow/latest_run.json` blob: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.

- Run completion: `2026-12-20T20:18:54.038604Z`.
- Latest source trading date: `2026-12-18`.
- Symbols loaded: 10/10.
- Ledger events: 350 total — 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- New events in that run: 0.
- Raw market data persisted: false.
- Rights status: `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`.
- Trading authorized: false.

Ledger blob: `b0acedac7f0824c503040211e39ae280da1e946a`.

Recorded independent structural audit blob: `8344710f20407a649c412d50df4c778adeada987`. It reports `PASS_LEDGER_INTEGRITY`, 350 events, 0 errors, 0 input-reconstruction mismatches, and ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is an integrity/hash/event-relationship audit only, not a predictive accuracy certificate or external human review. It was not freshly recomputed during the 04:45 run.

### Prospective/challenger accuracy

Scorecard blob: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`.

| Measure | Observed result | Interpretation |
|---|---:|---|
| Matured candidate forecasts | 0 | No settled candidate outcomes |
| Eligible directional calls | 0 | No denominator |
| Directional accuracy | N/A (`0/0`) | Not 0%; not testable |
| Maturity coverage | 0% | No candidate forecast reached an eligible settlement |
| Date clusters / accuracy CI | 0 / N/A | Bootstrap not testable |
| Candidate × benchmark × horizon comparisons | 48 NOT TESTED | No inferential claim |
| External human review | NOT PERFORMED | Computational integrity is not human acceptance |

A separate previously recorded AXISBANK 252-session gate diagnostic is **PRELIMINARY / LOW POWER**: directional accuracy **10% (1/10)**, balanced accuracy 10%, ROC-AUC 0.04, candidate Brier 0.379142 versus baseline 0.278839 (Brier skill −35.97%), return MAE 0.348667 versus zero-return MAE 0.291201. This isolated, weak diagnostic is not a pooled cohort result, not confirmatory, and not a deployable API output. Do not interpret it as model skill.

No matured short-horizon candidate outcomes are established by the inspected latest scorecard. 126- and 252-session prospective outcomes remain NOT MATURED / NOT PROVEN.

## 3. Historical tournament

Workflow run `50740896972` completed its bounded CPU research tests successfully. The explicit strict historical collection/holdout step was **SKIPPED** by the unchanged source-rights approval gate. Artifact `17412341941` is only 816 bytes; SHA-256 `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`. It is gate/environment evidence, not a scorecard, forecast set, or accuracy result.

Therefore no historical directional-accuracy percentage, MAE/RMSE/MASE, calibration, ROC-AUC, date-cluster confidence interval, Holm-adjusted superiority result, or full portfolio-economics result is accepted from this run. These are BLOCKED/NOT TESTED, not silently treated as zero or passed. No raw dataset was fetched to bypass the gate.

## 4. Engineering and operational checks

### Recovery workflow

Run `52173054109` on main HEAD `3b2311ad6fe03d27cb9a8752dddfc7d8d018f91f`:
- Three barrier jobs: SUCCESS.
- Final aggregation: FAILURE.
- Test result: 221 passed / 1 failed.
- Sole failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`.
- Root cause: stale expected app SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` conflicts with actual live main app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Artifact `18001755387`, SHA-256 `23d937fa74e39d72213f8713ca0b1c4177ea0534fba91bbab2c71d3741213b54`.
- No unchanged rerun was started.

### Known deployed engine defect

The deployed API has a maximum horizon of 60 sessions and a hard-coded `test_size=80`; 21/60-session validation folds therefore have fewer than five test origins. This remains a real fold-adequacy defect. Minimum sample requirements were not weakened. A separate research patch is required; no deployment is authorized.

### Source freshness and opening gaps

`https://api.tejhq.dev/v1/status` was attempted but inaccessible through the available retrieval route. Current source trading date and corporate-action feed are BLOCKED/UNKNOWN. The trigger file remains unchanged (`initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`). No new shadow run was triggered because a newer source date was not verified. Failure to retrieve the action feed is not evidence of no corporate action.

The 04:45 IST check was pre-open. Opening-gap accuracy is NOT TESTED; no open/previous-close values or gap directions were inferred. Post-open scoring requires verified observations and forecasts frozen before the opening.

## 5. Acceptance matrix

| Gate | Status | Reason |
|---|---|---|
| PR #155 implementation merged to main | PASS | Merge commit recorded |
| Research branch and workflow definitions | PASS | Branch exists; exact workflow blobs inspected |
| Forecast engine deployment identity | PASS | Exact pinned Render SHA verified |
| Main app deployment identity | PASS | Live deploy identity verified |
| Shadow ledger structural integrity | PASS (recorded, not freshly rerun) | 350 events; zero recorded structural errors |
| Shadow candidate directional accuracy | NOT PROVEN | 0/0 matured eligible calls; N/A |
| Historical bounded tests | PASS | Run `50740896972` |
| Historical strict holdout and scorecard | BLOCKED | Existing rights gate skipped collection |
| Recovery final acceptance | FAIL | 221 passed, 1 stale-SHA fixture failure |
| TejHQ source date/action feed | BLOCKED | Endpoint unavailable; freshness/actions unknown |
| New source-date shadow run | BLOCKED / NOT TRIGGERED | No newer date verified |
| Opening-gap accuracy | NOT TESTED | Pre-open check; no opening observations |
| Symbol × horizon × month × regime scenario matrix | NOT TESTED | No accepted complete licensed dataset/evaluation artifact |
| Sector rotation / earnings-news / official index strata | NOT TESTED | Reliable labels/publication timestamps/index data not established |
| Full portfolio simulation | NOT TESTED | No complete chronological cost/turnover/tax/drawdown simulation |
| 126/252-session prospective maturity | NOT PROVEN | Outcomes not matured and verified |
| 21/60-session deployed fold adequacy | FAIL / DEFECT | Fewer than five test origins under current test size |
| Independent historical metric recomputation | NOT TESTED | No rights-cleared historical scorecard to recompute |
| External independent human review | NOT PERFORMED | No independent reviewer engaged |
| Predictive superiority / 100% accuracy | NOT PROVEN | No powered untouched confirmatory evidence |

## 6. Completion decision

**Overall: PARTIAL — NOT 100%, NOT ACCEPTED FOR PRODUCT OR TRADING USE.**

The available evidence supports implementation identity, the recorded shadow ledger's structural integrity, and bounded test execution. It does not support a verified predictive-accuracy claim. Candidate directional accuracy is N/A because there are zero matured eligible forecasts; the isolated 10% AXISBANK 252-session diagnostic is low-power and adverse. The historical holdout is blocked by source rights. Scenario coverage, opening-gap scoring, complete independent historical recomputation, full portfolio economics, long-horizon maturity, and external human review remain open.

Earliest honest completion path: repair the stale smoke fixture on an isolated reviewed branch; obtain only genuinely permitted source coverage without changing rights gates; verify source/action timestamps; then accumulate frozen prospective settlements and execute the predeclared scenario/benchmark/statistical tests. Long-horizon acceptance must wait for actual maturity. No deployment or product clearance follows automatically.

**Safety invariant:** $0 spend; no additional NSE authorization request; no restricted/chargeable data; no raw bars in artifacts/repository; no merge/deploy without approval; no secrets/DB/security changes; no live execution. `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`; `NO_TRADE`.


## Final-day update — 2026-12-28 14:46 IST

This update supersedes the operational freshness snapshot in the earlier 04:45 section where the two differ. It does not upgrade any blocked or unproven model gate.

- Latest surveillance addendum: [14:46 IST audit](../addenda/2026-12-28-1446-IST-model-proof-hourly-audit.md).
- Latest recovery workflow inspected: [run 52230170115](https://github.com/visvin02-tech/Market-Intel/actions/runs/52230170115), workflow ID 437936760, main SHA `0ad68879fd4be7ca4e97cb397db4df7e4fdeb59b`. All three recovery barriers reproduced one stale deployed-SHA assertion; 221 tests passed and 1 failed. The expected SHA in the workflow is `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while the live main app is `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No unchanged rerun or fixture weakening was performed. Diagnostic artifact SHA-256: `ad5dcba9c02baf3e914c34ed371faeca07002da56da78d5686d3146a14f20a10`.
- Render forecast engine remains LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main app remains LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No fresh route-level smoke was completed.
- Shadow metadata remains at source date 2026-12-18 and last completion 2026-12-20T20:18:54.038604Z; 350 recorded events, no new events. Candidate matured eligible calls remain 0/0, so directional accuracy is N/A and maturity coverage 0%. The recorded ledger hash audit was not freshly recomputed during this update.
- TejHQ current status/action feed remains unverified through the available retrieval route; no new trigger or shadow run was dispatched. Strict historical holdout remains rights-gated. Opening-gap, complete scenario matrix, independent historical recomputation and full portfolio economics remain NOT TESTED. 21/60 deployed fold adequacy remains a FAIL/DEFECT; 126/252 maturity remains NOT PROVEN; external human review remains NOT PERFORMED.
- Updated acceptance decision: **PARTIAL / NOT ACCEPTED**. No 100% accuracy, predictive superiority, product clearance or trading-readiness claim. All research remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; all decisions NO_TRADE. $0 spend; no authorization request, restricted data, raw-bar retention, merge/deploy, secret/DB/security change or execution.


## Final-day update — 2026-12-28 15:48 IST

- Latest audit: [15:48 IST addendum](../addenda/2026-12-28-1548-IST-model-proof-hourly-audit.md), commit `041f39f4f505d39a71d71fa16a03803b4110f2e4`. Main logbook append commit: `1df45f372035d708db41ab1d2bd656dabae56a15`.
- Recovery run [52264473747](https://github.com/visvin02-tech/Market-Intel/actions/runs/52264473747): all three barrier jobs completed but exported false validation results; final aggregate failed. This confirms the recovery gate remains FAIL; no unchanged rerun or fixture weakening.
- Render forecast engine remains LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main app remains LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No deployment or configuration change.
- Shadow metadata remains source date `2026-12-18`, last completion `2026-12-20T20:18:54.038604Z`; 350 events and no new events. Matured eligible candidate calls remain 0/0, so directional accuracy is N/A, not 0%.
- TejHQ status/action feed could not be retrieved in this run; no newer date was confirmed, no shadow trigger fired. Historical holdout remains rights-gated. Opening-gap, complete scenario matrix, independent historical recomputation and full portfolio economics remain NOT TESTED. 21/60 deployed fold adequacy remains FAIL/DEFECT; 126/252 maturity NOT PROVEN; external human review NOT PERFORMED.
- Updated decision: **PARTIAL / NOT ACCEPTED**. No predictive superiority, 100% accuracy, product clearance or trading-readiness claim. All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; all decisions NO_TRADE; $0 spend and no authorization request, restricted data, raw-bar retention, merge/deploy, secret/DB/security change or execution.


## 16:44 IST workflow diagnosis

- New recovery run [52274729866](https://github.com/visvin02-tech/Market-Intel/actions/runs/52274729866) failed final aggregation. All three barrier jobs completed, but each barrier output was false.
- Diagnostic artifact ID `18041109244`; SHA-256 `07329fe3b9f3e9064209b1329f35136826a969053054a7ce16084bd01615ba5d`. Its pytest summary is **221 passed, 1 failed**. The single failure is `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`: workflow expected SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, but latest deployment SHA recorded in the logbook is `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Root cause is a stale/mismatched expected-SHA contract. This is a test/acceptance-contract failure, not evidence of a predictive-model defect. No unchanged rerun or weakened fixture.
- TejHQ status remains unavailable in this run (web retrieval error and direct runtime DNS failure); source trading date and action state UNKNOWN/BLOCKED. No shadow trigger was changed. `latest_run.json` still records 2026-12-18, completed 2026-12-20T20:18:54.038604Z, 350 events, and a recorded VALID structural audit; no fresh ledger recomputation or accuracy claim.
- Addendum: [16:44 IST audit](../addenda/2026-12-28-1644-IST-model-proof-hourly-audit.md). Main logbook append commit: `efe00c18184972a7be3cabbb30667635209d6569`; addendum commit: `77895922c01a359de87eb8c1e65d40f224bfe926`.
- Acceptance remains **PARTIAL / NOT ACCEPTED**. Prospective eligible matured calls 0/0 (accuracy N/A); strict historical holdout BLOCKED; scenario/opening-gap and independent historical recomputation NOT TESTED; long-horizon maturity NOT PROVEN; external human review NOT PERFORMED. All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; all decisions NO_TRADE; $0 spend.


## Final-day update — 2026-12-28 22:46 IST

This update records the latest repository/workflow check and does not upgrade any blocked, failed, untested or unproven model gate.

- Latest surveillance: [22:46 IST addendum](../docs/addenda/2026-12-28-2246-IST-model-proof-hourly-audit.md), commit `b3ef9a8eaeaac2b22207d8c9db6b5f743b1108ec`.
- Main HEAD observed: `07578819a12d54b7216c207e858f8d706ccc1445`; research branch head `3beb34a3f48d3d7a56c6074643cba7d8cff4fa94`; PR #155 confirmed merged at `731d98fdc8abfc8931c1b5adb33c666826143126`.
- Recovery run [52334081307](https://github.com/visvin02-tech/Market-Intel/actions/runs/52334081307): three barrier jobs completed but exported false; final aggregation failed. Barrier 3 diagnostic artifact [18066980697](https://github.com/visvin02-tech/Market-Intel/actions/runs/52334081307/artifacts/18066980697), SHA-256 `802196200b3523c13050eefd3693b751ad7c85ecdba1b247941b06d2e2cf5eb8`. Its contents were not decoded in this run; exact root cause is NOT VERIFIED. No unchanged rerun.
- Forecast engine remains live on `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; main app remains live on `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Shadow metadata remains source date 2026-12-18, completed 2026-12-20T20:18:54.038604Z, 350 events and 0 new events. Candidate matured eligible calls remain 0/0; directional accuracy N/A and maturity coverage 0%. Recorded structural ledger audit was not freshly replayed.
- TejHQ status/action feed remains inaccessible; no newer trading date verified, trigger unchanged and no shadow run dispatched. Opening-gap accuracy BLOCKED / NOT TESTED. Historical strict holdout remains rights-gated; complete scenario matrix, independent historical recomputation and full portfolio economics remain NOT TESTED. 126/252 maturity and predictive superiority remain NOT PROVEN; external human review NOT PERFORMED.
- Acceptance remains **PARTIAL / NOT ACCEPTED**. No 100% accuracy, product clearance or trading-readiness claim. All data use remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE; $0 spend.
