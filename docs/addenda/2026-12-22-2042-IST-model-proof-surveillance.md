# 2026-12-22 20:42 IST — scheduled MODEL-PROOF surveillance

## Repository and workflow state
- Fresh connected GitHub branch lookup: main HEAD `1904ec850b41b964af1e3c53468d1afba98ce319`; preceding parent `721f8066f117509f04a2a42487ea069b239b5ebf`.
- PR #155 remains CLOSED/MERGED at merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`. Its merge occurred 2026-12-21T06:22:17Z; this run did not initiate it.
- PR #170 remains OPEN/DRAFT at head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base main; its two workflow branch filters on main still list only `research/model-proof-framework-2026-12-16`. Main workflow blobs: shadow `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`.
- PR #171 remains OPEN/DRAFT at head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; no merge/deploy.
- PR #172 remains OPEN/DRAFT at head `44bda3cf5d7d0533526ae8bbe1f132e84410566c`; documentation-only, not merged.
- Current main push has recovery workflow run #1056, ID `51080096719`, conclusion FAILURE. Job logs were inspected. Barrier 1, 2 and 3 jobs concluded SUCCESS, but each writes `passed=false` because their full pytest suite still fails one common test. Final consolidation reads all three outputs as false and correctly fails. This is not a pure artifact-propagation defect.

## Exact latest recovery failure
- Run: https://github.com/visvin02-tech/Market-Intel/actions/runs/51080096719
- Barrier 1 job ID `157722665456`; Barrier 2 `157723459822`; Barrier 3 `157723958273`; final `157724689386`.
- All three barriers reproduce `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`.
- Observed: 221 passed, 1 failed. Assertion compares last deployed app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` against expression `github.event_name == 'pull_request' && '8cb3cd113dd94df99a8ac8cf12649f8c6135974d' || github.sha`. The assertion expects the live main app SHA literally inside a dynamic event-aware expression. This is the stale test contract already targeted by PR #171. No unchanged rerun was started.
- Barrier 1/2 artifacts are absent because the failing full-suite command prevents their result files from being written; barrier 3 diagnostics artifact ID `17554648941`, ZIP SHA-256 `1f8b150bbe514028456265d4b9cb8f0012717e149b43385305cdf33f3bc94a59`.
- Main recovery is therefore FAIL until the PR #171 fix is reviewed, tested and explicitly authorized for merge. Do not weaken the runtime SHA check.

## Render deployment verification
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: LIVE commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; deploy `dep-dce26ogn74is738pe56g`; Free plan.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: LIVE commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`; deploy `dep-dcidhitbedkc73ego4q0`; Free plan.
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`; deploy `dep-dckcbg56e07s73fj0r9g`; Free plan.
- No secrets or environment values inspected. No deploy triggered.

## Shadow and scorecard
- Latest `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; completed 2026-12-20T20:18:54Z; latest source trading date 2026-12-18; source TejHQ keyless EOD API; engine commit pinned correctly; 0 new events; 0 gate audits appended; 10/10 symbols loaded; raw market data persisted=false; trading_authorized=false.
- Ledger: 350 events = 120 forecasts + 220 gate audits + 10 settlements. Independent audit blob SHA `8344710f20407a649c412d50df4c778adeada987`; status PASS_LEDGER_INTEGRITY; 0 errors; 0 input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. Audit explicitly does not certify predictive accuracy and external human review is NOT_PERFORMED.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 comparisons; zero matured candidate settlements; zero eligible forecasts; directional accuracy and balanced accuracy null/N/A; maturity coverage 0%; date-cluster bootstrap NOT_TESTED; candidate acceptance NOT_PROVEN_NO_PREDECLARED_POWER_PLAN. This is not 0% accuracy.
- The ledger's 10 settlement events are not the same as matured candidate settlements; do not conflate them.

## Data rights and freshness
- Fresh web search rechecked TejHQ terms (updated 2026-11-26), current docs/homepage, and the 2026-12-18 bulk parquet announcement. Terms state personal research/backtesting/paper shadow is allowed; raw-data publication/redistribution prohibited; TejHQ has no NSE/BSE/NSE Indices licence and exchange-level terms independently apply. Free Hugging Face data ends at the month before last; latest-session bulk parquet is Retail/Pro and excluded under $0. Free key gives adjusted prices but must not be requested or provisioned in this run. Sources: https://tejhq.dev/data-terms ; https://tejhq.dev/docs ; https://tejhq.dev/blog/bulk-parquet-downloads ; https://huggingface.co/datasets/tejhq/indian-markets
- Direct GET https://api.tejhq.dev/v1/status was attempted through web open and was inaccessible (tool returned Internal Error). No newer source date or action feed confirmed. Trigger remains `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`; no trigger write.
- Historical tournament remains behind existing `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`. Do not change flag or bypass. Main workflow still push-filtered to research branch only; no historical run was identified for current main.
- The API keyless OHLCV endpoint is raw OHLCV; don't substitute it for adjusted total returns. Free key adjusted endpoint requires sign-in; no credentials requested or used.

## Acceptance matrix
- PASS: current deployed engine pin; three recovery barrier jobs themselves complete successfully; shadow ledger structural audit.
- FAIL: recovery barrier tests (221 passed/1 failed in each), final consolidation, production acceptance remains separately unpassed.
- BLOCKED: main workflow activation; historical tournament due existing rights gate; source date/action freshness due inaccessible status endpoint.
- NOT TESTED: frozen top-50 monthly scenario matrix; Jan–Jun to July strict forward test; regime/event/sector/index strata without verified labels/timestamps; untouched confirmatory holdout; full chronological portfolio simulation; date-cluster bootstrap on matured candidate outcomes.
- NOT PROVEN: predictive superiority; 126/252-session prospective outcomes.
- External human review: NOT PERFORMED. Independent scripts are computational audits only.
- All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; $0; no trades/orders/IPO applications; NO_TRADE.

## Next action
- Review PR #171's exact-head checks and merge only after explicit approval; do not merge automatically.
- Reconcile PR #170 against current main and verify exact-head CI; no merge without approval.
- Keep status/action freshness blocked until direct source evidence is available; trigger at most once for a positively verified new trading date.
- Preserve the deployed engine SHA and all source-rights gates. Continue research-only work; do not claim accuracy or superiority without matured, eligible, paired outcomes.
