# 2026-12-20 18:46 IST — MODEL-PROOF surveillance and shadow validation

## Scope and safety
Read-only inspection of PR #155, research branch, current GitHub Actions runs/artifacts, shadow files and Render deployments. No merge, deployment, secret/environment read, database mutation, rights-gate change, new authorization request, paid service, broker order, trade or IPO application. $0. Research/shadow only; all decisions remain NO_TRADE.

## Repository and exact code state
- Repository: [visvin02-tech/Market-Intel](https://github.com/visvin02-tech/Market-Intel).
- PR #155 remains OPEN and UNMERGED: https://github.com/visvin02-tech/Market-Intel/pull/155.
- Research branch: `research/model-proof-framework-2026-12-16`.
- Latest branch commit inspected after the shadow workflow's automatic ledger append: `d6a59626f6285018376801bd975717c0a07525b6` (`shadow: append immutable forecast and settlement events`). The latest exact-head PR test run inspected was on pre-append head `5108516f497967dc9c56014c2eace7c0e986cd89`, PR merge ref `372e4cb99e44ef4a1e2db852c884c4cf88a185a7`; exact-head CI for the post-run auto-commit `d6a5962...` has not been established.
- The historical tournament workflow file's latest run inspected was run 50624239210, head `5108516...`; actual collection/holdout step was SKIPPED by `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. Artifact 17365197398 is 816 bytes, SHA-256 `64f62929c9a427f6bee497ac69e47cc4128ee450fd95cf149d5986152e597703`; this is rights-gate/environment evidence, not a scorecard.

## Engineering and workflow evidence
- Probability challenger workflow run 50624239230: SUCCESS; 12 challenger/scorer tests passed. One sklearn deprecation warning only.
- Prospective shadow workflow run 50624233714: SUCCESS. It loaded 10/10 symbols, recorded 120 forecasts and 10 settlements, no fetch errors, and ran the challenger scoring and independent ledger audit. The pinned forecast engine was `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- The shadow workflow artifact 17365128258 (SHA-256 `b2baff705678ea5225487b9ed64130e2defa8bbd3e5514f9f3c45a4fc645e890`) is a pre-append snapshot with 290 events (120 forecasts, 160 gate audits, 10 settlements). The current branch files subsequently show 350 events (120 forecasts, 220 gate audits, 10 settlements); latest_run blob SHA `fc2aefd00bcd3d57342e504faf45212f41b46501`, ledger blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`, independent audit file blob SHA `8344710f20407a649c412d50df4c778adeada987`. The branch-resident independent audit reports `PASS_LEDGER_INTEGRITY`, 350 events, zero errors, zero input reconstruction mismatches, and ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. The 290-event run artifact predates the 350-event branch state and is not presented as an audit of that later snapshot; the later audit's generating run linkage is not available in the current run.
- The challenger scorecard reports 0 candidate forecasts with matured settlements; all 48 candidate/benchmark/horizon comparisons are `NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS`. No challenger has been accepted or promoted.
- Three-barrier recovery run 50624239179: all three barrier jobs completed SUCCESS, but the final aggregator job failed because its three inputs were `false`. This is a workflow-output/aggregation defect, not a failure of the three validation jobs. The exact workflow source path was not located in this inspection, so no speculative patch or unchanged rerun was made. Barrier-3 diagnostic artifact 17365875013 (1,701 bytes; SHA-256 `0f399fd04fa3b72039009acd463c2f78c302e3e6fd20aa2d37f4858f889153db`) was recorded.
- Other exact-merge-ref runs returned SUCCESS: model-proof framework tests 50624239174, production acceptance smoke 50624239159, forecast service smoke 50624239205, IPO V2 tests 50624239378, IPO pre-listing smoke 50624239269. These are code/route checks, not model superiority evidence.

## Historical performance and limitations
- Existing derived-only historical recheck remains adverse: Brier skill vs 50% baseline was negative at every horizon (1: -0.15%; 5: -0.66%; 21: -3.16%; 63: -5.67%; 126: -4.66%; 252: -11.49%). The 21-session date-cluster Brier improvement was -0.007860 with 95% CI [-0.010962, -0.005019], adverse to the model. 63/126/252 remain low power. This is exploratory, not an untouched confirmatory holdout.
- Latest 252-session AXISBANK diagnostic remains adverse: AUC 0.04, Brier 0.3791 versus baseline 0.2788, MAE 0.3487 versus zero baseline 0.2912; only 10 OOS origins across two folds, `LOW_POWER_NOT_PROVEN`, and input source/corporate-action adjustments not independently authenticated.
- Current deployed engine still has the known 21/60-session test-fold sample defect (hard-coded test_size=80 gives fewer than five test origins). No threshold was weakened and no production patch deployed.
- Portfolio-level costs/turnover/drawdown/risk-adjusted performance, verified sector/index benchmarks and macro/fundamental factor tests remain NOT TESTED. Statistical forecast skill is separate from trading economics.

## Source rights, freshness and deployments
- TejHQ data terms revision 2026-11-26: https://tejhq.dev/data-terms. TejHQ permits private personal research but does not hold an NSE/BSE exchange licence; raw-data redistribution is prohibited and exchange-level reuse rights remain unconfirmed. Dataset README: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md. No raw data was downloaded or persisted in this run.
- Current public TejHQ documentation reports last ingest 2026-12-18, published 2026-12-19 01:53 IST: https://tejhq.dev/docs. Direct `https://api.tejhq.dev/v1/status` retrieval was inaccessible via the available web route; the exact live `trading_date` and action feed are therefore NOT VERIFIED. The latest recorded trading date is 2026-12-18; no new trading date was established, so no trigger update was made. `data/shadow/trigger.txt` remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- Render research endpoint `srv-dcidcj7lot8c73adfa8g` remains LIVE on deploy `dep-dcidhitbedkc73ego4q0`, SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce`; forecast engine remains LIVE on deploy `dep-dce26ogn74is738pe56g`, exact pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No deploy was triggered. Both services still have public `0.0.0.0/0` ingress; security review remains open.

## Acceptance matrix
- Challenger implementation and deterministic CI: PASS (12 tests).
- Prospective workflow execution: PASS; 120 forecasts / 10 settlements / no fetch errors.
- Current branch ledger integrity: PASS as reported by branch-resident independent audit (350 events, zero errors); audit-run linkage to the 350-event snapshot NOT independently located in this run.
- Candidate predictive performance: NOT PROVEN (zero matured candidate forecasts; 48 comparisons untested).
- Existing historical superiority: NOT PROVEN; current exploratory results are adverse.
- Historical strict holdout collection: BLOCKED by the explicit rights flag; no bypass.
- TejHQ exact status/action feed: NOT VERIFIED; no new trigger.
- 21/60 deployed validation fold adequacy: BLOCKED by existing engine defect.
- Sector/index/macro/fundamental and portfolio economics: NOT TESTED.
- 126/252 prospective outcomes: NOT MATURED / NOT PROVEN.
- External human review: NOT PERFORMED. Independent computational audit is not external certification.
- Production: no model deployment or merge; NO_TRADE.

## Next actions
1. Reconcile and attach the generating run/hash for the 350-event independent audit snapshot; preserve the 290-event artifact as an earlier snapshot.
2. Locate and repair the three-barrier final aggregator output wiring, then run exact-head CI only after the patch.
3. Keep historical data collection skipped until source rights are already approved; do not request credentials/authorization or override the flag.
4. Continue prospective shadow capture and wait for candidate outcomes to mature; retain 21/60/126/252 as NOT PROVEN until sample/power gates pass.
5. Maintain the $0, PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED, no raw-data persistence/redistribution and NO_TRADE controls.
