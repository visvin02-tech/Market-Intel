# MarketIntel MODEL-PROOF surveillance — 2026-12-22 02:49 IST

Scope: scheduled read-only repository, CI, Render and public-source inspection. No raw market data fetched or retained; no merge, deployment, secret/config change, rights bypass, spending or investment execution.

## GitHub
- PR #155: CLOSED/MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; research head `68a65bb20c65750968db17ce7167c6ce9492a539`.
- PR #170: OPEN, DRAFT, mergeable; head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base main SHA `3b296f47702371f8611c1b5adb33c666826143126`. Two files changed: historical tournament and prospective shadow workflows. No PR-specific status checks or workflow runs were returned for this exact head.
- Verified both workflow files on main still restrict push triggers to `research/model-proof-framework-2026-12-16`. The PR branch versions add `main`. Correction is real but unmerged; do not treat it as active.
- Latest related main workflow runs returned: IPO smoke 50878844542 PASS; recovery 50878844555 PASS; isolated forecast service smoke 50878844567 PASS; production acceptance 50878844639 FAIL. These are not PR #170 validation runs.
- Main shadow workflow file SHA: fetched from main during this run; its contents still omit main from push branch filter.
- Historical tournament workflow on main likewise omits main from push branch filter.

## Render
- `marketintel-forecast-engine`: service `srv-dcai65p7lnhs73bkr7ng`, live deploy `dep-dce26ogn74is738pe56g`, exact commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- `marketintel-v12-o4qc`: service `srv-dc7rcbvlk1mc73fk1j1g`, live deploy `dep-dckcbg56e07s73fj0r9g`, exact commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- `marketintel-research-endpoint`: service `srv-dcidcj7lot8c73adfa8g`, live deploy `dep-dcidhitbedkc73ego4q0`, exact commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Service details show free plans. No environment variable values were accessed. No deployment triggered.

## Shadow state
- Main `data/shadow/latest_run.json`: completed 2026-12-20 20:18:54 UTC; latest recorded trading date 2026-12-18; 120 forecasts, 220 gate audits, 10 settlements, 350 events; 10/10 symbols loaded; zero new events in that recorded run; raw market data not persisted; source rights label PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED; trading_authorized=false.
- Independent audit: PASS_LEDGER_INTEGRITY; zero errors and reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit does not certify predictive accuracy.
- TejHQ status endpoint retrieval attempted through web and direct download; both inaccessible in this run. Freshness and corporate-action feed remain BLOCKED. No trading date inferred, no trigger changed, no settlement added.

## Source rights
- TejHQ terms page retrieved 2026-12-22; revision shown is 2026-11-26. It states personal research/backtesting/private paper trading permitted, raw data publication/resale prohibited, MIT covers code but not data, and TejHQ has no NSE/BSE/NSE Indices licence or written exchange clarification. Exact URL: https://tejhq.dev/data-terms. Treat all derived output PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- No restricted/chargeable source accessed. No additional NSE authorization requested.

## Acceptance
- PASS: deployed forecast engine remains pinned to required SHA; shadow ledger structural integrity.
- BLOCKED: current TejHQ source trading date/action feed unavailable; historical full collection remains gated by unresolved exchange rights/source authorization.
- NOT TESTED: top-50 strict monthly scenario matrix; regime/event strata without verified labels/timestamps; full date-cluster bootstrap and Holm-confirmatory comparisons; full portfolio economics.
- NOT PROVEN: predictive superiority, full-cohort accuracy, and prospective 126/252-session outcomes not yet matured.
- External human review: NOT PERFORMED. Computational ledger audit is not human certification.
- Every decision remains NO_TRADE; $0 spend.

Next action: recheck source status next scheduled pass; verify PR #170 CI and only activate main triggers through an approved merge; preserve the pinned production forecast engine. Do not bypass source rights gates or deploy.
