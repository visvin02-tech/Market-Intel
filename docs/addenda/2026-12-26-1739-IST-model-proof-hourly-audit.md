# MODEL-PROOF hourly audit — 2026-12-26 17:39 IST

## Scope and safety
Read-only inspection of GitHub repository/workflows, latest committed shadow metadata and challenger scorecard, recovery workflow jobs/artifacts, Render deployment metadata, and public TejHQ documentation. No workflow dispatch, source trigger, market-data download, PR merge, deployment, database mutation, credential/environment-value access, rights change, spending, or investment execution.

All research remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Every decision remains NO_TRADE.

## Exact evidence
- Repository: https://github.com/visvin02-tech/Market-Intel
- Recovery workflow: https://github.com/visvin02-tech/Market-Intel/actions/runs/51933837274
- Workflow run ID: 51933837274; head branch main; head SHA 22351e3cd8468981b1e3fdc9ea638ed74b913193.
- Job inspection: three barrier jobs concluded success; final status aggregator concluded failure. This is wrapper/job status, not evidence that underlying tests passed.
- Barrier 3 artifact ID 17906757267; GitHub artifact digest SHA-256 97989b6b8cb307b9edab8eecb6a790f2c84898b3fa42ea2c1b8962fb8aec109b. Artifact was not downloaded/recomputed in this run; digest is the GitHub-reported artifact digest.
- PR #155 remains historically merged at merge commit 731d98fdc8abfc8931c1b5adb33c666826143126; merge authorization trail remains unresolved.
- PR #171 “Fix stale production release SHA test” is OPEN and DRAFT. Its description proposes validating event-aware workflow SHA expression. Exact head SHA was not available from the search response; do not claim exact-head CI acceptance.
- PR #170 “Enable model-proof shadow and historical workflows on main” is OPEN and DRAFT.
- Main shadow workflow blob SHA: c6b884c724d925b1f1fd7d61c485e54c66908e1c. Push filter includes only research/model-proof-framework-2026-12-16; workflow_dispatch is present.
- Main historical workflow blob SHA: 21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4. Push filter includes only research/model-proof-framework-2026-12-16; workflow_dispatch is present.
- Latest shadow metadata blob SHA: aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e. Recorded completion time 2026-12-20T20:18:54.038604Z; latest trading date 2026-12-18; forecast engine commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; 350 events (120 forecasts, 220 gate audits, 10 settlements), zero structural errors in stored audit, zero new events, raw_market_data_persisted=false. This is stale committed metadata, not a fresh run.
- Challenger scorecard blob SHA: 579bdfa624cecb070b95f1cb8b6fd1e4b2af4263. Status NOT_PROVEN_NO_MATURED_CANDIDATE_FORECASTS; predeclared family 48; matured candidate forecasts 0; unique forecast origins 0; all accuracy/calibration metrics unavailable; bootstrap NOT TESTED; trading_authorized=false. Many entries show 10 candidate probability abstentions per comparison. No directional accuracy percentage is measurable.
- Render service: srv-dcai65p7lnhs73bkr7ng; current live deployment dep-dce26ogn74is738pe56g; exact commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636; status live; free plan; region Singapore. No deploy initiated.
- TejHQ status endpoint https://api.tejhq.dev/v1/status remains inaccessible through the web retrieval route; no new trading date or corporate-action absence inferred.
- TejHQ docs https://tejhq.dev/docs (observed current page) distinguish keyless OHLCV/snapshot/actions from adjusted-price endpoints that require a free API key. No key was requested or used. Public parquet history is described as ending at the month before last.
- TejHQ terms https://tejhq.dev/data-terms, last updated 2026-11-26: personal research/backtesting/paper testing allowed; raw data redistribution prohibited; TejHQ has no NSE/BSE/NSE Indices licence; exchange terms apply independently. The Hugging Face dataset README repeats that MIT applies to pipeline code, not data: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md.
- No exact dataset revision was resolved and no historical tournament was run. The historical workflow_dispatch exists in YAML but no supported dispatch action is exposed by the connected GitHub tool in this run.

## Root-cause interpretation
- Recovery run #51933837274: three barrier job conclusions are SUCCESS because wrapper jobs complete and publish diagnostics; their validation outputs can still be false when the test command fails. Final aggregator failure is therefore consistent with the fail-closed design. Do not change aggregator semantics to equate job success with test success.
- PR #171 is the proposed isolated correction for the stale SHA assertion. It remains draft; no merge or deployment is authorized.
- Workflow branch-trigger gap is confirmed in both main workflow YAML files: push filters omit main. Manual dispatch exists but was not invoked.

## Acceptance matrix
- PASS: exact Render deployed commit and service status read from connected Render account.
- PASS: repository workflow definitions, latest_run metadata, scorecard and stored audit metadata retrieved.
- PASS: TejHQ terms and public API documentation rechecked.
- FAIL: recovery workflow final acceptance aggregator; underlying validation outputs remain false.
- BLOCKED: fresh TejHQ trading-date/action status; new shadow run/settlement; historical workflow dispatch; PR #155 merge-authorization trail; main push-trigger repair.
- NOT TESTED: fresh independent ledger recomputation, historical tournament, monthly walk-forward scenario matrix, regime/sector/event-stratified analysis, opening-gap test, portfolio economics, fresh bootstrap and Holm inference.
- NOT PROVEN: predictive superiority; 126/252-session maturity.
- External human review: NOT PERFORMED. Computational audit scripts are not external human certification.

## Next action and residual risk
1. Inspect PR #171 exact head and CI; retain strict failure outputs and require all tests to pass before any merge consideration.
2. Keep PR #170 unmerged until exact-head CI and a safe workflow trigger test pass.
3. Recheck TejHQ status/action data next run; trigger at most once only if a newer source trading date is verified.
4. Run historical tournament only through supported dispatch and exact dataset revision, after confirming the existing personal-research gate. Keep raw data ephemeral and delete before artifact upload.
5. Do not claim scenario coverage or predictive accuracy where the scorecard has zero matured candidate origins.
6. Preserve long-horizon BLOCKED/NOT PROVEN and all NO_TRADE restrictions.
