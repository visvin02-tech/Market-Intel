# MarketIntel completion addendum — 2026-12-13 05:16 UTC

## New engineering evidence

### Three-barrier CI aggregation defect
- Recovery workflow run `49070385269` (run #163) completed Barrier 1, Barrier 2 and Barrier 3 successfully.
- The final-status job nevertheless failed because expressions such as `needs.barrier-1-primary.outputs.passed` were parsed incorrectly for hyphenated job IDs and returned `false`.
- Job logs confirm the three barrier outputs were false only in the final aggregation step; all three actual barrier jobs had conclusion `success`.
- PR #37 merged a workflow-only correction using bracket notation: `needs['barrier-1-primary'].outputs.passed` (and the corresponding Barrier 2/3 expressions).
- Next recovery run must confirm the final-status job now reports true. The earlier run #163 remains recorded as a workflow aggregation failure, not an application test failure.

### Free-only tournament compile failure and correction
- Public-source tournament run `49070385276` (run #33) successfully installed the free/open-source dependencies, including scikit-learn, statsmodels, ARCH, XGBoost, LightGBM, CatBoost, Chronos-3 and NeuralForecast.
- The compile step then failed on a literal escaped newline inserted in `scripts/marketintel_advanced_research.py` at the dataset-readiness manifest. Data collection and advanced model execution were skipped; no new artifact was produced.
- The syntax error was corrected in the final research branch and copied into clean-base PR #38. The updated file now contains a real line break before `not_promoted_to_production`.
- The same code line also removes TimeGPT API access, TimesFM 3.0 restricted weights and the Yahoo hourly fallback; both baseline and advanced stock universes are frozen on 2024 median volume.
- PR #38 is the clean-base release PR for the corrected scripts. A new compile and full tournament artifact are still required before merge.

## Automation updates
- Hourly MarketIntel surveillance prompt was replaced with the current free-only rules, exact production/data/database/forecast acceptance gates, append-only GitHub logbook requirement and no-trade rule.
- Morning and evening market brief automations now explicitly use public/open sources and genuinely free access only; paid APIs, subscriptions and paid provider access are prohibited.
- Existing schedules remain active; no duplicate automation was created.

## Current acceptance status
- Production deployment drift: CLOSED for application-code SHA `4857ec635d0357cb12da1de866cc3fcdb609fd87`; Render reports the deployment LIVE and logs show startup complete and base `/api/health` HTTP 200.
- Full production route acceptance: OPEN; expanded historical-route and unauthenticated-write smoke is merged in PR #34 but no completed live smoke result is captured yet.
- Durable DB/runtime audit persistence: BLOCKED pending a connected free Neon Oregon project or a verified already-owned same-region host. No paid resource has been activated.
- Market-data and historical validation: PARTIAL; prior 2024–2026 artifact is exploratory and incomplete. New full free-only tournament run still pending.
- Intelligence modules: NOT ACCEPTED end-to-end until source provenance, persistence, route tests and deterministic replay are evidenced.
- No trade, paid access, purchase, database cutover or destructive change was performed.
