# MarketIntel model-proof surveillance — 2026-12-23 16:43 IST

## Scope and safety
Read-only surveillance of the model-proof programme. No spend, paid access, extra NSE authorization, restricted data access, raw-bar persistence, data-rights changes, secret changes, merge, deployment, database migration, trade, broker order or IPO application. All decisions remain `NO_TRADE`. Derived evidence remains `PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED`.

## Repository and release state
- Correct connected repository: [visvin02-tech/Market-Intel](https://github.com/visvin02-tech/Market-Intel). The similarly named public `argishh/MarketIntel` repository returned by generic web search is not the project repo and was not used for programme evidence.
- PR #155 is merged (merge recorded 2026-12-21). PR #168 and #169 remain open; #170 and #171 remain draft; #172 remains a draft documentation PR. No PR was merged in this run.
- Current main application Render service `marketintel-v12-o4qc` is live at commit `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` (deploy `dep-dckcbg56e07s73fj0r9g`; last updated 2026-12-23 10:14:55 UTC).
- Forecast engine `marketintel-forecast-engine` remains live at `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636` (deploy `dep-dce26ogn74is738pe56g`). Research endpoint remains live at `1205f3dc69629eb9095812a8f9da2e5f853024ce` (deploy `dep-dcidhitbedkc73ego4q0`). No new deployment was triggered.
- Latest main commit visible from GitHub commit search at start of this check was `b474c81c533ee3ff9cbb84ad2e57ff66f454f35b`, the 15:40 IST documentation pointer.

## CI / release gate
- Latest main recovery run found in this check: run `51284897918` (#1088), head `723e94e8cecbb81fe2e3a4e30bae3dd859e97d08`, conclusion **FAILURE**. All three barrier jobs completed successfully, but the final status aggregator failed. The prior logbook diagnosis identifies the remaining failure as the brittle literal deployed-SHA assertion in `tests/test_production_smoke_sha.py`; PR #171 is intended to correct the test without weakening runtime SHA/ancestry checks.
- PR #171 associated checks: three-barrier recovery run `50962099202` succeeded, forecast service smoke `50962099205` succeeded, IPO smoke `50962099177` succeeded, but live production acceptance smoke `50962099184` failed at the read-only production deployment verification step. PR #168 is the related event-aware SHA / retry correction. Neither PR is merged.
- PR #170 remains draft. Main-branch activation for model-proof shadow and historical workflows remains unverified; no evidence in this run that the historical tournament has executed from main.

## Prospective shadow ledger and scorecard
- `data/shadow/latest_run.json` still records latest trading date **2026-12-18**, completion `2026-12-20T20:18:54Z`, 10/10 requested symbols loaded, zero fetch errors in that recorded run, zero new events appended and zero gate audits appended. No new shadow run was recorded.
- Ledger: 350 events = 120 forecasts + 220 gate audits + 10 settlements. Independent structural audit: `PASS_LEDGER_INTEGRITY`, zero hash errors, zero input reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit validates ledger integrity only; it does not certify prediction accuracy.
- Challenger scorecard: 0 matured candidate settlements, 0 eligible directional forecasts, 0 date clusters. Directional accuracy, balanced accuracy, MCC, Brier, confidence intervals and bootstrap are **NOT TESTED**; no percentage can be claimed.
- Supplemental diagnostic gate-audit rows are not matured prospective settlements. They include very small, unauthenticated samples: at 252 sessions, 10 OOS observations with 1/10 directional accuracy (10%), Brier 0.3791 versus base-rate 0.2788, ROC-AUC 0.04 and return MAE 0.3487 versus zero-baseline MAE 0.2912; status LOW_POWER_NOT_PROVEN and fail/inconclusive. At 126 sessions, 20 OOS observations show 50% raw accuracy, but remain LOW_POWER_NOT_PROVEN and unauthenticated. At 60 sessions, one diagnostic reports 60% on 20 OOS observations, but the official deployed gate rejects the input for insufficient fold/test observations. These are exploratory diagnostics, not acceptance evidence or proof of skill.
- Deployed engine still lacks the verified market/sector/macro/fundamental factor inputs listed in the prior audit; caller-supplied OHLCV remains unauthenticated. The 21/60-session test-fold-size defect remains unresolved; do not lower minimum sample thresholds.

## Data source and rights
- TejHQ terms page currently reports revision **2026-11-26**. It restricts this dataset to personal use, prohibits raw-data redistribution, and states TejHQ has no NSE/BSE exchange licence; exchange-level rights remain unconfirmed. Sources: https://tejhq.dev/data-terms and https://huggingface.co/datasets/tejhq/indian-markets .
- Current TejHQ docs describe the free keyless endpoints as EOD OHLCV, snapshots, corporate actions and status. They do not provide live intraday/opening quotes or official NSE Indices values. The public status endpoint `https://api.tejhq.dev/v1/status` could not be opened in this run. Therefore the current source trading date and corporate-action-feed freshness remain **NOT VERIFIED**. No action/no-corporate-action inference, trigger update or settlement was made.
- The opening-directional-accuracy requirement cannot be scored from the present record: the source is EOD, no verified current-session opening snapshot was available, and the ledger/scorecard contains no matured eligible forecasts for this metric. Historical opening-gap testing would require frozen pre-open forecasts and verified open/previous-close values from the same source session. Mark **BLOCKED / NOT TESTED**, not zero accuracy.

## Acceptance matrix
| Gate | Status | Evidence / reason |
|---|---|---|
| PR #155 model-proof framework | PASS (merged) | GitHub PR #155 merged 2026-12-21 |
| Main Render application identity | PASS (identity only) | Live commit `934af443...`; not equivalent to model acceptance |
| Forecast engine identity | PASS (identity only) | Live commit `5ec59e3...` |
| Recovery CI | FAIL / OPEN | Main run #1088 aggregator failed; PR #171 fix unmerged |
| Live production smoke | FAIL / OPEN | PR #171 associated run #552 failed read-only deployment verification |
| Shadow ledger integrity | PASS | 350 events; zero hash/reconstruction errors |
| Prospective directional accuracy | NOT TESTED | 0 matured candidate settlements / 0 eligible forecasts |
| Historical tournament | NOT TESTED | No current historical tournament result found |
| Top-50 monthly and Jan–Jun → July forward scenarios | NOT TESTED | No verified scenario artifact found |
| Regime/event strata, bootstrap and Holm family | NOT TESTED | No adequate labelled dataset / scored pack |
| Portfolio economics | NOT TESTED | No complete chronological, costed portfolio simulation |
| 126/252-session prospective maturity | NOT PROVEN | Outcomes not matured |
| Opening-gap directional accuracy | BLOCKED / NOT TESTED | No live intraday source and no eligible pre-open frozen forecasts |
| Exchange-level data rights | BLOCKED | TejHQ has no exchange licence; rights unconfirmed |
| External human review | NOT PERFORMED | No independent reviewer evidence |

## Next actions
1. Resolve PR #168/#171 through exact-head checks and normal approval; do not merge automatically.
2. Review PR #170 and verify main-branch workflow activation before attempting any source trigger.
3. Retry TejHQ status on the next scheduled check; only trigger once for a verified new trading date and only within the private personal-research boundary.
4. Run the historical tournament only after workflow activation and rights gate permit it; keep raw bars ephemeral and delete before artifact publication.
5. Preserve all minimum sample/power gates. Do not claim accuracy until eligible forecasts mature and independently recomputed metrics exist.
6. Keep 126/252-session and external human review blocked until genuinely complete.

