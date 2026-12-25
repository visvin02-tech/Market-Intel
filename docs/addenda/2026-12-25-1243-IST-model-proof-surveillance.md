# MarketIntel MODEL-PROOF surveillance — 2026-12-25 12:43 IST

**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. **Decision:** NO_TRADE.
**Scope:** Read-only GitHub/Render verification, public source-rights screening and append-only documentation. No raw market bars downloaded or persisted; no merge, deployment, secret/config change, rights bypass, spend or investment execution.

## Repository and pull requests

- Main HEAD: `a9646ee71dd2e990f917c11f3842b53e745fce79` (confirmed from GitHub branch API).
- PR #155 is MERGED. Its exact recorded head is `68a65bb20c65750968db17ce7167c6ce9492a539`; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #168 is OPEN, non-draft, head `0630a3101e4b8b81dce247b73151c3a74489079c`, base SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Its PR-head recovery run `50744915825`, forecast smoke `50744915834`, IPO smoke `50744915864`, production acceptance `50744915840`, and release gate `50744915957` completed SUCCESS. The release-gate job itself succeeded. Reviews list is empty. This is historical exact-head evidence from 21 Dec, not fresh validation against today's main HEAD.
- PR #170 is OPEN / DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base SHA `3b296f47702371f8615d521cd77b2107b45da7b2` (behind current main). Its recovery run `50878844555` passed all three barriers and final consolidation. Its production acceptance run `50878844639` failed: expected old SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while live health returned HTTP 200 and release SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. The workflow waited 5 minutes for an exact obsolete SHA.
- PR #180 remains OPEN / DRAFT, head `f896017cd07908c72d65212ac94428538fd7e341`, base `b474c81c533ee3ff9cbb84ad2e57ff66f454f35b`; no submitted reviews.
- PR #183 remains OPEN / DRAFT, head `c1ba7ff59a9ef917bc89f27c21cf9b0d872c0664`, based on `a9646ee71dd2e990f917c11f3842b53e745fce79`; documentation-only.
- No PR was merged or changed in this run.

## CI diagnosis

- Main recovery run `51684913713` on main HEAD `a9646ee...` failed at final consolidation. Job conclusions for all three barrier jobs are SUCCESS, but the final step log printed `b1=false`, `b2=false`, `b3=false`. Root cause is the old main workflow reading `steps.*.outcome` from continue-on-error steps; failed step outcome remains failure even when continue-on-error makes its conclusion success.
- PR #168 changes these checks to `steps.*.conclusion`. Exact-head PR #168 recovery and release-gate evidence passed. It has not been merged and is based on an older main SHA, so it is a candidate correction, not a main-branch fix.
- PR #170 exact-head recovery passes, but its production smoke still uses the obsolete SHA expectation. Its base is stale. Rebase/revalidation and conflict/overlap review are required before any approval.
- No unchanged failed workflow was rerun.

## Render deployment identity

- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deployment `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: LIVE deployment `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (required pinned engine).
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: LIVE deployment `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No deploy was triggered. No environment values or secrets were read.

## Shadow ledger and scorecard

- Main `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed `2026-12-20T20:18:54Z`; latest trading date `2026-12-18`; 350 events = 120 forecasts + 220 gate audits + 10 settlements; no new events in that run; 10/10 symbols; raw market data persisted=false; source rights status `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`.
- Independent ledger audit blob SHA `8344710f20407a649c412d50df4c778adeada987`: `PASS_LEDGER_INTEGRITY`, zero errors, zero reconstruction mismatches, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`; explicitly `NOT_CERTIFIED_BY_THIS_AUDIT` for predictive accuracy and external human review `NOT_PERFORMED`.
- Challenger scorecard blob SHA `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 48 predeclared comparisons; matured candidate forecasts 0; eligible forecasts 0; directional accuracy and balanced accuracy null; bootstrap NOT_TESTED_NO_MATURED_FORECASTS; Holm adjusted p fields are not inferential evidence without observations. Accuracy percentage: NOT CALCULABLE, denominator 0; maturity coverage 0%.
- No forecasts were rewritten and no settlement was appended.

