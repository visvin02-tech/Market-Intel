# MarketIntel MODEL-PROOF hourly audit — 2026-12-28 22:46 IST

**Disposition: PARTIAL / NOT ACCEPTED.** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Spend $0. Every decision remains NO_TRADE.

## Exact repository and deployment identities
- Main HEAD at inspection: `07578819a12d54b7216c207e858f8d706ccc1445` (2026-12-28T16:12:33Z).
- Research branch `research/model-proof-framework-2026-12-16` head: `3beb34a3f48d3d7a56c6074643cba7d8cff4fa94` (2026-12-25T06:18:00Z). Its exact-head push workflow lookup returned no runs.
- PR #155: freshly confirmed CLOSED/MERGED; head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. No merge or deployment action taken in this run.
- Render forecast engine `srv-dcai65p7lnhs73adfa8g`? Actual service ID: `srv-dcai65p7lnhs73bkr7ng`; live deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Render main app service `srv-dc7rcbvlk1mc73fk1j1g`; live deploy `dep-dckcbg56e07s73fj0r9g`, exact commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No secrets/environment values read.

## Current workflow evidence
- Main-branch recovery workflow run [52334081307](https://github.com/visvin02-tech/Market-Intel/actions/runs/52334081307), workflow ID `437936760`, on main SHA `07578819a12d54b7216c207e858f8d706ccc1445`.
- Barrier jobs `161860304953`, `161860826717`, `161861373195` completed as GitHub jobs, but each exported `passed=false`; final aggregation job `161861859131` failed. Its log explicitly shows all three false outputs. This is a workflow acceptance failure, not a model-accuracy result.
- Barrier 1 and 2 logs report no diagnostic files found for their artifact upload. Barrier 3 uploaded artifact [18066980697](https://github.com/visvin02-tech/Market-Intel/actions/runs/52334081307/artifacts/18066980697), ZIP SHA-256 `802196200b3523c13050eefd3693b751ad7c85ecdba1b247941b06d2e2cf5eb8`. The artifact was not decoded in this run; the exact assertion-level root cause of this new run remains NOT VERIFIED. Prior logbook evidence documents a stale expected main-app SHA (`8cb3cd...`) versus live `934af443...`; do not assume that explains this run without artifact confirmation. No unchanged rerun.
- Historical tournament workflow definition on main is `.github/workflows/model-proof-historical-tournament.yml`, blob `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. It remains bound to the pinned forecast-engine SHA and its source-rights-gated dataset path. No fresh historical tournament run was returned for the research branch on its current head. Prior verified strict holdout remains skipped by the unchanged rights gate; no rights flag was altered.
- Shadow workflow definition on main is `.github/workflows/model-shadow-validation.yml`, blob `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; it triggers on research-branch path pushes or manual dispatch. No trigger was issued.

## Shadow ledger, scorecard and source status
- Main `data/shadow/latest_run.json` blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: source date `2026-12-18`; completion `2026-12-20T20:18:54.038604Z`; 350 events (120 forecasts, 220 gate audits, 10 settlements); 0 new events; no raw market data persisted; deployed forecast engine SHA matches the pinned commit.
- Ledger blob `b0acedac7f0824c503040211e39ae280da1e946a`; recorded structural audit blob `8344710f20407a649c412d50df4c778adeada987`; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. Recorded audit says PASS_LEDGER_INTEGRITY, 350 events, zero errors/mismatches. It was read, not freshly replayed in this run, and does not certify accuracy.
- Challenger scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 0 matured candidate settlements; 0 eligible calls; 0 date clusters; maturity coverage 0%. Directional accuracy is N/A (0/0), not 0%. Balanced accuracy, precision/recall, MCC, Brier/log loss, calibration, ROC-AUC, bootstrap intervals and paired baseline skill remain NOT TESTED for the prospective matured cohort.
- TejHQ status URL `https://api.tejhq.dev/v1/status` was freshly attempted via web and returned inaccessible/internal error. Source trading date and action feed therefore remain BLOCKED/UNKNOWN. No source-date advancement verified; trigger remains `initial-shadow-run-2026-12-16`, blob `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`; no new shadow run triggered. A failed action-feed lookup is not evidence of no action.
- TejHQ terms page freshly checked, updated 2026-11-26: personal-use-only, no TejHQ NSE/BSE/NSE Indices licence, exchange rights independently unconfirmed, no raw-data redistribution. All use remains private personal research only. NSE's current Data for Research page says access is for approved academic/non-commercial projects; no request made. NSE's 2025-07-28 data-sharing list identifies some first-basket daily OHLC/security-wise reports, but does not establish a complete adjusted point-in-time top-50 history or unrestricted bulk rights. Paid historical products remain excluded.

## Opening, scenarios and accuracy
- Opening-gap check: BLOCKED / NOT TESTED. No verified current open/previous close and no qualifying pre-open frozen prediction snapshot were available. No index movement, stock >=2% gap or accuracy is inferred.
- Historical tournament accuracy and skill: BLOCKED / NOT TESTED because the strict collection/holdout was skipped at the unchanged source-rights gate. No historical directional accuracy percentage is asserted.
- Prospective directional accuracy: N/A (0/0 matured eligible forecasts); maturity coverage 0%. Do not label this 0% accuracy.
- 126/252-session outcomes: NOT MATURED / NOT PROVEN. 21/60-session deployed fold-size defect remains unresolved; no minimum sample threshold weakened.
- Symbol × horizon × month × regime scenario matrix, monthly Jan–Jun→Jul forward test, sector/news/shock/liquidity strata, date-cluster bootstrap/Holm historical inference, and full chronological portfolio economics: NOT TESTED / BLOCKED where appropriate. No sector/event labels or index evidence invented.
- External human review: NOT PERFORMED. Computational ledger audit is not external certification.

## Acceptance matrix
- PASS: PR #155 merge identity; exact Render live deployment identities; current main/research branch identities; existing shadow metadata/recorded structural-audit/scorecard inspected; current TejHQ terms and NSE research boundaries reviewed.
- FAIL: recovery workflow run 52334081307 final aggregation; all three barrier outputs false.
- BLOCKED: TejHQ status/action freshness; strict historical holdout at source-rights gate; prospective settlement/maturity.
- NOT TESTED: fresh shadow ledger replay; opening-gap accuracy; complete scenario matrix; independent historical metric recomputation; full portfolio simulation; assertion-level diagnosis of run 52334081307 until artifact 18066980697 is decoded.
- NOT PROVEN: prospective accuracy, predictive superiority, calibration, 100%, 126/252 maturity, product clearance.
- NOT PERFORMED: independent external human review.

## Next action and residual risk
- Decode artifact 18066980697 and isolate the current barrier output failure before any targeted rerun; do not rerun unchanged jobs or weaken assertions.
- Retry TejHQ status and action feed next scheduled check; trigger only once after a newer source trading date is directly verified.
- Keep forecasts immutable; settle only with complete verified price and corporate-action data.
- Keep historical strict holdout blocked until rights-compliant data is actually available. Keep long horizons blocked until actual maturity.
- Residual risks: exchange-level rights unconfirmed; source/action feed stale or unavailable; zero matured prospective denominator; unrun historical holdout and scenario matrix; deployed 21/60 fold adequacy defect; no external human review.
- $0; no authorization request, restricted/chargeable data, raw bars, merge/deployment, secrets/DB/security changes, or live execution.
