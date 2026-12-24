# Hourly MODEL-PROOF surveillance — 2026-12-25 01:41 IST

## Scope and safety
Read-only inspection of repository evidence, GitHub pull requests/workflow definitions, Render deployment identities, TejHQ public documentation and current status endpoint retrieval. No workflow dispatch, trigger update, data download, merge, deployment, credential request, spending, rights change or investment execution. All decisions remain `NO_TRADE`. All TejHQ-derived results remain `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`.

## Repository and deployment identity
- Main SHA: `fe420924116d6aa2692cba30799981ba3cd0a0f2`.
- PR #155 remains merged historically; no new change to the deployed forecast engine.
- Render forecast engine live deploy: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Render main application live deploy: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, deploy `dep-dckcbg56e07s73fj0r9g`.
- Render research endpoint live deploy: `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.
- No secrets or environment values were read.

## Workflow activation and PR state
- `.github/workflows/model-shadow-validation.yml` blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; push branch filter still names only `research/model-proof-framework-2026-12-16`, with workflow_dispatch.
- `.github/workflows/model-proof-historical-tournament.yml` blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`; same research-only push branch filter, with workflow_dispatch.
- PR #170 (main workflow activation) is still OPEN/DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; not merged. Its proposed merge SHA field is not evidence of a merge. No workflow activation change has landed on main.
- PR #171 (production smoke SHA test) is OPEN/DRAFT, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; not merged.
- PR #182 is an open documentation-only PR, head `8fafada7f4d9f2a41a8737597b5744c170676c61`.
- No historical tournament result or fresh workflow run was established in this inspection.

## Shadow ledger and accuracy evidence
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded source trading date remains `2026-12-18`; completion `2026-12-20T20:18:54Z`; 350 events: 120 forecasts, 220 gate audits, 10 settlements; no new events in that recorded run.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`; PASS_LEDGER_INTEGRITY, zero event-hash errors and zero input-reconstruction mismatches. This audit checks ledger integrity only; it does not certify predictive accuracy. External human review NOT_PERFORMED.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; 48 combinations, zero matured candidate settlements/date clusters; directional accuracy and confidence intervals null. Challenger accuracy therefore remains NOT TESTED.
- The JSONL ledger contains a separate `candidate_validation_v3` diagnostic for AXISBANK at 252 sessions: two folds, 10 out-of-sample forecasts, 10% raw directional accuracy (1/10), balanced accuracy 10%, ROC-AUC 0.04, Brier 0.3791 versus baseline 0.2788 (Brier skill -0.3597), return MAE 0.3487 versus zero-baseline MAE 0.2912 (regression skill -0.3881), R² -0.4179. Its diagnostic long-only simulation reports -80.22% compounded strategy return versus -27.87% buy-and-hold on its same origins, three trades and -80.22% maximum drawdown.
- The 252-session result is explicitly LOW_POWER_NOT_PROVEN, based on only 10 OOS forecasts, a single symbol and source data not independently authenticated. It is a negative preliminary diagnostic, not a reliable cohort-level accuracy estimate, not the historical tournament, and not evidence of deployable performance. It must not be promoted as a definitive population estimate. It does, however, provide no support for a predictive edge and warrants retaining the NO_TRADE gate.

## TejHQ rights and freshness
- Current public TejHQ documentation says keyless endpoints include OHLCV, snapshot and corporate actions; adjusted prices require a free API key. No key was requested or used.
- Hugging Face history is stated to run through the end of the month before last; the free API key is required for adjusted endpoint access. Paid bulk/latest endpoints remain excluded.
- Terms revision shown on `https://tejhq.dev/data-terms` is 2026-11-26. TejHQ states it has no NSE/BSE/NSE Indices licence; its code MIT licence does not cover market data; raw data cannot be redistributed; personal-use derived analysis may be retained, subject to exchange terms.
- Direct `https://api.tejhq.dev/v1/status` retrieval failed in this run. Current source trading date and action-feed completeness are therefore unverified. No trigger update or settlement was performed; absence of a response is not evidence of no corporate action.
- Source documentation: `https://tejhq.dev/docs`; dataset README: `https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md?code=true`.

## Acceptance disposition
- Ledger integrity: PASS (structural only).
- Prospective challenger accuracy: NOT TESTED (zero matured eligible outcomes).
- Candidate 252-session diagnostic: PRELIMINARY / LOW POWER; 1/10 directional correct; FAIL/INCONCLUSIVE diagnostics; not a valid acceptance result.
- Historical tournament and top-50 month-by-month scenario matrix: NOT TESTED.
- Opening-gap accuracy: NOT TESTED; no verified current open/previous close and no matching pre-open frozen forecast evidence.
- 126/252 prospective maturity: BLOCKED/NOT PROVEN until outcomes mature.
- Portfolio economics: NOT ACCEPTED; candidate simulation is tiny, unauthenticated and incomplete for costs/constraints.
- External human review: NOT PERFORMED.
- Overall predictive acceptance: NOT PROVEN; all decisions NO_TRADE.

## Next action
Keep PR #170 and #171 unmerged pending their exact-head validation and explicit approval. Do not change the rights gate or use adjusted-price endpoints without the deferred authorization. Retry source status on the next scheduled check; only update the trigger once a verified newer trading date is established. Preserve the frozen ledger and all long-horizon maturity blocks.