## Historical tournament and scenario coverage

- Historical workflow run `50740896972` on research head `68a65bb20c65750968db17ce7167c6ce9492a539`: 9 bounded tests passed. Rights gate recorded `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; external collection and strict 2025–2026 holdout were SKIPPED. Artifact `17412341941` (816 bytes), SHA-256 `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`. It is a rights-gate record, not a scorecard.
- Main branch workflow files still target only the research branch for push activation. PR #170 adds main, but is unmerged and its base is stale.
- Frozen top-50 chronological tournament, untouched confirmatory holdout, monthly expanding windows (including Jan–Jun -> July), per-symbol/regime scenario matrix, paired benchmarks, calibration, date-cluster bootstrap, Holm family inference and portfolio economics remain NOT TESTED / BLOCKED.
- Sector/index tests remain NOT TESTED unless verified sector labels and official index data become available. Corporate-action windows remain excluded without verified adjusted total returns.
- Current deployed API's max horizon remains 60 sessions; hard-coded test_size=80 yields fewer than five origins for 21/60-session folds. This is an engine validation defect; do not weaken sample requirements. 126/252-session diagnostics are not deployed API outputs.

## Source rights and freshness

- TejHQ data terms page revision dated 2026-11-26: https://tejhq.dev/data-terms . Terms state personal-use permission, raw-data redistribution prohibition, TejHQ has no NSE/BSE/NSE Indices licence, and exchange rights remain independently applicable.
- TejHQ API docs (checked 2026-12-25): https://tejhq.dev/docs . Keyless OHLCV/snapshot/actions/status are documented; adjusted prices and symbol history require a free key; paid tiers are excluded.
- Hugging Face dataset: https://huggingface.co/datasets/tejhq/indian-markets . Public index surfaced commit prefix `af561f8` as a recent main revision, but this is not an exact 40-character revision and was not used as a pinned dataset revision. Public dataset coverage trails by more than a month. No raw parquet was downloaded.
- Direct status request https://api.tejhq.dev/v1/status was inaccessible on this run. Source `trading_date` and action-feed completeness are therefore BLOCKED; do not infer a newer date or absence of actions. `data/shadow/trigger.txt` was not changed (main blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`).
- No Aswin data, Yahoo automated scraping, restricted/chargeable endpoints or free-key authorization flow was used.

## Opening check and acceptance

- 25 Dec 2026 is an NSE/BSE Christmas holiday; no opening-gap sample is applicable today. Next regular session is 28 Dec 2026. No opening price or gap was inferred.
- Structural ledger audit: PASS.
- PR #168 exact-head historical CI: PASS, but stale base / not merged.
- Main recovery: FAIL (aggregator outcome semantics).
- PR #170 production smoke: FAIL (obsolete expected SHA).
- Historical collection: BLOCKED by rights flag; no historical accuracy percentage.
- Prospective directional accuracy: NOT CALCULABLE (0 matured eligible forecasts).
- Long horizons 126/252: BLOCKED / NOT PROVEN.
- External human review: NOT PERFORMED.
- Overall: CONTINUE MODEL-PROOF / NO_TRADE; not complete.

## Next actions and residual risk

1. Review PR #168's `conclusion` correction and ancestry check against current main, with exact-head tests; do not merge without explicit approval.
2. Rebase/review PR #170 and resolve its stale production smoke assumption; keep all fail-closed production route checks.
3. Keep the rights gate unchanged. Historical adjusted-return tournament cannot run until the already-deferred rights condition changes through a separately authorized process; do not request it.
4. On 28 Dec, use only pre-open frozen predictions and verified opening/previous-close inputs for the opening-gap diagnostic. Report missing forecasts and abstentions.
5. Keep 126/252 outcomes BLOCKED if not matured; external human review remains NOT PERFORMED.

**Safety:** $0 spend; no authorization request; no restricted data; no merge/deployment; no raw data persisted; no live trade, broker order or IPO application.
