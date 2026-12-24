# 2026-12-24 05:49 IST — hourly surveillance addendum

## Verified engineering milestone

- PR #180 head: `f896017cd07908c72d65212ac94428538fd7e341`; PR remains OPEN, DRAFT, UNMERGED.
- Three-barrier recovery workflow #51450468428 (workflow 437936760): SUCCESS. Jobs 158990341495, 158990907558, 158991349075 and final aggregator 158991895284 all completed successfully.
- Live production acceptance #51450468491 (workflow 453015564): SUCCESS; job 158996665440 completed successfully.
- IPO pre-listing route smoke #51450468489 (workflow 453014250): SUCCESS; job 158990412084 completed successfully.
- Isolated forecast service smoke #51450468333 (workflow 453011950): CANCELLED. No forecast-service acceptance claim.
- This verifies the PR-head SHA correction and successful main application read-only acceptance, not a merge or production change.

## Deployment identity

- Main application: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, Render deploy `dep-dckcbg56e07s73fj0r9g`, LIVE.
- Forecast engine: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, Render deploy `dep-dce26ogn74is738pe56g`, LIVE.
- Research endpoint: `1205f3dc69629eb9095812a8f9da2e5f853024ce`, Render deploy `dep-dcidhitbedkc73ego4q0`, LIVE.
- No secrets or environment values inspected.

## Shadow and source status

- Main branch `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Recorded completion: 2026-12-20T20:18:54Z; latest trading date 2026-12-18.
- Ledger audit in latest_run: VALID; 350 events, 120 forecasts, 220 gate audits, 10 settlements; no new events appended in that recorded run.
- Model code hash: `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`.
- Forecast engine pinned to `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- TejHQ status URL checked via web open on 2026-12-24 05:49 IST; endpoint remained inaccessible to the lookup. Current source date therefore unverified; no trigger update and no settlement.
- TejHQ terms last updated 2026-11-26: https://tejhq.dev/data-terms. API docs checked 2026-12-24: https://tejhq.dev/docs. Personal research only; exchange rights independently unconfirmed. No free API key requested.

## Workflow activation and historical proof

- On main, `.github/workflows/model-shadow-validation.yml` blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c` still lists only the research branch under push branches.
- On main, `.github/workflows/model-proof-historical-tournament.yml` blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4` still lists only the research branch under push branches.
- PR #170 head `67012dc59d8abbbf64ce32714352b40afc6fcb54` is OPEN, DRAFT, UNMERGED. Its two-line main activation change is not on main.
- No new historical tournament artifact or scenario matrix was produced in this run.

## Acceptance

- PR-head recovery CI: PASS.
- PR-head live application acceptance: PASS.
- IPO route smoke: PASS.
- Forecast-service smoke: CANCELLED / NOT TESTED.
- Shadow ledger structural integrity (last recorded audit): PASS.
- Prospective directional accuracy: NOT TESTED; zero matured candidate outcomes in the last recorded scorecard.
- Historical top-50 tournament, monthly scenario matrix, Jan–Jun to July strict forward test, date-cluster bootstrap, Holm correction, calibration, full portfolio economics: NOT TESTED.
- API horizon 21/60 test-fold minimum-size defect remains open; do not relax sample criteria.
- 126/252-session outcomes: NOT PROVEN.
- External human review: NOT PERFORMED. Computational audit is not human certification.

## Safety and next action

All work remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. $0 spend; no restricted/chargeable access; no raw market bars persisted; no authorization requests; no merge/deployment; no live execution; all decisions NO_TRADE.

Next: obtain explicit approval before merging PR #180 or PR #170. Then run/verify the isolated forecast smoke separately and, after workflow activation is approved, run the historical tournament at an exact dataset revision with raw files removed before artifact publication. Do not infer source freshness from an inaccessible status endpoint.
