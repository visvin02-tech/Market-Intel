# MarketIntel model-proof surveillance — 2026-12-28 19:43 IST

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Research/shadow only. Every decision remains NO_TRADE. Spend: $0.

## Repository and deployment identity
- Repository: https://github.com/visvin02-tech/Market-Intel
- Main HEAD at inspection: `e4d65c32492c79bd1f9c8e637c63c7c2d5167d8e`.
- Research branch `research/model-proof-framework-2026-12-16` exists; resolved branch head: `3beb34a3f48d3d7a56c6074643cba7d8cff4fa94` (2026-12-25 documentation commit). This is distinct from deployed forecast code.
- PR #155 metadata could not be freshly retrieved through the connected GitHub actions exposed in this run; no claim about current PR state is made. No merge or deployment was performed.
- Render forecast engine: service `srv-dcai65p7lnhs73bkr7ng`, latest deploy `dep-dce26ogn74is738pe56g`, LIVE, exact SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, finished 2026-12-11T16:24:32.126518Z.
- Render main app: service `srv-dc7rcbvlk1mc73fk1j1g`, latest deploy `dep-dckcbg56e07s73fj0r9g`, LIVE, exact SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, finished 2026-12-21T06:23:50.362998Z. Both service configurations remain free plan; no environment values or secrets were read.

## Workflow evidence
- Main HEAD run [52283398701](https://github.com/visvin02-tech/Market-Intel/actions/runs/52283398701), workflow ID `437936760`, completed FAILURE at 2026-12-28 11:18 UTC.
- All three diagnostic barriers completed, but each emitted `passed=false`; final aggregation failed. Jobs: `161688882197`, `161689368552`, `161689831206`, final `161690328047`.
- Each full test path reports **221 passed, 1 failed**. The sole failure is `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`: expected SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` does not match latest live main-app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. This is a stale expected-deployment-SHA contract, not a model-accuracy test. No fixture was weakened and no unchanged rerun was started.
- Diagnostic artifact `18044908379`, `marketintel-barrier-3-diagnostics-52283398701`, SHA-256 `02f37dfd6e93b5e8af38f85a548efa06971c2ba35452de08637223e8908da58c`. Raw workflow logs show all three barriers failed the same assertion. No raw market data was included in this artifact.
- Exact-head workflow lookup for research branch SHA `3beb34a3f48d3d7a56c6074643cba7d8cff4fa94` returned no push-triggered workflow runs. This does not establish scheduled execution.

## Prospective shadow and accuracy
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded source trading date 2026-12-18; last completion 2026-12-20T20:18:54.038604Z; 350 events = 120 forecasts, 220 gate audits, 10 settlements; no new events. Deployed engine SHA matches the pinned SHA.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: recorded PASS_LEDGER_INTEGRITY, 0 errors, 0 reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is a stored integrity result, not a fresh replay, predictive-accuracy certification or external human review.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared combinations; 0 matured candidate forecasts; 0 eligible calls; 0 date clusters; maturity coverage 0%. Directional accuracy is N/A (0/0), not 0%. Balanced accuracy, Brier, confidence intervals and benchmark skill are NOT TESTED because there are no matured eligible outcomes.
- 126/252-session prospective outcomes remain NOT MATURED / NOT PROVEN. The 126/252 horizons are diagnostic extensions, not deployed API outputs. Official engine rejections/abstentions remain visible; no sample thresholds were relaxed.

## Source freshness, opening checks and rights
- Direct status endpoint `https://api.tejhq.dev/v1/status` was attempted via public retrieval and returned inaccessible/error. Current source trading date and corporate-action feed therefore remain UNKNOWN/BLOCKED; no newer date was verified, trigger file was not changed and no workflow was dispatched.
- Rechecked [TejHQ API docs](https://tejhq.dev/docs), [data terms](https://tejhq.dev/data-terms) and [dataset README](https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md). Terms last updated 2026-11-26. Public docs identify keyless EOD OHLCV/snapshots/actions/status, while adjusted prices and other enhanced routes have separate key/tier requirements. Data terms restrict the dataset/API to personal use; TejHQ states it has no exchange licence. Exchange-level reuse rights remain independently unconfirmed. No key, credential, additional NSE authorization or paid/restricted route was requested or used.
- No verified current open/previous-close snapshot or fresh pre-open frozen prediction was available. Opening-gap accuracy is BLOCKED / NOT TESTED; no price or gap direction inferred. No 2% stock-gap screen or index opening result is claimed.
- Historical holdout, strict month-by-month scenario matrix, sector/news/index strata, date-cluster bootstrap/Holm confirmatory inference and full portfolio economics remain BLOCKED / NOT TESTED as detailed in the existing evidence pack. The existing strict historical workflow gate was not bypassed.
- Known deployed API defect remains: hard-coded `test_size=80` leaves fewer than five test origins for 21/60-session folds. Do not weaken minimum sample criteria; a separate research patch is required and is not deployed.

## Acceptance disposition
- PASS: live deployment identities inspected; existing derived ledger-integrity evidence and hash read; workflow failure root cause diagnosed; source terms rechecked.
- FAIL: recovery workflow final acceptance (221 passed / 1 stale-SHA failure across each barrier).
- BLOCKED: TejHQ source date/action feed; historical rights-gated holdout; any new shadow settlement.
- NOT TESTED: fresh ledger replay, opening-gap scoring, complete scenario matrix, independent historical recomputation, complete portfolio simulation.
- NOT PROVEN: prospective directional accuracy, calibration, benchmark superiority, 126/252 maturity and any 100% accuracy claim.
- External human review: NOT PERFORMED. Independent computational integrity audit is not human certification.
- Next action: correct the event-aware smoke test's expected live SHA contract on a separately reviewed research change, then rerun the bounded recovery suite; separately retry source status/action verification and only trigger shadow on a confirmed newer trading date. Keep all model gates fail-closed.
- Safety invariant: no spend, credentials/authorization request, restricted data, raw-bar persistence/redistribution, merge, deploy, secret/DB/security change or live execution. Every decision NO_TRADE.
