# 2026-12-20 21:47 IST — MODEL-PROOF surveillance

## Verified repository and deployment state

- PR #155 remains OPEN and UNMERGED: https://github.com/visvin02-tech/Market-Intel/pull/155
- Research branch head: `ae9a162c19a873fa36a163ca7cf06700d1ea35ed`; base/main: `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- Research CI at exact head: model-proof tests run 50642670171 PASS; challenger tests 50642670163 PASS; three-barrier recovery 50642670140 PASS (all three barriers and final status); production read-only acceptance 50642670253 PASS; forecast service smoke 50642670127 PASS; IPO tests 50642670125 and 50642670114 PASS.
- Render forecast engine remains LIVE at exact deployed commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy `dep-dce26ogn74is738pe56g`). Research branch code is not deployed.

## Historical tournament

- Run 50642670113 completed SUCCESS at commit `ae9a162c19a873fa36a163ca7cf06700d1ea35ed`; job `core-eod-holdout` compiled and passed 9 targeted tests.
- The explicit source-rights gate remained `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; actual external data collection and strict 2025–2026 holdout were SKIPPED. Artifact 17372314749 is 816 bytes, SHA-256 `dbf3ed90ce71a180fe22486062bed9900083c0abe50a82165aa1dc4d62e5d0ba`, containing environment/rights-gate evidence only. This is not a completed historical tournament and supplies no new accuracy result.

## Prospective shadow ledger and settlement lifecycle

- Research-branch ledger blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`; 350 events = 120 FORECAST, 220 GATE_AUDIT, 10 SETTLEMENT.
- latest_run blob SHA: `fc2aefd00bcd3d57342e504faf45212f41b46501`; source date `2026-12-18`; exact deployed engine pin unchanged; no raw market data persisted.
- Independent audit blob SHA: `8344710f20407a649c412d50df4c778adeada987`; reports PASS_LEDGER_INTEGRITY, 350 events, zero errors, zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This verifies event integrity only, not predictive accuracy.
- Reconstructed ledger shows 60 legacy forecasts from 2026-12-16 without challenger probabilities and 60 newer candidate forecasts from 2026-12-18 (10 symbols × 6 horizons). All 10 matured settlements are exact-ID matches to 2026-12-16 one-session legacy forecasts and have no candidate payload. The 2026-12-18 candidate forecasts have not yet matured: the next NSE session is required to settle the one-session horizon. This explains the candidate scorecard's 0 matured candidate forecasts and 48 NOT TESTED comparisons; it is not evidence of a forecast/settlement ID mismatch. Do not backfill or attach the old settlements to newer forecast IDs.
- Candidate scorecard blob SHA `df5c7340456d4af84aebcf594d08349082f2f6b4`: 0 candidate forecasts with matured settlements; 48 comparisons not tested. Directional accuracy for the new candidate cohort is therefore N/A, not 0%, and not a pass.
- TejHQ public documentation reports last ingest 2026-12-18, published 2026-12-19 01:53 IST. Direct `/v1/status` retrieval through the available web path was inaccessible; no later trading date is established and no trigger was changed. Recheck the API/status and actions on the next run; do not infer no action from a failed status request.

## Accuracy and acceptance

- Current new prospective challenger directional accuracy: NOT YET CALCULABLE (0 matured candidate outcomes). Candidate Brier/log-loss/calibration/ROC-AUC and benchmark skill: NOT TESTED. No single accuracy headline is defensible.
- Previously independently rechecked historical Brier skill remains adverse versus the 50% baseline at all six horizons: 1 session −0.15%, 5 −0.66%, 21 −3.16%, 63 −5.67%, 126 −4.66%, 252 −11.49%. These are Brier skill percentages, not directional accuracy. Longer horizons remain LOW_POWER_NOT_PROVEN.
- Historical superiority remains NOT PROVEN; historical tournament collection is BLOCKED by the rights gate; candidate prospective performance is NOT YET MATURED; 21/60-session deployed validation fold defect remains unresolved; 126/252-session prospective outcomes cannot mature by the deadline; sector/index and full portfolio economics remain NOT TESTED; external human review remains NOT PERFORMED.
- TejHQ terms updated 2026-11-26 continue to restrict the dataset/API to personal use, prohibit raw redistribution and state that TejHQ has no NSE/BSE exchange licence. All derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.
- $0 spend; no authorization request, gate override, raw data persistence, merge, deployment, broker action or investment execution. Every decision remains NO_TRADE.
