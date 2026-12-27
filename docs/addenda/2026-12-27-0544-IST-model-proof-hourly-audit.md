# MarketIntel model-proof hourly audit — 2026-12-27 05:44 IST

**Scope:** private research/shadow only. **Decision:** NO_TRADE. **Data classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. **Spend:** $0.

## Repository and pull requests

- Repository: `visvin02-tech/Market-Intel`; default branch `main`.
- Main HEAD observed: `366573bde0bd5bca977fa251d0c0b5569166695f` (commit time 2026-12-26T23:19:50Z). Branch is unprotected according to the current GitHub branch response; no changes made.
- PR #155 is CLOSED/MERGED; merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; head `68a65bb20c65750968db17ce7167c6ce9492a539`.
- PR #170 remains OPEN and DRAFT; head `67012dc59d8abbbf64ce32714352b40afc6fcb54`, base `main` at PR metadata `3b296f47702371f8615d521cd77b2107b45da7b2`. Its proposed workflow YAML adds `main` to both push branch filters. The actual `main` workflow files fetched this run still contain only `research/model-proof-framework-2026-12-16`; the proposed fix is not merged. No merge or deployment performed.

## Deployment identity

- Forecast service `srv-dcai65p7lnhs73bkr7ng`: Render deploy `dep-dce26ogn74is738pe56g` is LIVE at exact pinned engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy finished 2026-12-11T16:24:32Z; still the latest listed forecast deployment).
- Main service `srv-dc7rcbvlk1mc73fk1j1g`: deploy `dep-dckcbg56e07s73fj0r9g` is LIVE at app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` (deploy finished 2026-12-21T06:23:50Z). Latest deploy-list update timestamp is 2026-12-26T23:22:52Z; this is not a new deployment.
- No secrets or environment values read; no deployment action taken.

## Recovery CI diagnostic — exact root cause now extracted

- Workflow run `52016443384`; artifact `17938653595` (`recovery-diagnostic-52016443384.zip`). Downloaded artifact SHA-256: `3f1cf650583ad10e9df330d40a2bad48ddd866d9bc47674b12ccdc2ebf9dba45`.
- `final-tests.log` confirms **221 passed, 1 failed**. The only failure is `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`.
- Exact mismatch: latest deployed main app SHA in logbook is `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, while `.github/workflows/production-live-acceptance-smoke.yml` still hard-codes PR expected SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. The assertion requires the latest deployed SHA to appear in `EXPECTED_APP_SHA`. The run reports compile=0, import=0, tests=1, API=0; API and compile/import checks passed. Final aggregator failed because the test barrier is false.
- Root cause is stale expected deployed SHA in the production smoke workflow/test contract, not a forecast model failure. No code change or retry was made; fix requires reviewed workflow/test update on a separate branch, then a bounded rerun.

## Shadow/data status

- `data/shadow/latest_run.json` remains timestamped `2026-12-20T20:18:54.038604+00:00`, source date `2026-12-18`, 350 events (120 forecasts, 220 gate audits, 10 settlements), stored audit `VALID` with zero recorded errors, zero new events and zero gate audits appended. Stored ledger audit was not independently rerun during this run; no fresh predictive accuracy claim.
- TejHQ status endpoint could not be reached from the runtime: DNS resolution failed (`Could not resolve host: api.tejhq.dev`). Public web retrieval also could not open the status endpoint. Current source trading date and corporate-action feed state are unknown; no action absence is inferred, no trigger changed, and no settlement performed.
- Today is Sunday 2026-12-27 IST. No opening-gap score is produced; no verified opening/previous-close data or pre-open scoring evidence was established. Opening-gap accuracy is NOT TESTED.
- TejHQ public terms search confirms latest revision 2026-11-26 and personal/research-only restrictions; the Hugging Face dataset card states the data licence does not follow the MIT pipeline licence and advises checking exchange terms before redistribution/commercial use. No raw bars fetched or persisted.

## Validation and acceptance status

- PASS: PR #155 merge identity verified; main HEAD verified; exact forecast deployment SHA verified; main service deployment SHA verified; recovery diagnostic downloaded and failure root cause isolated; master logbook and addendum path inspected.
- FAIL: recovery CI run 52016443384 — one stale-SHA assertion failure (221 passed, 1 failed).
- BLOCKED: automatic main-branch shadow/historical workflow push triggers because actual `main` workflow filters omit `main`; PR #170 fix remains draft. TejHQ status/DNS unavailable. Fresh ledger recomputation and settlements blocked by source availability.
- NOT TESTED: historical model-proof tournament execution and artifact; monthly scenario matrix; independent recomputation of historical/shadow scorecards; date-cluster bootstrap and Holm-adjusted inferential pack; opening-gap accuracy; full portfolio economics; external human review.
- Predictive acceptance: NOT PROVEN. No single headline accuracy asserted. Existing AXISBANK 252-session candidate counterexample remains 1/10 = 10% directional accuracy, LOW_POWER_NOT_PROVEN, and not prospective evidence. Long-horizon outcomes remain NOT PROVEN.

## Next actions and residual risks

1. Prepare a reviewed separate-branch correction for the stale expected SHA assertion; run focused test and bounded recovery CI only after root-cause fix.
2. Resolve PR #170 review/CI and branch-trigger coverage without merging absent approval.
3. Retry TejHQ status/action retrieval on next scheduled run; only update trigger once per verified new source trading date.
4. Run independent shadow ledger and scorecard recomputation when source/runner access permits; do not equate hash-integrity audit with forecast accuracy.
5. Keep historical/scenario tests and all long horizons NOT PROVEN until rights, data, sample power and untouched forward evidence pass.

**Safety:** no spend, credentials, raw-data persistence, rights bypass, merge, deployment, DB mutation, trigger change, live trade, broker order or IPO application. All results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision remains NO_TRADE.
