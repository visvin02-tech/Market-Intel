# MarketIntel MODEL-PROOF surveillance — 22 December 2026, 15:42 IST

## Repository and workflow state
- Main HEAD observed: `59aaf26416131dc44b341037c78ea54339303a8a`.
- PR #155 is CLOSED/MERGED; merged commit `731d98fdc8abfc8931c1b5adb33c666826143126`. Its research framework is present on main. This does not mean its full historical tournament ran or passed.
- PR #170 remains OPEN/DRAFT at head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; its two proposed changes add `main` to shadow and historical workflow push filters. The actual main workflow files still list only `research/model-proof-framework-2026-12-16`; therefore main pushes do not automatically trigger those workflows. No merge.
- PR #171 remains OPEN/DRAFT at head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Its recovery-test fix is not merged. Its last inspected production acceptance run #552 / ID `50962099184` failed because the live main app reported `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, while the PR smoke expected `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` for the bounded wait. The health endpoint returned HTTP 200; this was a release-identity mismatch, not a failed health response. No deployment or retry.
- Main-head recovery run #1049 / ID `51008079687` completed with overall FAILURE. Barrier jobs 1, 2 and 3 each completed SUCCESS. The final consolidation job received `b1=false`, `b2=false`, `b3=false` and failed. This establishes a status-output/consolidation defect or wiring mismatch; the exact producer/consumer expression still needs source inspection. It is not evidence that the three barrier jobs themselves failed. No unchanged rerun.
- Diagnostic artifact `marketintel-barrier-3-diagnostics-51008079687`: artifact ID `17525593311`, SHA-256 `07c803bcd9a0f69152ea8aab0cbc8ff506ceaa35fe383800ea5c022697649675`.

## Render and shadow evidence
- Forecast engine remains LIVE at deploy `dep-dce26ogn74is738pe56g`, exact deployed commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No secrets or environment values read.
- Main app remains LIVE at deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Main `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: source date 2026-12-18; completed 2026-12-20T20:18:54Z; 10/10 symbols; 120 forecasts, 220 gate audits, 10 settlements, 350 events; zero new events; raw market data persisted=false; exact deployed engine pin retained.
- Independent shadow audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY; 350 events; zero errors and zero input-reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural/hash integrity only, not predictive accuracy or external human certification.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared comparisons; zero matured candidate forecasts; zero eligible outcomes; maturity coverage 0%; directional and balanced accuracy N/A; date-cluster bootstrap and confidence intervals NOT TESTED. Do not convert N/A to 0% accuracy.
- Trigger file remains `initial-shadow-run-2026-12-16` (blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`). No new TejHQ trading date was verified, so no trigger update or shadow run was made.

## Data-rights and source freshness
- Fresh web retrieval of `https://api.tejhq.dev/v1/status` returned an inaccessible endpoint. Current trading date and action feed are BLOCKED/NOT VERIFIED; no absence of corporate actions is inferred.
- TejHQ terms page, revision 2026-11-26, says personal research/backtesting/paper use is permitted, raw-data redistribution is prohibited, and TejHQ has no NSE/BSE/NSE Indices licence. Exchange-level rights remain independently unconfirmed. HF dataset revision surfaced in public source screening: `8b41595`. Results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- No key, paid endpoint, restricted data, rights flag change or raw market-data download was used. Historical tournament remains blocked by its unchanged `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false` gate.

## Acceptance matrix
- PASS: PR #155 merged framework; exact deployed forecast-engine pin; shadow ledger structural/hash audit; three individual recovery barrier jobs.
- FAIL: recovery workflow final status consolidation (all barrier job statuses successful but all three consumed output flags false); PR #171 production acceptance release identity mismatch.
- BLOCKED: main push activation for shadow/historical workflows pending PR #170; current TejHQ status/action freshness; historical tournament data collection under the closed rights gate.
- NOT TESTED: frozen top-50 per-symbol/month/regime scenario matrix (including strict Jan–Jun -> July forward case), full untouched holdout inference, verified sector/index/event strata, full portfolio simulation with turnover/taxes/slippage and risk-adjusted metrics.
- NOT PROVEN: predictive superiority; candidate accuracy; prospective 126/252-session outcomes. The deployed API's 21/60-session fold-size defect remains unresolved.
- NOT PERFORMED: external independent human review.

## Next actions and residual risk
1. Inspect the recovery workflow's barrier output declarations and final job `needs.*.outputs` references; repair only the wiring, then run a bounded exact-main validation.
2. Reconcile PR #170 against current main and require exact-head CI before any merge consideration; no merge is authorized by this addendum.
3. Verify the current TejHQ status/action feed on the next run; trigger once only if a newer trading date is positively observed.
4. Keep the historical rights gate closed; do not collect restricted/chargeable data or use paid endpoints.
5. Preserve all long-horizon and scenario cells as NOT PROVEN/BLOCKED until the required evidence exists.

All operations remain $0, research/shadow only, no deployment or merge, no trades/orders/IPO applications; every decision remains NO_TRADE.
