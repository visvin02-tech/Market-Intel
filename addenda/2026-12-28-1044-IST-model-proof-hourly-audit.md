# MarketIntel model-proof hourly audit — 2026-12-28 10:44 IST

## Scope and safety
Read-only verification of repository, Actions, Render deployments, shadow artifacts and public source terms. No merge, deploy, raw market-data download, credential access, paid service, authorization request or investment execution. All decisions remain NO_TRADE. Results are PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Repository and deployment identity
- PR #155: MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; research head `68a65bb20c65750968db17ce7167c6ce9492a539`.
- Main HEAD observed: `68f2f3c3303a2ec32341d277da959deb2f1f5e60`.
- Render forecast engine LIVE: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Render main app LIVE: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, deploy `dep-dckcbg56e07s73fj0r9g`.
- No deployment was made.

## Recovery test
- Workflow run [52222538278](https://github.com/visvin02-tech/Market-Intel/actions/runs/52222538278), created 2026-12-28 04:13:34 UTC.
- Three recovery barriers all completed their diagnostic jobs but final aggregate failed. Full suite: 221 passed, 1 failed; compile, imports and API route checks passed.
- Failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. Stale expected PR SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` conflicts with live main SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Diagnostic artifact: [18019988823](https://github.com/visvin02-tech/Market-Intel/actions/runs/52222538278/artifacts/18019988823); ZIP SHA-256 `20061044a9e29ee31e7a1266670791135c7d98fda11df340f4f14e3d8160dc1c`.
- This is a deterministic fixture mismatch; it is not a predictive-performance result. No unchanged rerun and no fixture mutation.

## Prospective shadow and predictive accuracy
- `data/shadow/latest_run.json`: latest source trading date 2026-12-18; run completed 2026-12-20T20:18:54.038604Z; 10/10 symbols; 120 forecasts, 220 gate audits, 10 settlements, 350 events; zero new events on that run; raw data persistence false.
- Recorded ledger audit status VALID. `data/shadow/independent_audit.json`: PASS_LEDGER_INTEGRITY, 350 events, 120 forecasts, 220 gate audits, 10 settlements, zero errors, zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is an integrity audit, not an accuracy certification.
- Candidate scorecard: matured eligible forecasts 0; directional accuracy N/A (0/0); maturity coverage 0%; confidence intervals and bootstrap not testable. Do not interpret as 0% accuracy.
- Historical 252-session diagnostic remains adverse/low-power: 10 OOS forecasts; accuracy 10%, balanced accuracy 10%, Brier 0.379142 vs baseline 0.278839, ROC-AUC 0.04; return MAE 0.348667 vs zero baseline 0.291201; strategy diagnostic -80.2% compounded vs buy-and-hold -27.9% on same origins. Input source/corporate-action adjustments not independently authenticated. FAIL_OR_INCONCLUSIVE / LOW_POWER_NOT_PROVEN; not prospective maturity or a trade signal.
- 126/252 prospective outcomes NOT PROVEN; official deployed engine does not support these horizons.

## Historical, scenario and opening checks
- Historical strict holdout remains BLOCKED by source-rights gate; no rights-cleared full tournament scorecard is available.
- Scenario/month/regime matrix, sector/index verified tests and full constrained portfolio economics remain NOT TESTED.
- Opening-gap scoring NOT TESTED: no verified frozen pre-open forecasts and verified opening/previous-close pairs were available. No price or gap inferred.
- Deployed API 21/60-session fold adequacy defect remains open; test_size=80 yields insufficient test origins under the acceptance minimum. Do not lower sample thresholds.
- External human review NOT PERFORMED.

## Public source check
- TejHQ data terms page checked 2026-12-28; terms updated 2026-11-26. It permits personal research/backtesting but says TejHQ has no NSE/BSE/NSE Indices licence and cannot grant exchange rights; raw data redistribution is not permitted. Exchange reuse rights remain unconfirmed. [Terms](https://tejhq.dev/data-terms).
- Direct status endpoint lookup `https://api.tejhq.dev/v1/status` was inaccessible in this run. Source trading date and corporate-action freshness therefore remain BLOCKED/UNKNOWN. No trigger file update and no shadow dispatch; do not infer no corporate actions from endpoint failure.
- Public API docs confirm keyless status, OHLCV, snapshot and actions, while adjusted data requires a free key; no key/authorization was requested. [API docs](https://tejhq.dev/docs).

## Acceptance matrix
- PASS: PR #155 merged; deployed SHAs verified; bounded compile/import/API checks; recorded shadow-ledger structural audit.
- FAIL: recovery acceptance (221 passed / 1 failed stale SHA fixture); deployed 21/60 fold adequacy defect.
- BLOCKED: historical strict holdout rights; TejHQ source-date/action freshness and new shadow trigger.
- NOT TESTED: opening-gap accuracy; scenario matrix; verified sector/index evaluation; independent historical metric recomputation; full portfolio simulation; external human review.
- NOT PROVEN: prospective candidate accuracy (0 matured eligible); predictive superiority; 126/252 maturity; 100% accuracy.
- Overall: PARTIAL / NOT ACCEPTED. No accuracy headline is justified.

## Next action and residual risk
Fix stale SHA fixture only through a reviewed isolated change and exact-head CI; retry status/action endpoint and dispatch only on verified newer source date; preserve rights gates and minimum sample criteria. Residual risks: stale source/ledger, no matured candidate denominator, strict historical rights block, scenario coverage gaps, 21/60 fold defect, no human review. $0 spend; no deployment, merge, secrets, DB, security or trading changes.
