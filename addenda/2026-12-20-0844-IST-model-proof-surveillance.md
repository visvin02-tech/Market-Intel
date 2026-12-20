# 2026-12-20 08:44 IST — scheduled MODEL-PROOF surveillance

## Evidence captured

- Public TejHQ terms were freshly retrieved at https://tejhq.dev/data-terms; page says updated 2026-11-26. Terms state personal research/backtesting/paper use is permitted by TejHQ, raw dataset/API responses may not be published or redistributed, and TejHQ holds no NSE/BSE/NSE Indices licence; exchange terms apply independently. Status: RIGHTS BOUNDARY CONFIRMED; EXCHANGE RIGHTS UNCONFIRMED.
- Fresh Hugging Face dataset README/tree inspection: https://huggingface.co/datasets/tejhq/indian-markets and https://huggingface.co/datasets/tejhq/indian-markets/tree/main. README states public parquet mirror is current only through the end of the month before last; adjusted prices, actions, symbol history and universe trees exist. Free API key unlocks adjusted/symbol endpoints, but no key was requested. No raw data downloaded or persisted.
- Direct https://api.tejhq.dev/v1/status retrieval attempted in this run and failed through the available web retrieval route. Therefore current source trading_date and action-feed completeness are NOT VERIFIED. Repository latest_run.json remains dated 2026-12-16. No trigger update and no settlement were made; trigger.txt remains initial-shadow-run-2026-12-16 (blob SHA 7ec4fd2981cb4b8ebe0c358272a8da156a6cc970).
- latest_run.json blob SHA 9eea92aa4c0399a0b6378390a1f0d852a0ffd668; it records engine commit 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636, model hash ee4264a1408e5ae48f538e8806bc786e3817bd78ff6e6ace808ef1c4a91315f7, 60 forecasts, 160 gate audits, 220 events, zero settlements, ledger audit VALID, zero audit errors, and raw_market_data_persisted=false. Ledger blob SHA recorded in prior evidence: 3852cd87733eba6c889f1b343d89709bb49e63f7. The independent shadow audit verifies ledger/event integrity only, not predictive accuracy or external acceptance.
- Frozen forecast records preserve the deployed engine commit and event/input hashes. The 21-session official gate entry records HTTP 422 for insufficient fold observations or target classes; 126/252 are not deployed API outputs. Every decision remains NO_TRADE.
- GitHub commit bba77d21650a4c16c0501767a66fead432623f27 is the last previously verified documentation commit. A push-event workflow lookup for that commit returned no workflow runs. This run did not obtain a trustworthy PR #155 head SHA from the branch-search response; therefore exact-current-head CI status is NOT VERIFIED. Prior exact-head 7/7 results remain historical evidence only, not asserted for a later head.
- Render deploy lists freshly inspected. Research endpoint deploy dep-dcidhitbedkc73ego4q0 is LIVE at 1205f3dc69629eb9095812a8f9da2e5f853024ce. Forecast engine deploy dep-dce26ogn74is738pe56g is LIVE at pinned 5ec59e3fe2bdebb43c0f015242fbcf5c701e5636. Main app deploy dep-dcfrpi6gekts73e5vq40 is LIVE at 8cb3cd113dd94df99a8ac8cf12649f8c6135974d. No deploy, config, secret, database or security changes.
- Current public-source findings: TejHQ terms and dataset README are cited above. These sources do not independently resolve exchange rights. No RBI/OGD/FRED series was admitted as a price/index substitute in this run.

## Acceptance

- Engineering: prior exact-head 7/7 workflow PASS is historical; exact current PR head CI NOT VERIFIED.
- Historical adjusted-price holdout: BLOCKED; the workflow's rights approval flag remains false in prior verified records. No collection/holdout result is claimed.
- Predictive superiority: NOT PROVEN; no independently recomputed accepted historical scorecard.
- Shadow ledger integrity: PASS per latest_run.json, 220 events, zero errors; this is not accuracy certification.
- Shadow freshness and corporate-action feed: BLOCKED / NOT VERIFIED; no trigger or settlement.
- Portfolio economics and sector/index tests: NOT TESTED.
- 126/252-session prospective outcomes: NOT MATURED / NOT PROVEN.
- External human review: NOT PERFORMED.

Next action: retry TejHQ status/action availability on the next scheduled run; verify current PR head and exact-head workflows; keep rights gate closed; do not settle or trigger without verified source date and complete action data. Residual risks: exchange rights unresolved, source freshness unavailable, historical holdout unexecuted, statistical edge unproven, and no external reviewer.
