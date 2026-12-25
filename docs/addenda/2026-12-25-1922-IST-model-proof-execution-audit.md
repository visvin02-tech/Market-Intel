# MarketIntel MODEL-PROOF — execution audit and prospective accuracy checkpoint

**Recorded:** 2026-12-25 19:22 IST  
**Classification:** PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED  
**Decision policy:** NO_TRADE; no execution.

## Repository, workflow and deployment state

- Main HEAD at inspection: `4c9a47f252f8e6101d2bc9a8ec37684387d5f47a`; canonical logbook blob before this append: `3fff8afca66c399b77157b0c474842204c0296ab`.
- PR #155 is CLOSED/MERGED at merge commit `731d98fdc8abfc8931c1b5adb33c666826143126`; its exact research head was `68a65bb20c65750968db17ce7167c6ce9492a539`. No new merge or deployment was made.
- PR #171 remains OPEN/DRAFT at head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; proposed fix is for the stale production-smoke expected-SHA test. Its recovery workflow run `50962099202` succeeded, but production acceptance run `50962099184` failed on an old expected app SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d` versus actual healthy release SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. PR remains draft and is not merged.
- Main recovery run `51793454322` failed only in its final aggregator: all three barrier jobs completed SUCCESS, but the aggregator read `b1=false`, `b2=false`, `b3=false`. Root cause is workflow output propagation/aggregation, not failure of the three barrier jobs. Do not rerun unchanged.
- Render forecast service `marketintel-forecast-engine` remains LIVE on exact deployed engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. Main app health evidence reports release commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. No deploy triggered.
- Historical model-proof workflow file is present and active, but no accepted historical tournament evidence was retrieved in this checkpoint. The separate public-source tournament run `50740896972` completed SUCCESS only because the official EOD collection step was SKIPPED by its source-rights approval gate; its artifact SHA-256 is `43dbef0c29a3c42c8b2991f65f46d1d454c8c1f64deebf4e14186e7fb903f9dd`. This is not a historical accuracy pass.

## Prospective shadow ledger — independently recomputed diagnostic result

- Main ledger Git blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 append-only events: 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- Independent ledger audit blob SHA: `8344710f20407a649c412d50df4c778adeada987`; audit reports `PASS_LEDGER_INTEGRITY`, 0 errors, 0 input reconstruction mismatches, 10 settlements, ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit certifies ledger integrity only, not predictive accuracy.
- Independently joined all 10 one-session FORECAST/SETTLEMENT pairs for origin 2026-12-16 and target 2026-12-17. All settlement statuses are `MATURED_PRICE_RETURN`; no corporate-action types were recorded in those windows. All 10 share the same frozen model code hash `ee4264a1408e5ae48f538e8806bc786e3817bd78ff6e6ace808ef1c4a91315f7`; per-forecast input hashes remain in the ledger.
- **Diagnostic shadow directional accuracy: 60.0% (6/10), PRELIMINARY / LOW POWER / NOT PROVEN.** Balanced accuracy 62.5%; up precision 50.0%, up recall 75.0%; down precision 75.0%, down recall 50.0%; MCC 0.250; Brier 0.248866; log loss 0.690881. Descriptive Wilson 95% interval 31.3%–83.2%. All 10 outcomes belong to one target-date cluster, so date-cluster bootstrap inference is NOT TESTED and the interval is not a cluster-bootstrap interval.
- The 4 incorrect diagnostic calls were RELIANCE, INFY, MARUTI and AXISBANK. Their probabilities were close to the 0.50 decision boundary (approximately 0.487, 0.533, 0.526 and 0.530). This indicates low conviction; causal root cause is NOT TESTED and must not be inferred from one date.
- Crucial distinction: all 10 official engine gate outputs were ABSTAIN / FAIL_OR_INCONCLUSIVE. The 60% figure is the ungated diagnostic probability stream, not an accepted official trade signal and not evidence of live decision accuracy. Every decision remains NO_TRADE.
- Paired majority/base-rate, zero/no-change and momentum baseline accuracy was not independently reconstructed on these exact origins in this checkpoint; comparative skill and superiority remain NOT PROVEN. The challenger scorecard blob `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263` still records 0 matured candidate forecasts across 48 comparisons; directional accuracy and date-cluster bootstrap are NOT TESTED for those candidates.

## Data source, scenario and opening-gap coverage

- `latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e` records latest source date 2026-12-18, 350 ledger events, 10 settlements and pinned engine SHA above. The TejHQ status endpoint `https://api.tejhq.dev/v1/status` was not accessible through the available read route in this check. Therefore no newer source date is verified and no trigger was written; no assumption of a fresh market date or absence of corporate actions was made.
- TejHQ remains `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`; source terms `https://tejhq.dev/data-terms`. No raw bars were fetched or persisted in this checkpoint.
- Historical tournament: NOT TESTED / NOT ACCEPTED. Scenario monthly walk-forward and regime matrix: NOT TESTED / INCOMPLETE. Sector and official-index tests: NOT TESTED. Opening-gap accuracy: NOT TESTED because the retrieved frozen forecasts were created at the 16 Dec 15:30 IST close, not before the next opening, and no verified open/previous-close pair was available.
- 5/21/60/126/252-session prospective outcomes remain immature or unsupported by the deployed gate and are BLOCKED / NOT PROVEN. The deployed API max horizon remains 60; its hard-coded test size 80 leaves inadequate test origins for 21/60-session validation. Do not relax sample minimums.

## Acceptance matrix at this checkpoint

| Gate | Status | Evidence / next action |
|---|---|---|
| Main logbook and append-only addendum | PASS after this commit | Keep appending; do not rewrite |
| Shadow ledger integrity | PASS | 350 events; independent audit has zero errors |
| One-session diagnostic accuracy | PRELIMINARY / LOW POWER | 60.0% (6/10); one date cluster; compare paired baselines |
| Official engine gate acceptance | FAIL_OR_INCONCLUSIVE / ABSTAIN | All 10 official gates abstained |
| Candidate challenger acceptance | NOT PROVEN | 0 matured candidate outcomes across 48 comparisons |
| Historical tournament | NOT TESTED / NOT ACCEPTED | Rights gate blocks official data collection; do not bypass |
| Scenario matrix | NOT TESTED / INCOMPLETE | Need permitted PIT data and reliable labels |
| Opening-gap scoring | NOT TESTED | Need pre-open frozen forecast and verified open/close |
| 21/60/126/252-session maturity | BLOCKED / NOT PROVEN | Await actual horizon settlement |
| External human review | NOT PERFORMED | Computational audit is not human certification |
| Production / trade permission | NO_TRADE | No merge, deployment or execution |

## Next actions before 28 December

1. Recheck TejHQ status on the next hourly run; trigger shadow only if a newer trading date is positively verified and only once for that date.
2. Preserve and independently recompute all newly matured one-session outcomes; add paired baselines on identical origins and retain abstentions.
3. Diagnose low-conviction/wrong calls using training/validation evidence only; no holdout tuning.
4. Keep historical tournament blocked unless the existing rights gate permits it; finish scenario coverage only where lawful, timestamped and point-in-time data exists.
5. Repair workflow output propagation only on a separate reviewed branch; keep PR #171 draft pending owner review. Do not merge/deploy.
6. Publish the actual evidence pack and acceptance matrix on 28 Dec. Unmatured horizons remain NOT PROVEN.

**Outcome:** a reproducible 60.0% one-session diagnostic result is now independently recomputed from the immutable ledger, but predictive superiority, official gate acceptance and the overall model-proof programme remain NOT PROVEN.
