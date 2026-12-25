# MarketIntel MODEL-PROOF surveillance — 2026-12-25 14:40 IST

## Verified repository and CI state
- Default branch `main` HEAD: `a9646ee71dd2e990f917c11f3842b53e745fce79`.
- PR #155 is merged at merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; its exact head was `68a65bb20c65750968db17ce7167c6ce9492a539`.
- PR #168 remains OPEN, non-draft, mergeable, head `0630a3101e4b8b81dce247b73151c3a74489079c`, base SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Its 2026-12-21 recovery run `50744915825` has three barrier jobs and final consolidation all SUCCESS. Release gate `50744915957`, forecast smoke `50744915834`, IPO smoke `50744915864`, and production acceptance `50744915840` are SUCCESS. Jobs endpoint confirms all four recovery jobs, including consolidation, completed successfully. Artifact endpoint exposed only Barrier 3 artifact `17413378162`, SHA-256 `9cf350a2b3641f53bde2c840ed9909c55d16f028fa527525cd408733bdd71856`; complete per-barrier diagnostic artifact coverage is not established. No merge performed.
- PR #170 remains OPEN/DRAFT, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base SHA `3b296f47702371f8615d521cd77b2107b45da7b2`. Recovery and forecast/IPO smoke runs succeeded; production acceptance run `50878844639` failed. Main workflow activation remains absent.
- PR #180 remains OPEN/DRAFT, head `f896017cd07908c72d65212ac94428538fd7e341`. Recovery run `51450468428` and production acceptance run `51450468491` succeeded; forecast smoke run `51450468333` was cancelled. No merge.
- PR #183 remains OPEN/DRAFT, head reported by PR metadata `cec02a13be88bad831991c0b2c2e7ba685c27596`. This surveillance branch update is documentation-only.

## Current main workflow and data evidence
- Main shadow workflow file `.github/workflows/model-shadow-validation.yml`, blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`, push branch filter still names only `research/model-proof-framework-2026-12-16`. Main is not activated by its push trigger.
- Main historical tournament workflow `.github/workflows/model-proof-historical-tournament.yml`, blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`, likewise has research-branch-only push filter. Both retain manual dispatch.
- `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed_at_utc `2026-12-20T20:18:54.038604+00:00`; latest_trading_date `2026-12-18`; 350 ledger events (120 forecasts, 220 gate audits, 10 settlements); zero new events; ledger audit VALID; pinned forecast engine `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; source rights label PERSONAL_USE_ONLY / exchange rights unconfirmed. This is carried-forward run evidence, not a fresh run.
- `data/shadow/challenger_scorecard.json`: predeclared family 48; matured candidate forecasts 0; all 48 entries `NOT_TESTED_NO_MATURED_CANDIDATE_FORECASTS`; directional accuracy, balanced accuracy, MCC, Brier and confidence intervals are null; bootstrap has zero date clusters and is NOT TESTED. No accuracy percentage can be honestly computed.
- Independent shadow audit script `scripts/independent_shadow_ledger_audit.py` blob SHA `afa57c54e2b1bd7ef6ad3e852b252494c311ee78` independently hashes ledger events and validates append-only relationships; it explicitly does not certify predictive accuracy and is not an external human review.
- Historical workflow run `50740896972` previously skipped collection because `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; artifact `17412341941` (816 bytes; SHA-256 `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`) is a rights-gate record, not a scorecard.

## Render and public-source checks
- Render main application remains LIVE on `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, deploy `dep-dckcbg56e07s73fj0r9g`.
- Forecast engine remains LIVE on exact pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Research endpoint remains LIVE on `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.
- TejHQ API status URL was retried via public web retrieval and returned an inaccessible/internal error. No source trading date or action-feed completeness was established; no trigger update or settlement was made.
- TejHQ API docs were freshly checked: keyless endpoints include OHLCV, snapshots, corporate actions and status; adjusted-price endpoint requires a free API key. The user has deferred additional authorization/credentials, so do not obtain or use that key. The HF historical dataset is described as available through the end of the month before last, but any use remains personal research only and not product-cleared. Terms last updated 2026-11-26; TejHQ states it has no NSE/BSE exchange licence and the MIT licence covers code, not market data.
- 25 December is a Christmas exchange holiday; no opening-gap scoring is applicable today.

## Acceptance disposition
- PASS: PR #168 exact-head CI evidence as listed above; current Render deployment identities; recorded historical shadow ledger integrity.
- BLOCKED: main-branch workflow activation; fresh shadow ingestion because no newer source date is verified; historical tournament collection under unchanged rights gate.
- NOT TESTED: historical tournament metrics and independent metric recomputation; monthly forward scenario matrix; sector/index strata lacking verified labels; opening-gap scoring today.
- NOT PROVEN: prospective directional accuracy (0 matured eligible candidate forecasts); 126/252-session maturity.
- NOT PERFORMED: external independent human review.
- Residual engine defect remains: deployed API max horizon 60 sessions and hard-coded test_size=80 yields fewer than five test origins for 21/60-session validation; do not weaken sample criteria.
- Next action: review/reconcile PR #168, #170 and #180 against current main without merging; preserve rights gate; only trigger a shadow run when a newer TejHQ trading_date is verified; maintain immutable forecasts and report accuracy only from matured eligible outcomes.
- Safety: no raw bars/parquet persisted or redistributed; no credentials or authorization requested; no rights flag changed; no spending, merge, deployment, DB mutation, live trading, broker order or IPO application. Every decision NO_TRADE. All results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
