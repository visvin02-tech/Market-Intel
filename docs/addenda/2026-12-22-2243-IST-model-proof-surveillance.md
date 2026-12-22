# MarketIntel model-proof surveillance — 2026-12-22 22:43 IST

**Scope:** read-only repository, workflow, deployment and public-source verification. No raw market data fetched or persisted; no merge, deployment, secret/config change, rights bypass, spend, trade or investment execution.

## Repository and pull requests

- Repository: https://github.com/visvin02-tech/Market-Intel; default branch `main`.
- PR #155 is **MERGED** (correcting earlier stale log entries). Merge commit: `731d98fdc8abfc8931c1b5adb33c666826143126`; source head `68a65bb20c65750968db17ce7167c6ce9492a539`. The model-proof framework is on main.
- Current main HEAD observed: `7704164d37084cde2238ea3dc0a9b69e99a8b0bd` (docs-only logbook update at the time of this check).
- PR #170 remains OPEN / DRAFT, exact head `67012dc59d8abbbf64ce32714352b40afc6fcb54`. It adds `main` to the push branch filters for both model-shadow-validation and model-proof-historical-tournament workflows. The actual workflow files on main still list only `research/model-proof-framework-2026-12-16`; thus main-branch trigger activation remains BLOCKED pending review/approval of PR #170.
- PR #170 CI run `50878844542`: IPO route smoke PASS; `50878844555`: recovery barriers PASS; `50878844567`: isolated forecast smoke PASS; `50878844639`: live read-only acceptance FAIL. Retrieved failure log shows the test expected app release commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while the live main app correctly reported `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` for the current deployment. This is a stale expected-SHA assertion, not evidence that the endpoint is down. Do not rerun unchanged; PR needs its expected SHA aligned to the intended immutable target and a fresh exact-commit test.
- Main-branch recovery workflow run `51106471917`: all three recovery barrier jobs succeeded (IDs `157815102577`, `157815773932`, `157816270943`), but final consolidation job `157816832202` failed because it read `b1=false`, `b2=false`, `b3=false` despite the successful barrier jobs. Root cause is workflow result/outputs propagation into the consolidation job; this is a workflow wiring defect. Do not retry unchanged. Fix the output dependency/condition and test the aggregator against all three successful barrier results.
- Workflow source blobs on main: shadow workflow `c6b884c724d925b1f1fd7d61c485e54c66908e1c`; historical tournament workflow `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`. Both still have research-branch-only push filters.

## Render deployed identities

- Forecast engine service latest live deployment: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deployment `dep-dce26ogn74is738pe56g`; status live). This remains the exact forecast-engine pin used by the research workflows.
- Main application service latest live deployment: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` (deployment `dep-dckcbg56e07s73fj0r9g`; status live). No deployment was initiated.

## Shadow ledger and scorecard

- `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; latest recorded source date remains `2026-12-18`; 10/10 requested symbols; 350 events (120 frozen forecasts, 220 gate audits, 10 settlement events); raw-market-data-persisted=false; trading_authorized=false; engine pin exact.
- `data/shadow/independent_audit.json` blob SHA: `8344710f20407a649c412d50df4c778adeada987`; PASS_LEDGER_INTEGRITY, 350 events, zero integrity errors and zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This verifies ledger structure only, not predictive accuracy.
- `data/shadow/challenger_scorecard.json` blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`; 48 predeclared comparisons, 0 matured candidate forecasts, 0 eligible outcomes, 0% maturity coverage. Directional accuracy, balanced accuracy, MCC, Brier, confidence intervals and bootstrap for matured prospective candidates remain N/A / NOT TESTED. No prospective accuracy percentage can honestly be reported yet.
- Historical candidate diagnostic percentages previously recorded remain preliminary and low-power: 1-session 52.81% (169/320), 5-session 62.50% (40/64), 21-session 50.00% (10/20), 60-session 60.00% (12/20), 126-session 50.00% (10/20), 252-session 10.00% (1/10). These are not prospective settled outcomes or confirmatory evidence; several horizons are below n=30. No date-cluster bootstrap/Holm inference is present; return regression skill is negative at 1/5/21/252 sessions. Predictive superiority remains NOT PROVEN.
- Current API validation defect remains: deployed max horizon 60; hard-coded test_size=80 leaves insufficient test origins for 21/60 validation. Do not relax sample requirements.

## Data source and rights

- TejHQ data terms were rechecked: revision updated 2026-11-26. Personal private research/backtesting/paper shadow permitted by TejHQ terms, but TejHQ explicitly has no NSE/BSE/NSE Indices licence; exchange-level reuse rights remain independently unconfirmed. Raw data must not be redistributed and this work remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Sources: https://tejhq.dev/data-terms and https://huggingface.co/datasets/tejhq/indian-markets.
- Attempt to open `https://api.tejhq.dev/v1/status` through the available web fetch returned an inaccessible-endpoint error. No current trading_date or corporate-action feed was verified. Latest recorded date remains 18 Dec; no trigger was changed and no forecast/settlement was generated. This is BLOCKED, not evidence that no newer data or corporate action exists.
- No paid endpoint/key, restricted dataset, or new authorization was used.

## Acceptance and next actions

- PASS: PR #155 framework merged; deployed forecast-engine identity observed; shadow ledger structural audit.
- FAIL: recovery workflow final consolidation despite three successful barriers; PR #170 live acceptance check due stale expected application SHA.
- BLOCKED: main-branch automatic activation of shadow/historical workflows pending PR #170 review/approval; TejHQ source status/action freshness unavailable.
- NOT TESTED: frozen top-50 monthly scenario matrix, strict Jan–Jun→July forward test, symbol-by-horizon-month-regime coverage register, untouched confirmatory holdout, date-cluster bootstrap/Holm family, full constrained portfolio economics, sector/index/news/earnings strata lacking verified data.
- NOT PROVEN: predictive superiority; prospective 1/5/21/60/126/252-session accuracy; 126/252-session maturity by deadline.
- External human review: NOT PERFORMED. Independent computational audit is not human certification.
- Every decision remains NO_TRADE. No merge/deploy or live execution performed.

Next: fix recovery result propagation; update PR #170 expected SHA and rerun only after code correction; obtain source status through the supported endpoint in a later run and trigger only if its trading_date is demonstrably newer; retain all rights gates and exact deployed engine pin.