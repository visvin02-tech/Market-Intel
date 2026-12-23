# MarketIntel MODEL-PROOF surveillance — 23 December 2026, 09:47 IST

## Current repository and PR state
- Main HEAD at this inspection: `9045669639651ba00955864506bac72449fa8d23` (latest commit message: docs: add 08:45 IST model-proof surveillance).
- PR #168 OPEN, not merged, exact head `0630a3101e4b8b81dce247b73151c3a74489079c`, base main `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`; previous exact-head checks succeeded, but the correction is not in main.
- PR #169 OPEN, not merged, exact head `c1f21d02fd418462641a87742cfa098a622ba0e9`, base forecast-engine branch `c3996aaa2f3e4e586370525f525a7081d82f80c3`. Earlier CI passed; chronological Platt calibration remains unmerged/undeployed and is not proof of directional skill.
- PR #170 OPEN/DRAFT, exact head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; PR #171 OPEN/DRAFT, exact head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Neither is merged.
- Current main versions of `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml` still list only `research/model-proof-framework-2026-12-16` in push branches. Main activation remains BLOCKED pending approved PR #170 integration.

## New recovery run diagnosis
- Main recovery workflow run #51236043774, run ID `51236043774`, head SHA `9045669639651ba00955864506bac72449fa8d23`: final conclusion FAILURE.
- All three barrier jobs completed SUCCESS: job IDs `158260755574`, `158261101698`, `158261611246`. Their barrier summary steps nevertheless wrote `passed=false`; the final consolidation job ID `158262032208` consumed `b1=false`, `b2=false`, `b3=false` and failed.
- The final log proves a mismatch between successful job conclusions and the boolean outputs passed to consolidation. Exact inner-step condition producing each false value still requires inspecting the recovery workflow source and the corresponding primary/retry step outputs; do not yet attribute this solely to PR #168 or declare the root cause fixed.
- Diagnostic artifact: `marketintel-barrier-3-diagnostics-51236043774`, artifact ID `17623250000`, SHA-256 `abd54b0b331e0529ee4715a4ae041e4838680714805dd25b449051bf80f512e7`. Barrier job logs show the summary condition evaluated with a failure value despite the overall barrier job succeeding. No unchanged rerun was started.
- Run URL: https://github.com/visvin02-tech/Market-Intel/actions/runs/51236043774

## Prospective shadow ledger and scorecard
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed `2026-12-20T20:18:54.038604Z`; latest source trading date `2026-12-18`; 10/10 symbols; 0 new events; 0 gate audits appended; exact deployed engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; raw market data persisted=false.
- Ledger: 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 settlements; prior structural audit VALID, zero errors. Structural integrity is not accuracy certification.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 0 matured candidate forecasts; 48 predeclared comparisons; 0 unique matured origins; all directional-accuracy percentages null, confidence intervals and date-cluster bootstrap NOT TESTED, 0% maturity coverage. The 126/252 horizon results are NOT PROVEN. Candidate scorecard explicitly requires a predeclared development-only power plan and a fresh confirmatory holdout.
- Ledger records include diagnostic candidate validations whose provenance is marked `USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED`; do not present those metrics as authenticated historical proof. For example, the 252-session diagnostic is 1/10 directional (10%, preliminary/low power), Brier 0.3791 vs 0.2788 baseline, ROC-AUC 0.04, return R² -0.4179; it is a warning signal, not a validated estimate of expected performance.

## Historical tournament / scenario coverage
- Historical collection remains gated by the existing data-rights/authorization control. Do not flip or bypass it. No complete historical tournament or fresh independent recomputation was run in this surveillance pass.
- Required top-50 symbol × horizon × month × regime matrix, Jan–Jun→Jul strict forward test, Jan–Mar→Apr and expanding month tests, per-symbol results, paired benchmarks, bootstrap/Holm, and full cost-aware portfolio simulation remain NOT TESTED/BLOCKED.
- Current deployed API remains pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; its 21/60-session test-size defect remains recorded and thresholds must not be weakened.

## Data rights and source freshness
- Fresh web search confirms TejHQ terms revision 2026-11-26. TejHQ states it has no NSE/BSE/NSE Indices licence; its MIT licence covers code, not exchange data; personal research/backtesting/paper trading is allowed under TejHQ's terms, while exchange terms independently apply; raw data redistribution is prohibited. Source: https://tejhq.dev/data-terms
- TejHQ states free Hugging Face data runs through the end of the month before last; latest-close bulk parquet is Retail/Pro paid tier. No paid endpoint or plan was used. Source: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md and https://tejhq.dev/blog/bulk-parquet-downloads (2026-12-18).
- Direct open of https://api.tejhq.dev/v1/status failed in this run. A third-party status listing reports healthy testing on 2026-12-22, but that is not the source's trading_date and cannot trigger a run. Latest repository date remains 2026-12-18; no new trigger, settlement or inference about corporate-action absence.
- All results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Render deployments
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: latest deploy LIVE at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: latest deploy LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, deploy `dep-dckcbg56e07s73fj0r9g`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: service config inspected, free plan, auto-deploy on, branch `research/authenticated-continuous-ingestion-2026-12-18`; deploy commit not freshly established in this pass. No secrets/environment values read and no deploy triggered.

## Acceptance matrix
- PASS: PR #168 previous exact-head CI; PR #169 previous calibration CI; live forecast-engine and main-app deployment identities; prior ledger structural audit.
- FAIL: main recovery consolidation in run #51236043774, because barrier output booleans are false despite all three barrier jobs concluding success.
- BLOCKED: main push activation of shadow/historical workflows; historical data tournament under existing rights gate; fresh source date/action-feed verification.
- NOT TESTED: full top-50 scenario matrix; untouched confirmatory holdout; fresh independent scorecard recomputation; date-cluster bootstrap/Holm family; full portfolio economics; research-endpoint deploy SHA.
- NOT PROVEN: predictive superiority; prospective long-horizon outcomes; external human review remains NOT PERFORMED.
- Every action remains research/shadow only, $0, no production merge/deploy, no live execution, NO_TRADE.

## Next actions
1. Inspect the actual recovery workflow YAML and exact primary/retry step logs/outputs; repair only the incorrect output propagation, then run a bounded exact-head check.
2. Obtain approved integration of PR #168/#170/#171 only after exact-head checks and required review; no automatic merge.
3. Keep the existing TejHQ rights gate closed; do not fetch chargeable bulk data or use third-party status as a trigger.
4. Resume one shadow run only after source status provides a strictly newer trading_date than latest_run.json and complete action data is available.
5. Keep every unexpired horizon and all underpowered comparisons NOT PROVEN; do not manufacture accuracy percentages where eligible settled outcomes are zero.
