# MODEL-PROOF surveillance — 2026-12-22 23:45 IST

## Scope and safety
Read-only surveillance of repository, workflow evidence, Render deployments and public TejHQ terms/status. No source data downloaded, no shadow trigger changed, no workflow rerun, no PR merged, no production deployment, no credentials or environment values read. $0 spend; PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE.

## Repository and PR state
- Repository: `visvin02-tech/Market-Intel`; default branch `main`.
- Latest main SHA directly represented by the latest observed PR base: `6747c7239804d49db4f4e39ba73d364c28e0eadc` (PR #172 base). PR #172 is a documentation-only draft, not merged.
- PR #155 is reported merged in the prior 22:43 record; no new mutation or merge was performed here.
- PR #170 remains OPEN/DRAFT at head `67012dc59d8abbbf64ce32714352b40afc6fcb54`; its intended main-branch workflow activation is not live on main.
- PR #171 remains OPEN/DRAFT at head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Its workflow run `50962099184` still fails the live production acceptance smoke; recovery barriers succeeded but do not repair the independent release smoke.
- PR #168 remains OPEN at head `0630a3101e4b8b81dce247b73151c3a74489079c`. Its earlier exact-head evidence is green: recovery `50744915825`, production smoke `50744915840`, release gate `50744915957`. It contains the event-aware deployed-descendant SHA check and reads final step conclusions rather than raw outcomes. This is a viable narrow remediation candidate, but it has not been merged or deployed.
- PR #169 remains OPEN at head `c1f21d02fd418462641a87742cfa098a622ba0e9`; forecast engine CI `50800500661` and access-hardening CI `50800500804` succeeded. Calibration remains research-only and not deployed.

## New failure diagnosis
Main recovery run `51031260937` (workflow 437936760) completed all three barriers successfully:
- Barrier 1 job `157555597166`: SUCCESS
- Barrier 2 job `157556088465`: SUCCESS
- Barrier 3 job `157556661370`: SUCCESS
- Final consolidation job `157557275171`: FAILURE

The final job log explicitly sets `b1="false"`, `b2="false"`, and `b3="false"`, despite all three barrier jobs reporting SUCCESS. It then exits 1. This is a confirmed result-propagation / dependency-output defect in the final aggregator, not a failed barrier. Artifact `marketintel-barrier-3-diagnostics-51031260937` exists, size 7,065 bytes, SHA-256 `8ecda94d28452ecd3d20ecd1ab5e56a66f32edf52d58073f2c6270c1e17a1b32`. No unchanged rerun was issued.

PR #168's earlier successful run shows a candidate implementation of the related recovery correction, but the latest main run demonstrates that the fix is not yet on main. PR #170's stale production SHA problem is also still not resolved on main. No merge/deploy authorization is inferred.

## Render deployment identity
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: latest listed deploy `dep-dckcbg56e07s73fj0r9g`, LIVE, app SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Forecast service `srv-dcai65p7lnhs73bkr7ng`: deploy `dep-dce26ogn74is738pe56g`, LIVE, exact engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- No environment values or secrets were read.

## Shadow / source status
Repository `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e` remains dated `2026-12-20T20:18:54Z`, with latest recorded trading date `2026-12-18`, 350 events (120 forecasts, 220 gate audits, 10 settlement events), ledger audit status VALID, and raw market data persistence false. No newer latest_run exists in this checked main snapshot. The ledger file blob SHA is `b0acedac7f0824c503040211e39ae280da1e946a`. The latest_run summary is not a fresh independent recomputation in this run.
- A fresh public request to `https://api.tejhq.dev/v1/status` could not be retrieved by the available web route. No trading date was inferred. No trigger update and no settlement were made.
- Current terms page says data rights remain with exchanges; TejHQ has no NSE/BSE exchange licence, and its MIT licence covers code, not market data. Personal-use-derived research only; no redistribution. Terms last updated 2026-11-26: https://tejhq.dev/data-terms
- Corporate-action completeness is not verified for new settlement; do not infer absence from failed status retrieval.

## Predictive acceptance
No new forecast accuracy evidence was generated. Prior scorecard remains the latest available: candidate directional accuracy 52.81% (169/320) at 1 session, 62.50% (40/64) at 5 sessions, 50.00% (10/20) at 21 sessions, 60.00% (12/20) at 60 sessions, 50.00% (10/20) at 126 sessions, and 10.00% (1/10) at 252 sessions. These are historical candidate diagnostics, not prospective accuracy or confirmed superiority; samples are low-power. Prospective matured candidate outcomes remain 0/120; prospective directional accuracy N/A. Bootstrap/Holm, full scenario matrix, untouched confirmatory holdout, sector/index/event strata and full portfolio economics remain NOT TESTED / NOT PROVEN. External human review NOT PERFORMED.

## Next actions
1. Review PR #168 and #170 against current main, refresh stale base/head and exact-head CI without merging; preserve explicit approval boundary.
2. Fix recovery final aggregator's output propagation on a research branch; prove with tests that all-success barriers yield success and any failed barrier yields failure.
3. Correct the production smoke expected-SHA logic on the current base; do not hard-code the currently deployed SHA as the event expectation.
4. Activate main-branch shadow/historical workflows only after exact-head CI and explicit approval to merge.
5. Retry TejHQ status on the next scheduled run; trigger at most once if a newer trading date is verifiably returned.
6. Continue historical/scenario work only within the stated personal-use data boundary and keep raw bars out of repo/artifacts.

Status: PARTIAL. Engineering diagnosis advanced; predictive superiority NOT PROVEN.