# MarketIntel completion addendum — 2026-12-13 05:10 UTC

This is an append-only programme update to `docs/COMPLETION_PROGRAMME_LOGBOOK.md`.

## 1. Production release state
- Main Render service deployment `dep-dcf2cenf3r2c73fg7il0` is LIVE at app commit `4857ec635d0357cb12da1de866cc3fcdb609fd87`.
- The prior deployment `dep-dce26pl9fdbs73en8gm0` at `fb276c4018d0255b4832cfcfb3952f47953a3927` is deactivated.
- Render application logs after the release show application startup complete and repeated `GET /api/health` HTTP 200 responses. `GET /api/risk-plan/health` HTTP 200 is also visible.
- GitHub three-barrier recovery runs #147 and #151 completed all three barriers successfully on the equivalent historical/research branch changes.
- GitHub production route smoke #3 passed on the historical-intelligence commit, but it did not cover the historical route family. A production smoke extension was merged in PR #34 to check historical health, stored-decision fail-closed behavior, readiness, database status and unauthenticated write rejection.
- A live run of the extended production smoke is not yet evidenced; the available GitHub connector did not expose a manual workflow-dispatch action, and the public app endpoint could not be fetched through the web inspection channel. Do not mark full route acceptance as closed until the expanded smoke result is captured.
- Current application code is live at the latest application-code commit. Subsequent main commits in this period were logbook/workflow changes, not application logic.

## 2. Security and persistence
- Main and forecast services still have broad `0.0.0.0/0` network allowlists. No change was made because narrowing without confirmed caller paths risks locking out legitimate clients. Review remains open.
- Direct Render environment-key inspection still does not show `DATABASE_URL` on either service; linked environment groups are not included in that list.
- Existing Render PostgreSQL remains available in Singapore, Free plan, expiry 2027-01-01, zero public tables, no HA/pool/replicas. It is not accepted as durable same-region production storage.
- Neon Free is the best exact-region candidate identified: Oregon `aws-us-west-2`, $0/no-card, PostgreSQL, 1 GB, 100 CU-hours/month, 5 GB egress/month, 6-hour restore history and one manual snapshot; compute scales to zero after five idle minutes and scheduled backups are not included.
- Neon connection has been suggested but is not confirmed connected. No Neon project was created. The app's durable DB connection and DB-backed runtime logbook remain blocked on that connection.
- The programme logbook, source code and validation addenda are now version-controlled in GitHub. This is durable source-control history, not a substitute for runtime database audit persistence.

## 3. Free-only model pipeline changes
- PR #31 was merged; it added the completion logbook, validation addendum, free database comparison and research workflow.
- PR #33 was merged; it fixed the public-source research workflow trigger.
- PR #34 was merged; it extended the production smoke workflow.
- The research scripts were hardened on the research branch and consolidated in PR #36:
  - Removed the hosted TimeGPT API path and its secret reference.
  - Removed TimesFM 3.0 pretrained weights due their non-commercial/non-production license.
  - Removed unofficial Yahoo hourly data fallback; HAR-RV stays blocked until an authorised open intraday source is verified.
  - Frozen stock universe selection on 2024 median volume instead of selecting 2026 raw-price winners.
  - Suppressed macro factor groups when no macro series are actually present.
  - Labelled historical-prevalence probabilities separately from model-generated classifier probabilities.
- Equivalent research code passed three-barrier recovery runs #147 and #151. These are repository validation checks, not a completed full model tournament.
- Public-source tournament run #21 was cancelled during dependency installation before compilation, data collection or advanced model execution. No new full model artifact is available from that attempt.
- PR #36 is open for the free-only data and model scripts; it is not yet merged or accepted. The earlier PR #30 and #32 are stale duplicates of this code line and should be closed after PR #36 is accepted.

## 4. Forecasting / historical evidence update
- Existing 2024-01-01 to 2026-11-11 artifact contains 1,521,671 NSE EOD rows, 3,151 symbols, 95,808 Nifty index rows, 5,938 corporate-action records and 11,374 legacy financial-results records.
- The 2026 fixed-universe diagnostic using 2024 liquidity selection produced 746 five-session and 177 twenty-one-session test observations across 18 symbols. It showed no robust five-session advantage after even modest cost assumptions; twenty-one-session model results are too small and raw/unadjusted to promote.
- ZOMATO and GMRINFRA had no 2026 rows under those tickers in the selected sample; symbol mapping/delisting treatment remains unresolved.
- Macro feed returned no usable series; index parser had 54 failures; corporate-action publication timestamps were absent in the captured records; the FII/DII data was only a recent snapshot.
- No model has been promoted. MarketIntel remains RESEARCH ONLY / NO TRADE.

## 5. Open acceptance queue
1. Capture the expanded production smoke result and verify all historical routes against the live app SHA.
2. Confirm Neon connection and provision only the $0 Oregon Free project if available; configure secure secrets through the connected app, never in source code.
3. Implement migrations, append-only DB audit schema, encrypted independent backups and restore test; only then cut over from SQLite/old Singapore DB.
4. Run the corrected free-only tournament end-to-end and preserve a fresh artifact.
5. Extend history with independently verified public Parquet/official NSE data and resolve symbol/ISIN continuity, adjusted total returns and corporate actions.
6. Build a genuine point-in-time macro series; do not label empty macro feeds as available.
7. Run untouched holdout, cost-adjusted portfolio simulation, regime/stress and statistical significance tests.
8. Complete IPO, sector-to-company, pre-inflection, VOC, portfolio/risk and dashboard module-by-module acceptance.

**Disposition:** Deployment drift is closed and base application health is verified. Full production integrity, durable DB persistence, full historical validation and intelligence-module acceptance remain open. No purchases, paid platforms or trades were made.
