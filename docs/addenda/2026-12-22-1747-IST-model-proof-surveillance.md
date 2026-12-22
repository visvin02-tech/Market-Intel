# MarketIntel MODEL-PROOF surveillance — 22 December 2026, 17:47 IST

## Verified state and evidence
- Main HEAD observed: `6747c7239804d49db4f4e39ba73d364c28e0eadc` (documentation-only surveillance commit).
- PR #155 is CLOSED/MERGED at merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. This confirms framework integration, not historical predictive acceptance.
- PR #170 remains OPEN/DRAFT at exact head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; PR #171 remains OPEN/DRAFT at exact head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Neither is merged. Main workflow blobs remain `.github/workflows/model-shadow-validation.yml` SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c` and `.github/workflows/model-proof-historical-tournament.yml` SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`; both push filters still name only the research branch. PR #170's main-branch activation change is not present on main.
- Render forecast-engine service `srv-dcai65p7lnhs73bkr7ng` remains LIVE at deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No environment or secret values were read.

## Fresh workflow diagnosis
- Main recovery run #1051 / ID `51031260937` at commit `6747c7239804d49db4f4e39ba73d364c28e0eadc` completed FAILURE. Barrier 1 job `157555597166`, barrier 2 job `157556088465`, and barrier 3 job `157556661370` all show job conclusion SUCCESS. Final consolidation job `157557275171` failed because it received `b1=false`, `b2=false`, `b3=false`.
- Exact log evidence: barrier 1 and 2 artifact upload steps report “No files were found with the provided path: barrier-results/”; barrier 3 uploaded diagnostics artifact ID `17536106114`, ZIP SHA-256 `8ecda94d28452ecd3d20ecd1ab5e56a66f32edf52d58073f2c6270c1e17a1b32`. Thus successful job conclusions are not propagating their intended pass artifacts/outputs to the final gate. The failure is an artifact/output handoff and consolidation defect, not evidence that all validation checks failed. Do not rerun unchanged; repair the workflow's output contract and persist explicit machine-readable result files from all three barriers before a bounded rerun.
- Run URL: https://github.com/visvin02-tech/Market-Intel/actions/runs/51031260937

## Shadow and data-rights state
- Main `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed `2026-12-20T20:18:54.038604Z`; latest source trading date `2026-12-18`; 10/10 symbols; 120 forecast events, 220 gate audits, 10 settlements, 350 total events; zero new events; raw market data persisted=false; trading_authorized=false; engine pin matches Render.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 350 events, zero errors, zero reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural/hash integrity only, not predictive accuracy or external human review.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared comparisons, zero matured candidate outcomes, zero eligible forecasts, 0% maturity coverage. Directional accuracy is null/N/A (not 0%); confidence intervals/date-cluster bootstrap are NOT TESTED. No predictive accuracy or skill claim.
- Direct keyless status check `https://api.tejhq.dev/v1/status` was attempted in this run and returned inaccessible/internal error. Therefore the source's current trading date and corporate-action feed are BLOCKED/NOT VERIFIED; no trigger update or settlement was made and no absence of corporate actions is inferred.
- Fresh source terms search confirms TejHQ terms revision 2026-11-26: private personal research/backtesting is permitted by TejHQ, raw-data redistribution is prohibited, and TejHQ says it has no NSE/BSE/NSE Indices licence. Exchange rights remain independently unconfirmed. Hugging Face README also distinguishes free public raw OHLCV from adjusted data that requires a free key; no key was requested or used. Sources: https://tejhq.dev/data-terms ; https://huggingface.co/datasets/tejhq/indian-markets ; https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md

## Acceptance register
- PASS: PR #155 merged; exact live forecast-engine commit pin verified; 350-event shadow ledger structural audit.
- FAIL: main recovery workflow final consolidation due missing barrier-1/2 result artifacts and false barrier outputs despite successful job conclusions.
- BLOCKED: main-branch automatic shadow/historical workflow activation pending PR #170 reconciliation; source trading-date/action freshness because status endpoint inaccessible; historical data collection remains behind the existing closed `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false` gate. Do not change that gate or use restricted/chargeable sources.
- NOT TESTED: top-50 per-symbol/month walk-forward scenario matrix including strict Jan–Jun to July, full paired baselines and accuracy metrics, date-cluster bootstrap/Holm confirmatory family, reliable event/sector/index strata, untouched confirmatory holdout, and full portfolio economics with turnover/fees/slippage/taxes/drawdown/risk-adjusted comparisons.
- NOT PROVEN: predictive superiority; 126/252-session prospective outcomes; any 100% acceptance claim. Existing deployed API test_size=80 fold-size defect for 21/60-session horizons remains open; do not lower sample minimums.
- External human review: NOT PERFORMED. Computational audits do not replace it.
- Constraints preserved: $0, personal research only / not product-cleared, no credentials or additional NSE authorization requested, no raw bars retained, no merge/deployment/DB/secret/security change, no live trade/broker order/IPO application. Every decision remains NO_TRADE.

## Next actions
1. Inspect and correct the three-barrier workflow's explicit output/artifact handoff; rerun only after the root cause is fixed.
2. Reconcile PR #170 against current main and require exact-head checks; no merge or deployment without explicit approval.
3. Retry keyless status/action freshness on the next hourly pass; trigger only once if a newer trading date is positively verified.
4. Preserve the rights gate and keep all incomplete historical, scenario, and long-horizon cells BLOCKED/NOT TESTED/NOT PROVEN.
