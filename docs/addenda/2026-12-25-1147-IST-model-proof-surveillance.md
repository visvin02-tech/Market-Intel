# MarketIntel model-proof surveillance — 2026-12-25 11:47 IST

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Research/shadow only. All decisions NO_TRADE.

## Fresh repository and PR checks
- Repository: https://github.com/visvin02-tech/Market-Intel
- Fresh default-branch commit lookup resolved main to `a9646ee71dd2e990f917c11f3842b53e745fce79` (commit time 2026-12-24 23:17:08Z).
- Research branch `research/model-proof-framework-2026-12-16` still exists.
- PR #170 head commit `67012dc59d8abbbf64ce32714352b40afc6fcb54` remains the proposed workflow activation commit. Fresh PR review lookup returned no submitted reviews. The shadow workflow patch adds `main` to its push branch filter; main's current workflow file still contains only the research branch. The historical workflow main file also still contains only the research branch. No PR merge or workflow dispatch was performed.
- The shadow and historical workflow definitions have no hourly schedule. The current activation change is therefore push-path scoped, not a guaranteed hourly run.
- Main-branch workflow definitions:
  - shadow blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`
  - historical tournament blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`
- Latest workflow run retrieved for the known main commit `f834fd84f9e7be5102a77592696b3ca965598fa2` remains recovery run `51676745726`, concluded failure. This is not a model-proof tournament run. No unchanged rerun was initiated.

## Live Render deployment identity
- Forecast engine: latest listed deploy `dep-dce26ogn74is738pe56g`, status LIVE, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app: latest listed deploy `dep-dckcbg56e07s73fj0r9g`, status LIVE, exact commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Both are unchanged from prior recorded deploy identities. No deployment, environment read, secret change, migration or security change was performed.

## Shadow ledger and accuracy
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: source/latest trading date 2026-12-18; 350 events (120 forecasts, 220 gate audits, 10 settlements); zero new events; previous ledger audit VALID; deployed forecast engine commit matches the pinned SHA.
- `data/shadow/independent_audit.json` blob SHA `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 0 errors, 0 input reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is an integrity audit, not accuracy certification or external human review.
- `data/shadow/challenger_scorecard.json` blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared combinations, zero matured eligible candidate forecasts, zero date clusters. Directional accuracy, balanced accuracy, Brier and confidence intervals are null / NOT TESTED. Maturity coverage is 0%. No valid headline accuracy percentage can be computed.
- The ledger contains 126/252-session diagnostic forecasts, but these are not deployed API outputs and their prospective outcomes remain BLOCKED / NOT PROVEN.
- The stored gate records continue to show abstentions/input rejections for several 21/60-session cases. Do not weaken the minimum sample criteria to convert these into passes.
- No fresh ledger replay was run because the existing derived ledger/audit evidence was fetched but the raw ledger is not being copied into persistent artifacts. No new settlement or forecast was appended.

## Source freshness and rights
- Rechecked current TejHQ [API documentation](https://tejhq.dev/docs), [data terms](https://tejhq.dev/data-terms) and [dataset README](https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md).
- Documentation confirms keyless OHLCV, snapshots, corporate actions and status; adjusted prices require a free API key; paid endpoints are excluded. Dataset README says public parquet history is only through the end of the month before last. TejHQ has no NSE/BSE exchange licence; MIT covers code, not market data. Exchange-level reuse rights remain unconfirmed.
- Direct public status endpoint lookup `https://api.tejhq.dev/v1/status` failed again through web retrieval. A separate runtime network attempt failed DNS resolution. Source `trading_date` is therefore UNVERIFIED. No new date inferred, no trigger update and no shadow dispatch.
- No key, credentials, additional NSE authorization, restricted data or paid endpoint was requested or used.

## Opening and historical validation
- Current source did not provide a verified open/previous-close snapshot or a new pre-open frozen forecast set. Opening-gap accuracy is BLOCKED / NOT TESTED; no price or gap direction inferred.
- Historical tournament workflow remains defined but no new model-proof run or evidence artifact was retrieved in this cycle. Historical validation, scenario matrix, strict Jan–Jun to July forward test, date-cluster bootstrap, Holm inference and independent historical scorecard recomputation remain NOT TESTED / NOT PROVEN.
- Known deployed API defect remains: hard-coded test_size=80 yields fewer than five test origins for 21/60-session validation folds. A separate research patch is needed; do not deploy it without approval.

## Acceptance disposition
- PASS: current Render deployment identities inspected; existing ledger-integrity evidence and hashes verified from repository records; data-rights documentation rechecked.
- BLOCKED: source trading date unavailable; PR #170 not merged/reviewed; model-proof workflow activation on main not yet effective.
- NOT TESTED: fresh prospective run, fresh settlement, historical tournament, scenario matrix, opening-gap scoring and independent historical recomputation.
- NOT PROVEN: predictive accuracy, calibration, benchmark skill and trading economics. External human review NOT PERFORMED.
- Next action: continue read-only surveillance; only trigger after a genuinely newer TejHQ trading date is verifiable; only run historical validation under the existing personal-research boundary; preserve all unresolved maturity and power states.
- Safety: $0 spend; no merge/deploy, no workflow dispatch, no credential/authorization request, no rights bypass, no raw data persistence/redistribution, no live execution. Every decision NO_TRADE.
