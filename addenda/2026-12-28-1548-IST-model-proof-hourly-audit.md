# MarketIntel model-proof hourly audit — 2026-12-28 15:48 IST

## Provenance
- Audit: 2026-12-28 15:48:14 Asia/Kolkata / 10:18:14 UTC.
- Repository `visvin02-tech/Market-Intel`; main HEAD before append: `3f1c5c0a59e2c240746bf036ce8c3004963fdaba`.
- Research branch `research/model-proof-framework-2026-12-16`; last observed head `68a65bb20c65750968db17ce7167c6ce9492a539`. Branch logbook exists, blob `6a0f7c622a05e96114b8a330ec0d950214e8d483`, latest visible entry 11:40 IST; it does not include main's 14:46 update.
- PR #155 is already CLOSED/MERGED at `731d98fdc8abfc8931c1b5adb33c666826143126`; head `68a65bb20c65750968db17ce7167c6ce9492a539`. No merge was performed in this run.
- Main logbook prior blob `4e1ca957a8540db3791504185425187a11cc0b98`; evidence pack prior blob `3dd6df96e4445b3a20dd9bb683b8e43bedfcb0f4`.

## Workflow observations
- Recovery run [52264473747](https://github.com/visvin02-tech/Market-Intel/actions/runs/52264473747), main SHA `3f1c5c0a59e2c240746bf036ce8c3004963fdaba`: Barrier 1, 2 and 3 jobs completed SUCCESS, but each exported a false validation result; final aggregation failed. Its log prints all three barriers false and exits nonzero. Runs 52264454424, 52264420549 and 52264387660 also failed final aggregation. No unchanged rerun was initiated and no fixture was weakened.
- Historical model-proof tournament, prospective shadow validation and model-proof tests are ACTIVE workflows. This run did not establish a new completed tournament or shadow run. Existing historical gate evidence remains run `50740896972`: bounded tests passed, but strict collection was skipped at the source-rights gate; this is not a completed predictive holdout.
- No new workflow artifact was accepted as an accuracy result.

## Deployment identity
- Forecast engine `srv-dcai65p7lnhs73bkr7ng`: LIVE deploy `dep-dce26ogn74is738pe56g`, exact app SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main app `srv-dc7rcbvlk1mc73fk1j1g`: LIVE deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`. Service plan Free. No deploy, configuration, secret or environment-value read. Public ingress remains `0.0.0.0/0`; security review is open.
- Research branch head is not the deployed forecast-engine SHA.

## Shadow ledger and source
- Main `data/shadow/latest_run.json` blob `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`: source date `2026-12-18`; last completion `2026-12-20T20:18:54.038604Z`; engine SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; model hash `e3cc61fac8c25cf5aefafe627fac4264a184f936838271a4c87a6ebda64816d4`; 350 events (120 forecasts, 220 gate audits, 10 settlements), 0 new events and 0 new gate audits. Recorded structural status VALID with no recorded errors; not a fresh accuracy recomputation.
- Ledger file blob `b0acedac7f0824c503040211e39ae280da1e946a`; raw event content was not copied. Previously recorded ledger SHA-256: `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`.
- Direct `https://api.tejhq.dev/v1/status` retrieval remained inaccessible. No newer trading date or action-feed completeness is confirmed; trigger unchanged and no new shadow run dispatched. Failed action retrieval is not evidence of no action.
- Matured prospective directional accuracy remains N/A (0/0 eligible calls; coverage 0%), not 0%. The isolated AXISBANK 252-session diagnostic remains 10% (1/10), preliminary/low-power/adverse, not prospective maturity.

## Acceptance matrix
| Gate | Status | Evidence / reason |
|---|---|---|
| PR #155 merge identity | PASS | Merge commit observed |
| Forecast engine deployment identity | PASS | LIVE at pinned SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` |
| Main app deployment identity | PASS | LIVE at `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` |
| Shadow ledger structural integrity | PASS (recorded only) | 350 events; prior audit VALID |
| Prospective directional accuracy | NOT PROVEN | 0/0 matured eligible calls |
| Historical bounded tests | PASS (prior run only) | Run `50740896972` |
| Historical strict holdout | BLOCKED | Source-rights gate skipped collection |
| Recovery final acceptance | FAIL | Run `52264473747`: all barrier outputs false; aggregate failed |
| TejHQ freshness/action feed | BLOCKED | Status not retrieved; source date/actions unknown |
| New source-date shadow run | BLOCKED / NOT TRIGGERED | No newer source date verified |
| Opening-gap accuracy | NOT TESTED | No verified open/previous-close pair and pre-open frozen cohort |
| Scenario matrix | NOT TESTED | No complete accepted evaluation artifact |
| Sector/news/index strata | NOT TESTED | Verified labels, timestamps and index data not established |
| Full portfolio economics | NOT TESTED | No chronological cost/turnover/tax/drawdown simulation |
| 126/252-session prospective maturity | NOT PROVEN | Outcomes not matured and verified |
| Deployed 21/60-session fold adequacy | FAIL / DEFECT | Fewer than five test origins under current design |
| Independent historical recomputation | NOT TESTED | No rights-cleared historical scorecard |
| External human review | NOT PERFORMED | No independent reviewer engaged |
| Predictive superiority / 100% accuracy | NOT PROVEN | No powered untouched confirmatory evidence |

## Rights and safety
TejHQ terms freshly checked; page says updated 2026-11-26, personal/research use only, no NSE/BSE exchange licence, MIT covers code not data, and raw-data redistribution is prohibited. Exchange-level reuse rights remain unconfirmed: https://tejhq.dev/data-terms. All results remain `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`. $0 spend; no authorization request, restricted/chargeable access, raw-bar retention, merge/deploy, secrets/DB/security changes or investment execution. Every decision remains `NO_TRADE`. Computational audit is not external human review.

## Decision
**PARTIAL / NOT ACCEPTED. No 100% claim.** Next: reviewed isolated stale-SHA contract repair followed by exact-head CI; retry source status/action retrieval and trigger at most once after a newer date is directly verified; keep historical rights gate and sample thresholds unchanged. Long-horizon acceptance waits for actual maturity.
