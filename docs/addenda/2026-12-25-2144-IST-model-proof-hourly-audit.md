# MarketIntel MODEL-PROOF hourly audit — 2026-12-25 21:44 IST

**Scope:** repository/workflow/deploy inspection, shadow-ledger integrity, source-date check, rights-gate review and source screening.  
**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. All decisions NO_TRADE.

## Exact repository and deployment state

- Main HEAD: `3d960a2fe3284b85588dd672e09a82a8ff1cf503` (GitHub commit timestamp 2026-12-25T15:18:28Z).
- PR #155: CLOSED; exact head `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #171: OPEN / DRAFT; head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. No merge or deployment.
- Render forecast service `marketintel-forecast-engine`: live deploy `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; service is on the free plan. Exact deployed SHA confirmed from Render deploy metadata.
- Render main service `marketintel-v12-o4qc`: live deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`; service is on the free plan. No deploy was triggered.
- Render research endpoint is a separate free-plan service on branch `research/authenticated-continuous-ingestion-2026-12-18`, live commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`; it was not used for any new data collection.

## Shadow ledger and prospective maturity

- Ledger Git blob: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- Independent audit Git blob: `8344710f20407a649c412d50df4c778adeada987`; reports `PASS_LEDGER_INTEGRITY`, 0 errors, 0 input reconstruction mismatches, 10 settlements; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is ledger integrity only, not forecast accuracy certification.
- `latest_run.json` Git blob: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded trading date 2026-12-18; last successful run timestamp 2026-12-20T20:18:54.038604Z; no new events; 10 symbols; pinned engine SHA above; raw market data persisted=false.
- TejHQ status URL `https://api.tejhq.dev/v1/status` was retried via public web access and remained inaccessible. No new trading date or corporate-action state inferred; no trigger written. Current trigger blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`, content `initial-shadow-run-2026-12-16`.
- No new matured settlement evidence. Existing 1-session diagnostic remains 60.0% (6/10), PRELIMINARY / LOW POWER, one target-date cluster; all official gates abstained. No paired benchmark recomputation, ROC-AUC/calibration acceptance or date-cluster bootstrap was established in this run. Candidate scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263` still shows 0 matured candidate forecasts across 48 comparisons.

## Workflow diagnosis

- Main recovery workflow run `51805933367`: three barrier jobs all SUCCESS (`160159624277`, `160159938064`, `160160268132`); final aggregation job `160160537700` FAILED. Its log shows literal `b1=false`, `b2=false`, `b3=false` even though the three jobs succeeded. This is a reproducible output-propagation/aggregation defect; no unchanged rerun initiated.
- Source refresh workflow run `51810682330` completed SUCCESS, but its only refresh step `Refresh configured market/news adapters` was SKIPPED. It is not evidence of a fresh market-data ingest.
- Historical workflow definition blob `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`; historical script blob `9302be0ba8fb26d45ad549f5ba8ed64c86391da7`. The workflow's tournament job fetches the TejHQ Hugging Face dataset and the script downloads price/action/universe parquet. The inspected workflow and script header/initialization contain personal-research and unconfirmed-exchange-rights disclaimers but no explicit machine-enforced exchange-rights approval gate was found in the inspected implementation. Therefore **do not dispatch or run the historical tournament** until a fail-closed rights gate is added and tested without changing rights flags or seeking authorization. This is a data-governance engineering blocker, not permission to bypass it. No raw data downloaded.
- The historical workflow still imports `model_proof.py` for shared calculations; the independent audit script is separate, but this alone does not prove all scorecard calculations are independently implemented. External human review remains NOT_PERFORMED.

## Public-source screening

- RBI's April 2026 Handbook of RBI's Bulletin explains that DBIE holds reusable-format time series, with mixed frequencies and revisions; RBI's Oct 8, 2026 Weekly Statistical Supplement handbook describes underlying series and weekly publication context. Sources: https://rbi.org.in/SCRIPTs/PublicationsView.aspx?id=24094 and https://rbi.org.in/scripts/PublicationsView.aspx?Id=24095 .
- RBI public documentation establishes availability and frequency context, but this check did not verify a dataset-specific reuse licence, exact release timestamps for individual series, or an executable machine-readable vintage API. Therefore RBI DBIE is a **candidate macro source only — NOT CLEARED / NOT INGESTED**. It cannot replace Indian equity OHLC data or validate stock forecasts.
- No new market price/index dataset was admitted. SEC EDGAR remains US filings only, not Indian price data.

## Acceptance matrix

| Gate | Status | Evidence / blocker |
|---|---|---|
| PR / main / Render SHA inspection | PASS | SHAs above; no deployment |
| Shadow ledger integrity | PASS | 350 events; independent hash audit |
| New trading-date trigger | BLOCKED | TejHQ status endpoint inaccessible; latest recorded date remains 18 Dec |
| Short-horizon accuracy | PRELIMINARY / LOW POWER | 60.0% (6/10); one date cluster; official gates abstained |
| Paired benchmark skill | NOT TESTED | No paired baseline recomputation on same matured origins |
| Challenger acceptance | NOT PROVEN | 0 matured candidate outcomes / 48 comparisons |
| Historical tournament rights gate | BLOCKED | No explicit fail-closed rights approval found in inspected workflow/script; no dispatch |
| Scenario matrix | NOT TESTED / INCOMPLETE | No accepted rights-cleared PIT run |
| Opening-gap scoring | NOT TESTED | No verified opening/previous-close pair and no pre-open frozen forecast set |
| 21/60/126/252-session maturity | BLOCKED / NOT PROVEN | No verified new settlements |
| External human review | NOT PERFORMED | Computational audit is not human review |
| Trading/deployment | NO_TRADE | No live execution, merge or deployment |

## Next actions and residual risk

1. Add a fail-closed source-rights guard to the historical research workflow/script in a separate reviewed patch; default must block collection and artifact creation absent already-authorized rights evidence. Do not request credentials/authorization and do not flip flags.
2. Repair CI barrier output propagation on a separate branch; add a regression test that verifies outputs from completed barrier jobs are passed into the final aggregator. Keep PR #171 draft and do not merge.
3. Retry TejHQ status/action feed next scheduled check; trigger once only if a newer trading date is affirmatively verified.
4. Recompute matured one-session results and paired baselines only when exact frozen origins and complete action data are available.
5. Continue RBI dataset-specific licence and release-vintage review before any macro ingestion.
6. Produce final evidence pack and acceptance matrix on 28 Dec. Long horizons remain NOT PROVEN unless actual settlements mature.

**Conclusion:** ledger integrity remains PASS, but there is no new accuracy milestone. The key newly identified blocker is the absence of an explicit fail-closed rights-approval gate in the historical tournament path. No historical data collection was started. Overall MODEL-PROOF acceptance remains NOT PROVEN.
