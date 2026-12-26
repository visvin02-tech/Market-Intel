# MarketIntel MODEL-PROOF hourly audit — 2026-12-26 21:49 IST

## Scope and safety
- Personal research / paper-shadow only. `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`.
- $0 spend; no paid sources, credentials, additional NSE authorization, restricted data, raw-bar persistence, merge, deployment, or investment execution.
- Every decision remains `NO_TRADE`.
- No external human reviewer was engaged.

## Repository and deployment identity
- Main branch HEAD observed before this documentation append: `c3048158a204114dc43f75dea85451133b36463e`.
- PR #155: CLOSED / MERGED; original head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. The historical merge is noted; no merge was performed in this run.
- PR #170: OPEN / DRAFT; head `67012dc59d8abbbf64ce32714352b40afc6fcb54`.
- PR #171: OPEN / DRAFT; head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`.
- Render service `marketintel-forecast-engine`: deployment `dep-dce26ogn74is738pe56g`, status LIVE, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, Free plan. No secrets or environment values read; no service settings changed.
- Render service configuration shows the forecast engine is attached to branch `marketintel-forecast-engine-deploy`; deployed SHA remains the required pinned SHA.

## New operational findings
1. GitHub workflow run [51971693680](https://github.com/visvin02-tech/Market-Intel/actions/runs/51971693680), job 160687856083, concluded SUCCESS but its log shows source refresh was skipped because repository secret `MARKETINTEL_API_TOKEN` was missing. This was a successful no-op, not a successful source refresh. No token was requested or read.
2. GitHub workflow run [51973342237](https://github.com/visvin02-tech/Market-Intel/actions/runs/51973342237), job 160693030796, concluded SUCCESS and returned HTTP 200 from `https://marketintel-v12-o4qc.onrender.com`. The response identifies release commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, but this is the separate `marketintel-v12-o4qc` service, not the pinned `marketintel-forecast-engine`. It does not prove health or release identity for the forecast engine. The monitor also reports its API token missing. No credentials were read or requested.
3. Main branch versions of `.github/workflows/model-shadow-validation.yml` and `.github/workflows/model-proof-historical-tournament.yml` still have push filters restricted to `research/model-proof-framework-2026-12-16`; their workflow definitions include `workflow_dispatch`. PR #170 remains unmerged. No manual dispatch was performed.

## Shadow ledger and scorecard evidence
- `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Latest recorded run: `2026-12-20T20:18:54.038604Z`; latest source trading date `2026-12-18`; no new events appended; no new gate audits appended; 10/10 symbols loaded.
- Ledger: 350 events = 120 FORECAST + 220 GATE_AUDIT + 10 SETTLEMENT; embedded audit VALID, zero errors.
- `data/shadow/independent_audit.json` blob SHA: `8344710f20407a649c412d50df4c778adeada987`; audit reports PASS_LEDGER_INTEGRITY, zero input reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is a structural/hash audit only and explicitly does not certify predictive accuracy or external human review.
- `data/shadow/shadow_predictions.jsonl` blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 derived events; no raw market data persisted.
- `data/shadow/challenger_scorecard.json` blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; candidate forecasts with matured settlements = 0; unique prospective forecast origins = 0; 48 predeclared comparisons. Prospective directional accuracy remains NOT CALCULABLE (not 0%); bootstrap and confidence intervals NOT TESTED.

## Important newly surfaced historical candidate-validation diagnostics
The 350-event JSONL contains 180 GATE_AUDIT records, including per-symbol `candidate_validation_v3` walk-forward diagnostic summaries. The most recent snapshot for each symbol/horizon was timestamped 2026-12-20 12:22:55–12:23:02 UTC. These are historical/candidate fold diagnostics, not prospective matured settlements. Their declared provenance is `USER_SUPPLIED_NOT_INDEPENDENTLY_AUTHENTICATED`; the declared source is TejHQ personal research. Treat all as exploratory and not independently recomputed.

Unweighted mean of the ten per-symbol directional-accuracy percentages (NOT a pooled forecast accuracy):
| Horizon | Per-symbol OOS n | Mean per-symbol accuracy | Range | Positive Brier-skill symbols | Power |
|---|---:|---:|---:|---:|---|
| 1 session | 320 each | 49.72% | 45.00–52.81% | 0/10 | ELIGIBLE_FOR_INDEPENDENT_REVIEW flag; acceptance still FAIL_OR_INCONCLUSIVE |
| 5 sessions | 64 each | 51.25% | 40.63–62.50% | 1/10 | ELIGIBLE_FOR_INDEPENDENT_REVIEW flag; acceptance still FAIL_OR_INCONCLUSIVE |
| 21 sessions | 20 each | 45.00% | 30.00–70.00% | 1/10 | LOW_POWER_NOT_PROVEN |
| 60 sessions | 20 each | 47.50% | 35.00–60.00% | 2/10 | LOW_POWER_NOT_PROVEN |
| 126 sessions | 20 each | 52.00% | 25.00–70.00% | 4/10 | LOW_POWER_NOT_PROVEN |
| 252 sessions | 10 each for 9 symbols; 1 symbol has no usable metric | 40.00% across 9 available symbols | 10.00–60.00% | 3/9 | LOW_POWER_NOT_PROVEN |

- One 60-session AXISBANK candidate record carries `PASS_RESEARCH_BENCHMARKS`, but n=20 and LOW_POWER_NOT_PROVEN; this isolated diagnostic is not an overall model acceptance.
- Across the ten-symbol diagnostics, Brier skill is negative for most symbol/horizon combinations. The positive counts above are not significance tests.
- Per-symbol precision/recall, MCC, date-cluster bootstrap CIs, Holm-adjusted inference, paired full benchmark family and a confirmatory holdout are not present in this summary; do not infer them.
- Return MAE/RMSE are recorded per symbol but not pooled here; these are return-error metrics, not directional accuracy.
- No single headline accuracy or predictive-superiority claim is justified.

## Data source status and rights
- Public [TejHQ terms](https://tejhq.dev/data-terms), revision 2026-11-26, state personal research use is permitted, raw data redistribution is not, and TejHQ holds no NSE/BSE/NSE Indices licence; exchange-level rights remain independently unconfirmed.
- [TejHQ API documentation](https://tejhq.dev/docs) distinguishes keyless OHLCV/snapshot/actions/status from adjusted prices requiring a free key. No key requested or used.
- Direct status endpoint retrieval via web was unavailable on this run. No new source trading date, corporate-action absence, trigger, or settlement was inferred.
- The source-refresh workflow's skipped step means it did not refresh MarketIntel's source data in this run.

## Historical tournament, scenarios and opening checks
- No historical model-proof tournament run was found in the inspected recent Actions runs. Main-branch push filter remains research-only; no dispatch was performed.
- Scenario coverage register and monthly strict-forward tests: NOT TESTED.
- Broad-index and stock opening-gap validation: NOT TESTED (weekend); next session must use only pre-open frozen predictions and verified open/previous-close values.
- 126/252-session prospective maturity remains NOT PROVEN; no raw-price corporate-action settlement.

## Evidence URLs and run IDs
- Recovery workflow latest observed in Actions list: [51966221952](https://github.com/visvin02-tech/Market-Intel/actions/runs/51966221952), conclusion FAILURE; no unchanged rerun.
- Source refresh: [51971693680](https://github.com/visvin02-tech/Market-Intel/actions/runs/51971693680), conclusion SUCCESS but source step skipped.
- Post-test health monitor: [51973342237](https://github.com/visvin02-tech/Market-Intel/actions/runs/51973342237), conclusion SUCCESS but tested the separate v12 service.
- Main branch logbook before append: `docs/COMPLETION_PROGRAMME_LOGBOOK.md` blob SHA `08b7418286ce2445c733d0c6d90498eb4aa7dacd`.

## Acceptance status
- PASS: Render deployment identity; stored ledger structural audit (carried-forward); documentation append after commit verification.
- FAIL/BLOCKED: recovery CI; source refresh skipped due missing token; main workflow push filters not enabled for main; historical tournament not run.
- NOT TESTED: fresh independent recomputation of candidate metrics; scenario matrix; monthly forward tests; opening-gap metrics; paired portfolio economics.
- NOT PROVEN: prospective directional accuracy; historical predictive superiority; long-horizon outcomes; external human review.
- Next action: preserve the pinned deployment; use no credentials. If the no-key data/action feed is accessible on a later run, trigger only once for a genuinely newer trading date. Otherwise keep source-dependent validation BLOCKED. Continue only isolated, non-deploying CI diagnosis and publish the 28 Dec evidence matrix with all low-power and rights limitations.
- Residual risk: candidate validation source provenance is not independently authenticated; exchange reuse rights unconfirmed; sample sizes for 21–252 sessions are inadequate; current health monitor checks the wrong service; source refresh silently skips its data step while job status is success.
