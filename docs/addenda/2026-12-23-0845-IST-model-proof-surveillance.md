# MarketIntel MODEL-PROOF surveillance — 23 December 2026, 08:45 IST

## Repository and pull requests

- Repository: `visvin02-tech/Market-Intel`; main HEAD verified as `90ab6ecee1682cc44a16eb3cb918ee9b664cd517` (commit timestamp 2026-12-23T02:20:37Z).
- PR #168 remains OPEN, non-draft, unmerged. Exact head `0630a3101e4b8b81dce247b73151c3a74489079c`; exact-head runs 50744915825, 50744915834, 50744915840, 50744915864 and 50744915957 all SUCCESS.
- PR #169 remains OPEN, non-draft, unmerged. Exact head `c1f21d02fd418462641a87742cfa098a622ba0e9`; exact-head runs 50800500661 and 50800500804 both SUCCESS. Calibration implementation remains unmerged/undeployed; passing CI is not predictive proof.
- PR #170 remains OPEN/DRAFT at `67012dc59d8abbbf64ce32714352b40afc6fcb54`; PR #171 remains OPEN/DRAFT at `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`; PR #172 remains OPEN/DRAFT. No merge, review, or deployment action was taken.
- Current main YAML was fetched directly. Both `.github/workflows/model-shadow-validation.yml` (blob `c6b884c724d925b1f1fd7d61c485e54c66908e1c`) and `.github/workflows/model-proof-historical-tournament.yml` (blob `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`) restrict push triggers to `research/model-proof-framework-2026-12-16`. Main-branch trigger-file pushes therefore do not activate these workflows. No trigger file changed.

## Workflow and ledger state

- Latest main Actions run inspected: post-test health monitor run 51234263914, created 2026-12-23T03:05:28Z, completed SUCCESS at 03:06:15Z; job 158254856501 succeeded. This is a health-monitor job result, not a historical tournament or shadow run.
- Main `data/shadow/latest_run.json` blob SHA `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e` remains dated 2026-12-18, completed 2026-12-20T20:18:54Z. It reports 350 events: 120 forecasts, 220 gate audits, 10 settlement events; 0 new events, 0 gate audits appended; 10/10 symbols loaded; raw data persistence false; trading authorization false. The 10 settlement events must not be represented as 10 matured candidate outcomes.
- Latest-run metadata reports prior structural ledger status VALID with zero errors. No new ledger audit or settlement was run in this check. Candidate matured outcomes remain 0/120; prospective directional accuracy is N/A.
- The first ledger forecast records inspected are for the pinned engine commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`; official gate status is ABSTAIN / FAIL_OR_INCONCLUSIVE. No predictive success is inferred.

## Render deployment identity

- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: latest deploy `dep-dce26ogn74is738pe56g`, LIVE at exact pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: latest deploy `dep-dcidhitbedkc73ego4q0`, LIVE at `1205f3dc69629eb9095812a8f9da2e5f853024ce`.
- No secret or environment-variable values were accessed; no deployment was triggered. Main application current SHA is carried forward from the prior recorded inspection, not freshly verified in this run.

## Data rights and source freshness

- TejHQ terms were freshly retrieved on 2026-12-23; page revision 2026-11-26. The terms state personal use includes private research/backtesting/paper trading, prohibit raw-data publication/redistribution, and state TejHQ has no NSE/BSE/NSE Indices licence. Exchange-level reuse rights remain independently unconfirmed. Source: https://tejhq.dev/data-terms
- The dataset README describes adjusted-price data and symbol-history files, but its free parquet coverage trails the latest close; latest-close bulk downloads are paid-tier. No paid route was used. Source: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md
- Direct `https://api.tejhq.dev/v1/status` retrieval failed again via web open; a separate direct network attempt failed with DNS resolution error. Current source trading_date and action-feed completeness therefore remain BLOCKED. No absence of corporate actions was inferred. No trigger or settlement was created.
- All TejHQ-derived results remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Acceptance state

- PASS: PR #168 and #169 exact-head CI; current main workflow trigger configuration inspected; forecast engine deployment identity; research endpoint deployment identity; prior shadow ledger structural status (carried forward only).
- BLOCKED: automatic main-branch shadow/historical workflow activation; current TejHQ trading-date/action freshness; historical tournament collection under the existing closed rights/authorization gate.
- NOT TESTED this run: fresh independent ledger recomputation; historical scenario matrix; strict Jan–Jun to July forward test; per-symbol/month/regime coverage; untouched confirmatory holdout; paired benchmark inference; date-cluster bootstrap; Holm correction; full cost-aware portfolio simulation.
- NOT PROVEN: predictive superiority; 126/252-session prospective maturity.
- External human review: NOT PERFORMED. Computational audit scripts do not constitute external human certification.
- Known engine defect remains: deployed API max horizon 60 sessions and hard-coded test_size=80 yields insufficient 21/60-session fold origins. Do not weaken minimum sample requirements; keep any fix in a separate research patch and do not deploy.
- All decisions remain NO_TRADE. No live execution, spending, rights-gate changes, merge, deployment, secret access, or raw-data persistence occurred.

## Next action

Continue exact-head read-only review. Keep workflow activation blocked pending approved PR review; do not change the rights gate. Retry TejHQ status/action freshness on the next scheduled check. Only create a new shadow trigger after a genuinely newer source trading_date is verified, and only after workflow activation is approved. Preserve long-horizon outcomes as NOT PROVEN until they mature with complete adjusted price/action evidence.
