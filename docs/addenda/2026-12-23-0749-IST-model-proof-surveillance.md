# MarketIntel MODEL-PROOF surveillance — 23 December 2026, 07:49 IST

## Verified engineering state

- PR #168: head `0630a3101e4b8b81dce247b73151c3a74489079c`; five exact-head workflows passed: recovery 50744915825, forecast smoke 50744915834, production acceptance 50744915840, IPO smoke 50744915864, release gate 50744915957. PR remains open/unmerged; no review submissions were found.
- PR #169: head `c1f21d02fd418462641a87742cfa098a622ba0e9`; forecast CI runs 50800500661 and 50800500804 passed. Chronological Platt calibration remains unmerged and undeployed. Calibration does not establish directional skill.
- PR #170: draft, head `67012dc59d8abbbf64ce32714352b40afc6fcb54`. Production acceptance run 50878844639 failed because it waited for stale expected SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, while live Render health returned `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`.
- PR #171: draft, head `4c59c94715e1b5981806d35b65bbd9084b0e6bfe`. Production acceptance run 50962099184 failed for the same stale SHA expectation. No unchanged reruns.
- Both main workflow files still restrict push triggers to `research/model-proof-framework-2026-12-16`; main activation remains blocked pending PR #170.

## Historical tournament distinction

PR #161 workflow run 50220716628 reports job SUCCESS, but the strict 2025–2026 EOD collection/evaluation step was SKIPPED after the rights approval check. Its 816-byte artifact is metadata only (SHA-256 `df26249c3a57f9577b44ff61a90b852f492371b4437c234da1704ff4e2b15833`). This is not a completed historical tournament and supplies no model accuracy evidence. The PR notes the inspected sample is exploratory, 20 stocks, no cost-aware portfolio simulation and no prospective confirmation.

## Shadow and data

Latest main `data/shadow/latest_run.json`: source date 2026-12-18; completed 2026-12-20T20:18:54Z; 350 events (120 forecasts, 220 gate audits, 10 settlements); 0 new events; prior ledger status VALID. Candidate matured outcomes 0/120; prospective accuracy N/A. The first ledger records show official engine abstentions/failures; the 21-session gate rejected insufficient fold observations/target classes. No new settlement or audit was performed.

TejHQ status endpoint retry on 23 Dec remains inaccessible via web. No newer trading date/action completeness established; no trigger changed. Terms revision 2026-11-26: personal research use only, no raw redistribution, no NSE/BSE/NSE Indices licence. Source URLs: https://api.tejhq.dev/v1/status ; https://tejhq.dev/data-terms ; https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md . Exchange-level rights remain independently unconfirmed; latest-close bulk endpoint is paid and excluded. PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Render

- Forecast engine LIVE: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, deploy `dep-dce26ogn74is738pe56g`.
- Main app LIVE: `934af443d0e3ccb8f1d91471351f53c76b9bcfa5`, deploy `dep-dckcbg56e07s73fj0r9g`.
- Research endpoint LIVE: `1205f3dc69629eb9095812a8f9da2e5f853024ce`, deploy `dep-dcidhitbedkc73ego4q0`.

## Acceptance matrix

| Gate | Status |
|---|---|
| PR #168 exact-head CI | PASS |
| PR #169 forecast CI | PASS |
| Render deployment identities | PASS |
| PR #170/#171 production acceptance | FAIL — stale expected SHA |
| Main shadow/historical workflow activation | BLOCKED |
| Historical real-data tournament | BLOCKED — rights gate; PR #161 collection skipped |
| Independent statistical recomputation | NOT TESTED |
| Top-50 scenario and untouched holdout | NOT TESTED |
| Bootstrap/Holm and full portfolio economics | NOT TESTED |
| Predictive superiority | NOT PROVEN |
| 126/252-session prospective maturity | NOT PROVEN |
| External human review | NOT PERFORMED |

The independent computational scripts are not an external human review. All decisions remain NO_TRADE. No spending, production deployment, rights change, credential request, or live execution occurred. Next: fix stale-SHA logic on PR #170/#171 and obtain approved review; preserve the rights gate; do not claim prediction acceptance without the required untouched, paired, adequately powered evidence.
