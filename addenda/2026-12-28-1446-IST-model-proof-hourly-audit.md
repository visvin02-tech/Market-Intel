# MarketIntel model-proof surveillance — 2026-12-28 14:46 IST

**Scope:** Final-day read-only operational verification and append-only recording. No raw market data downloaded or retained; no merge, deployment, secret/config change, rights bypass, spending or investment execution.

## Repository and deployment identity

- Repository: `visvin02-tech/Market-Intel`.
- PR #155: carried-forward verified state CLOSED/MERGED at `731d98fdc8abfc8931c1b5adb33c666826143126`; research branch `research/model-proof-framework-2026-12-16` exists. The research branch is not treated as the deployed code.
- Main logbook was fetched from `main`; current blob SHA before this append: `f373c9e1380967f43c75a8f2852edd43f3b5628f`. Its latest prior dated entry was 2026-12-28 11:43 IST.
- Render forecast engine: service `srv-dcai65p7lnhs73bkr7ng`, latest deploy `dep-dce26ogn74is738pe56g`, LIVE at exact engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Render main app: service `srv-dc7rcbvlk1mc73fk1j1g`, latest deploy `dep-dckcbg56e07s73fj0r9g`, LIVE at SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Deployment identity only; no fresh route-level health/readiness smoke was obtained in this check. No deployment was triggered.

## Recovery workflow diagnosis

- Workflow run [52230170115](https://github.com/visvin02-tech/Market-Intel/actions/runs/52230170115), on main head `0ad68879fd4be7ca4e97cb397db4df7e4fdeb59b`, workflow ID `437936760`, completed FAILURE.
- Barrier 1, 2 and 3 all independently reproduced the same deterministic failure. Full suite: **221 passed / 1 failed**; focused market-data suite in barrier 2: **4 passed**.
- Exact failing test: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`.
- Root cause: test reads expected PR SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` from the workflow expression, but the current live main application SHA recorded in the logbook is `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. This is a stale fixture/assertion mismatch, not a dependency-install or transient runner issue.
- Final aggregator logs all three barrier outputs as false. Diagnostic artifact ID `18022479301`, name `marketintel-barrier-3-diagnostics-52230170115`, ZIP digest `sha256:ad5dcba9c02baf3e914c34ed371faeca07002da56da78d5686d3146a14f20a10`.
- No unchanged rerun and no fixture edit was made. Correct remediation is a reviewed isolated change that tests the event-aware deployed SHA contract without hardcoding an obsolete deployment, followed by exact-head CI; no production deployment is implied.

## Prospective shadow and source freshness

- Latest `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`; completed `2026-12-20T20:18:54.038604Z`; latest source date `2026-12-18`.
- Recorded ledger: 350 events (120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT), 0 new events on that run, 10/10 symbols; raw market data persisted=false; trading_authorized=false.
- Previously recorded structural audit: VALID, 0 errors, 0 input-reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This is structural integrity only and was not freshly recomputed in this check.
- Candidate matured eligible directional calls remain **0**; directional accuracy **N/A (0/0)**, maturity coverage 0%. This is not 0% accuracy and is not evidence of predictive skill.
- Historical AXISBANK 252-session diagnostic remains **10% (1/10)**, PRELIMINARY / LOW POWER and adverse; it is not prospective maturity or a cohort-level result.
- TejHQ status URL `https://api.tejhq.dev/v1/status` remained inaccessible through the available retrieval route. Current source date and corporate-action feed therefore remain BLOCKED/UNKNOWN. No trigger-file update and no shadow dispatch were made. An unavailable action feed is not treated as evidence of no corporate action.
- 126/252-session prospective maturity remains NOT PROVEN.

## Historical, scenario and opening validation

- Strict historical collection/holdout remains BLOCKED by the existing source-rights gate. The earlier bounded CPU tests are not a historical predictive scorecard. No restricted data access or rights-gate change was attempted.
- Symbol × horizon × month × regime scenario matrix: NOT TESTED as a complete acceptance deliverable. Bull/bear/sideways, gap/shock, sector rotation, earnings/news, liquidity and missing-data strata cannot be marked PASS without verified labels, timestamps and permissible coverage.
- Opening-gap accuracy: NOT TESTED. Although this audit is after the market opening, verified open/previous-close pairs and matching pre-open frozen forecasts were not available from the permitted current source path. No prices or gap directions are inferred.
- Full constrained portfolio simulation, paired baseline inference, date-cluster bootstrap/Holm acceptance, and independent historical metric recomputation remain NOT TESTED. Sector/official index strata remain NOT TESTED where verified labels/data are absent.
- Deployed 21/60-session fold-size defect remains FAIL/DEFECT: current deployed `test_size=80` leaves fewer than five test origins for those horizons. Do not lower sample thresholds.

## Acceptance matrix at 14:46 IST

| Gate | Status | Evidence / reason |
|---|---|---|
| PR #155 merge identity | PASS (carried forward) | Merge SHA above |
| Render deploy identities | PASS | Latest listed deploys are LIVE at exact SHAs above |
| Recovery final acceptance | FAIL | Run 52230170115; 221/1; stale SHA fixture reproduced in all barriers |
| Shadow ledger structure | PASS (recorded only) | 350-event structural audit; not freshly rerun |
| Prospective candidate accuracy | NOT PROVEN | 0/0 matured eligible calls; N/A |
| Historical strict holdout | BLOCKED | Existing rights gate; no compliant holdout artifact |
| TejHQ source/action freshness | BLOCKED | Status route inaccessible; date/actions unknown |
| Opening-gap accuracy | NOT TESTED | No verified pre-open prediction/price pairs |
| Scenario coverage register | NOT TESTED | No complete verified scenario artifact |
| Full portfolio economics | NOT TESTED | No complete constrained chronological simulation |
| 21/60 deployed fold adequacy | FAIL / DEFECT | Fewer than five test origins |
| 126/252 prospective maturity | NOT PROVEN | Outcomes not matured/verified |
| External independent human review | NOT PERFORMED | No reviewer engaged |
| Predictive superiority / 100% accuracy | NOT PROVEN | No powered untouched confirmatory evidence |

**Overall: PARTIAL — NOT ACCEPTED.** This run does not justify a 100% claim, a predictive-accuracy claim, product clearance or trading use.

## Safety, next actions and residual risk

- $0 spend; no additional NSE authorization request; no restricted/chargeable data; no raw bars/parquet persisted; no merge/deployment, secret/DB/security mutation or investment execution. All decisions remain `NO_TRADE`; all TejHQ-derived research remains `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`.
- Next: repair the stale SHA test contract on an isolated reviewed branch; run exact-head tests once the fix is in place; retry TejHQ status/actions on the next scheduled check and trigger at most once only after a newer source date is positively verified; keep all rights and sample-size gates unchanged.
- Residual risks: no matured candidate denominator; strict holdout rights block; unknown source/action freshness; untested opening/scenario/portfolio strata; 21/60 deployed fold defect; recovery CI failure; no external human review.
