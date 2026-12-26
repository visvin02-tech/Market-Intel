# MODEL-PROOF hourly audit — 2026-12-26 07:40 IST

## Scope and safety
Read-only audit of GitHub, Render deployment metadata, shadow metadata and current public TejHQ documentation. No market bars or parquet were downloaded. No API key/credential was requested. No workflow was dispatched, no trigger was written, no secret/environment value was read, and no merge or deployment was performed. All decisions remain NO_TRADE. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## GitHub state
- Main branch HEAD at inspection: `45ab6ec087d323efa8843261483fdc87c8636c54`.
- PR #155: CLOSED/MERGED, head `68a65bb20c65750968db17ce7167c6ce9492a539`, merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`.
- PR #171: OPEN/DRAFT, exact head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Its test now accepts the event-aware workflow expression; its prior three-barrier run `50962099202` passed. Its live acceptance run `50962099184` failed because its branch still expected the old live app SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`.
- PR #180: OPEN/DRAFT, exact head `f896017cd07908c72d65212ac94428538fd7e341`. Its workflow pins the currently deployed main SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` for PR smoke. Three-barrier CI run `51450468428` PASS; live read-only acceptance run `51450468491` PASS. Isolated forecast-service smoke `51450468333` CANCELLED. This is a draft-branch engineering milestone only; it does not establish main-branch acceptance and was not merged.
- PR #170 remains OPEN/DRAFT; main-branch push triggers for the model-proof workflows are still not enabled on main.

## Main CI and exact defect
- Main recovery run `51875689622`, head `45ab6ec087d323efa8843261483fdc87c8636c54`: barrier jobs `160363026665`, `160363275570`, `160363586969` show job-level SUCCESS; final aggregator `160363944509` FAIL.
- Diagnostic artifact `17884185436`, SHA-256 `6f83698fed71a01e09edddf2c5776611fd58ed181bbdf74c56ca4eaca4b380ad`.
- Main test file blob `bee127085a3097b100237a0684a3dd2e8637f2cd` still asserts that the latest deployed app SHA in the logbook occurs in the workflow expression. Main's production smoke workflow remains on the old PR-event SHA; PR #171 changes the test contract and PR #180 changes the workflow pin. The safe path is to validate these complementary changes together on a draft branch and require fresh exact-head CI. No main workflow was changed.

## Render deployment metadata
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`, live deploy `dep-dckcbg56e07s73fj0r9g`, commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`, live deploy `dep-dce26ogn74is738pe56g`, exact pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`, live deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- Main Render service is configured autoDeploy=commit on main. Documentation was therefore placed on a separate branch and not pushed to main.

## Shadow evidence and rights
- `latest_run.json` blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: completed `2026-12-20T20:18:54.038604Z`; latest source date `2026-12-18`; 10 symbols; 350 events; 120 forecasts; 220 gate audits; 10 settlements; 0 new events; raw_market_data_persisted=false.
- Stored independent ledger audit blob `8344710f20407a649c412d50df4c778adeada987`: PASS_LEDGER_INTEGRITY, 350 events, 0 errors, 0 reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit was carried forward, not rerun in this run; it checks ledger integrity, not predictive accuracy.
- Challenger scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`: 0 matured candidate settlements across 48 predeclared comparisons; candidate directional accuracy and Brier comparisons are NOT TESTED. User-supplied candidate provenance is not authenticated.
- Prior diagnostic result remains 60.0% (6/10), PRELIMINARY/LOW POWER, one date cluster, equal to the always-down majority baseline. No demonstrated predictive superiority; no new settlement or accuracy result.
- GET `https://api.tejhq.dev/v1/status` remains inaccessible through web retrieval in this run. Repository source date remains 18 Dec. No date inferred, no trigger updated, no corporate-action absence inferred.
- Current TejHQ terms revision 2026-11-26: personal research use only; no NSE/BSE/NSE Indices licence; MIT applies to code, not exchange data; raw data cannot be redistributed. Adjusted-price endpoint requires a free key; no key requested. Sources: https://tejhq.dev/data-terms and https://tejhq.dev/docs.
- Historical tournament remains BLOCKED: existing workflow is configured to run only on the research branch or manual dispatch; more importantly, a verified default-deny exchange-rights gate before download has not been established. No data downloaded. Monthly scenarios, sector/event strata and opening-gap validation remain NOT TESTED. Long horizons 21/60/126/252 remain BLOCKED/NOT PROVEN until valid settlements mature. External human review NOT PERFORMED.

## Acceptance disposition
- Draft PR #180 CI + live read-only acceptance: PASS (draft branch only).
- Main recovery CI: FAIL.
- Render deployment identities: PASS.
- Stored ledger structural audit: PASS (carried forward, not freshly recomputed).
- Predictive superiority: NOT PROVEN.
- Candidate scorecard: NOT TESTED (0/48 matured).
- Historical tournament: BLOCKED.
- Scenario and opening-gap tests: NOT TESTED.
- Long-horizon maturity: BLOCKED/NOT PROVEN.
- External human review: NOT PERFORMED.

## Next actions
1. Keep PR #171 and #180 unmerged; validate their combined event-aware test + current release SHA workflow on an isolated draft branch, exact head only.
2. Resolve main recovery aggregator/barrier artifact outputs without weakening assertions.
3. Keep historical data rights default-deny; no TejHQ adjusted data without existing authorized key, and no exchange-rights assumptions.
4. Retry source status next scheduled run; trigger at most once for a genuinely newer trading date.
5. On 28 Dec publish the actual derived evidence pack and acceptance matrix. Do not imply full acceptance if any gate remains open.

Residual risks: exchange-level reuse rights unconfirmed; no current source date; one-cluster prospective accuracy sample; candidate maturity zero; historical/scenario/opening-gap tests not established; long-horizon outcomes not mature; no external human review. $0 spend; no restricted/chargeable data; no authorization request; no merge/deploy; no live execution; NO_TRADE.


## Opening-gap check — 2026-12-26
The official NSE 2026 equity holiday calendar lists Christmas on Friday 25 December; 26 December is Saturday and regular NSE equity trading is not scheduled. The exchange's 2026 holiday page is https://www.nseindia.in/resources/exchange-communication-holidays/ (retrieved 2026-12-26). No index or individual-stock opening gap exists to score today; mark this date NOT APPLICABLE / NOT TESTED, not zero-gap or 100% accuracy. The next scheduled regular session is Monday 28 December 2026. No pre-open prediction was created or modified for an opening that did not occur.
