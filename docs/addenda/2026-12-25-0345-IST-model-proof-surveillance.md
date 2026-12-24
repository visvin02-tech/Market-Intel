# MarketIntel MODEL-PROOF surveillance — 2026-12-25 03:45 IST

## Scope and safety
Research/shadow only. $0 spend. No credentials requested, no paid/restricted data, no raw market bars persisted, no merge/deployment, no live trade or IPO execution. Every decision remains NO_TRADE. All TejHQ-derived evidence is PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; exchange rights remain independently unconfirmed.

## Repository and workflow inspection
- Main HEAD at inspection: `b8ab66f87f69d611c6a1dcb49f64ed2b3c9eddd5` (commit timestamp 2026-12-24 21:20:10 UTC; prior 02:49 IST surveillance documentation).
- PR #170 remains OPEN, DRAFT, mergeable=true; head `67012dc59d8abbbf64ce32714352b40afc6fcb54`. Its diff adds `main` to the push branch filters in both model-proof workflows. It is a plausible minimal correction but remains unmerged; no authorization to merge was inferred.
- Main shadow workflow file `.github/workflows/model-shadow-validation.yml`, blob SHA `c6b884c724d925b1f1fd7d61c485e54c66908e1c`, still has only `research/model-proof-framework-2026-12-16` under push.branches and workflow_dispatch; no schedule.
- Main historical workflow file `.github/workflows/model-proof-historical-tournament.yml`, blob SHA `21fd280a12bd1c1b7d35b9b4e8b1acaba9643dc4`, same research-only push filter and workflow_dispatch; no schedule.
- PR #171 (stale production smoke SHA correction) remains open; PR #169 (calibration) and other research PRs remain open. No PR was merged or closed.
- Latest Actions listing shows scheduled source refresh run `51672727921` on main SHA above, SUCCESS (2026-12-24 21:47:09 UTC). This is not either model-proof workflow and does not establish a fresh shadow or historical tournament run. Workflow-specific API listing was not accessible in this inspection, so no newer model-proof run is claimed.

## Shadow ledger and scorecard
- `data/shadow/latest_run.json` blob SHA: `aab983901ed5c4088eb8d8d913a0fb9ad6e5b30e`.
- Recorded source/latest trading date: 2026-12-18; last run completed 2026-12-20 20:18:54 UTC.
- Recorded ledger audit: VALID, 350 events = 120 FORECAST + 220 GATE_AUDIT + 10 SETTLEMENT; zero recorded errors; new events appended 0; gate audits appended 0; symbols loaded 10/10; raw_market_data_persisted=false.
- `data/shadow/challenger_scorecard.json` blob SHA: `579bdfa624cecb070b95f1cb8b6fd1e4b2af4263`. Candidate matured settlements 0; predeclared family 48; eligible forecasts 0; date clusters 0; directional accuracy and confidence intervals null; bootstrap NOT_TESTED. Therefore no challenger accuracy percentage is reportable. Existing candidate probability abstentions are not successful/failed directional calls and are not an accuracy denominator.
- Ledger JSONL blob SHA: `b0acedac7f0824c503040211e39ae280da1e946a`. Individual events include immutable forecast records and NO_TRADE / shadow-only status. No fresh independent ledger audit or settlement was executed in this cycle; prior VALID record is carried forward, not re-certified.

## Render deployment identity
Read-only service/deploy inspection:
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`; LIVE deploy `dep-dce26ogn74is738pe56g`, exact deployed SHA `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`; LIVE deploy `dep-dckcbg56e07s73fj0r9g`, SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`; prior LIVE deploy SHA `1205f3dc69629eb9095812a8f9da2e5f853024ce` (service configuration read; current deploy list not refreshed this cycle).
- No environment values or secrets were accessed. No deployment action taken.

## Current source and rights check
- TejHQ API documentation and data terms were rechecked. Keyless routes include raw OHLCV, snapshots, corporate actions and status. Adjusted prices, delivery and symbol-history endpoints require a free API key; paid tiers remain excluded. Hugging Face history is delayed to the end of the month before last. TejHQ states it has no NSE/BSE/NSE Indices licence and that MIT covers code, not data.
- Sources: https://tejhq.dev/docs ; https://tejhq.dev/data-terms (terms last updated 2026-11-26); https://tejhq.dev/keys ; https://huggingface.co/datasets/tejhq/indian-markets
- Direct read of https://api.tejhq.dev/v1/status was attempted again and failed through the available retrieval route. Search results/documents describe the endpoint but do not disclose its current response payload. Source trading_date therefore remains unverified. No trigger.txt update or shadow dispatch was made; no inference that actions are absent.

## Acceptance matrix
- Repository/deployment identity: PASS for read-only identities above.
- Workflow activation on main: BLOCKED pending PR #170 review/approval.
- Current source trading date: BLOCKED (direct status payload unavailable).
- Prospective ledger integrity: prior recorded PASS; fresh audit NOT RUN.
- Prospective predictive accuracy: NOT PROVEN (0 matured eligible challenger forecasts).
- Historical tournament and scenario matrix: NOT TESTED this cycle; no accepted current tournament artifact reviewed.
- Opening-gap accuracy: NOT TESTED (no verified pre-open predictions plus verified current open/previous close pair).
- 126/252-session prospective outcomes: BLOCKED pending maturity.
- Portfolio-level economic simulation: NOT ACCEPTED.
- Independent computational recomputation: NOT RUN this cycle.
- External human review: NOT PERFORMED; computational scripts do not constitute human certification.

## Next actions and residual risks
1. Keep PR #170 unmerged pending explicit approval; if approved, verify exact head and CI before merge. Its two-line branch-filter correction does not add hourly scheduling; hourly automation remains a separate requirement.
2. Retry status retrieval next cycle; only update trigger.txt once for a verified new trading_date, using current blob SHA. Never trigger duplicate dates.
3. Do not use raw OHLCV as adjusted total returns. No adjusted dataset is available under the currently authorized no-credential constraint; historical total-return tournament stays blocked unless a genuinely permitted adjusted source is established.
4. Do not report accuracy until matured outcomes and denominators exist. Keep long horizons blocked.
5. Record all derived metrics and hashes only. Keep all decisions NO_TRADE.

