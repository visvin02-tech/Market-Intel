# 2026-12-20 22:42 IST — MODEL-PROOF surveillance

## Repository and deployment verification

- Research branch exists: `research/model-proof-framework-2026-12-16`.
- Last independently documented exact research head remains `ae9a162c19a873fa36a163ca7cf06700d1ea35ed`; documented base/main SHA is `62c1b52488922173495cfd00c9edd06d38bdc3e2`. No merge or deployment was performed.
- Historical tournament workflow run `50642670113` completed SUCCESS at the research head. Its `core-eod-holdout` job passed bounded dependency, environment, compile and 9 targeted tests. The source-rights check passed with `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; actual external EOD collection and strict 2025–2026 holdout were SKIPPED. Artifact `17372314749` is 816 bytes, SHA-256 `dbf3ed90ce71a180fe22486062bed9900083c0abe50a82165aa1dc4d62e5d0ba`; it is rights/environment evidence only, not historical performance evidence.
- Recovery workflow `50642670140`: barriers 1, 2, 3 and final status all completed SUCCESS.
- Render forecast engine service `srv-dcai65p7lnhs73bkr7ng`: latest deploy `dep-dce26ogn74is738pe56g` remains LIVE at exact deployed commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`. No research branch code was deployed.
- Render main application service `srv-dc7rcbvlk1mc73fk1j1g`: latest listed deploy `dep-dcfrpi6gekts73e5vq40` remains LIVE at `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`. No secrets or environment values were read.

## Prospective shadow and accuracy

- Ledger blob SHA `b0acedac7f0824c503040211e39ae280da1e946a`: 350 events, comprising 120 FORECAST, 220 GATE_AUDIT and 10 SETTLEMENT events. The ledger has not changed during this check.
- `latest_run.json` blob SHA `fc2aefd00bcd3d57342e504faf45212f41b46501`: latest recorded trading date `2026-12-18`; latest run completed `2026-12-20T12:23:02.783588Z`; exact deployed engine pin unchanged; raw market data persistence false; rights label `PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED`.
- Candidate scorecard is now present at blob SHA `df5c7340456d4af84aebcf594d08349082f2f6b4`. It records 0 candidate forecasts with matured settlements and 48 comparisons as NOT TESTED. The 10 existing settlements match older 16 December legacy forecasts without candidate probability payloads. The 60 candidate forecasts were frozen on 18 December and have not yet reached their first one-session settlement date. This is a maturity gap, not evidence of a forecast-ID mismatch. Do not backfill or cross-attach settlements.
- Candidate directional accuracy is N/A (0 eligible matured candidate forecasts); Brier skill, log loss, calibration and ROC-AUC for the new candidate cohort are not yet calculable. The current scorecard does not yet emit the full mandatory directional-accuracy schema (numerator/denominator, coverage, abstentions, balanced accuracy and per-class precision/recall) for zero-sample cells; this remains a reporting-code gap to address before any matured results are presented. No percentage is to be invented.
- The 21/60-session deployed validation-fold defect remains open; 126/252-session prospective results remain diagnostic and will not mature by the deadline. Sector/index strata and full portfolio economics remain NOT TESTED. External human review remains NOT PERFORMED.

## Source status and rights

- Fresh public lookup confirmed TejHQ's documentation says the keyless API exposes OHLCV, snapshots, actions and status; adjusted-price endpoints require a free key, while whole-file bulk downloads to latest close require paid Retail/Pro access. The public Hugging Face dataset ends at the month before last. Its data is not covered by the repository MIT code licence; TejHQ states it has no NSE/BSE exchange licence and leaves exchange reuse rights to the user. TejHQ data terms were last updated 2026-11-26. Evidence: https://huggingface.co/datasets/tejhq/indian-markets/blob/main/README.md ; https://tejhq.dev/docs ; https://tejhq.dev/data-terms .
- Direct web retrieval of https://api.tejhq.dev/v1/status failed in this run. Therefore no newer trading date was established, no trigger file was changed, and no new shadow workflow was triggered. Do not infer that the action feed is empty. The last recorded source date remains 18 December pending a successful status/action check.
- NSE/BSE official market-data vending pages identify EOD/historical data as subscription products; public disclosure access does not establish an unrestricted historical price feed. No rights-cleared, no-cost alternative suitable for this Indian equity price tournament was established in this run. Evidence: https://www.nse.in/static/nse-data-and-analytics/data-information-vending ; https://www.bseindia.com/downloads1/Information_Products_Pricing_Sheet.pdf .

## Acceptance

- CI / bounded engineering checks: PASS for the listed runs only.
- Shadow ledger integrity: prior independent audit PASS_LEDGER_INTEGRITY (350 events, zero errors); this is structural integrity, not predictive accuracy.
- Historical predictive superiority: NOT PROVEN; strict holdout BLOCKED by the unchanged rights gate.
- Prospective candidate accuracy: NOT YET MATURED / NOT TESTED.
- Full scenario matrix, market-regime and sector coverage: NOT TESTED where verified labels or data are absent.
- Trading economics: NOT TESTED as a complete chronological portfolio simulation.
- External human review: NOT PERFORMED.
- Spend: $0. Data rights: PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. No credentials, authorization request, rights-gate override, raw-data artifact, merge, production deploy or execution. Every decision remains NO_TRADE.

## Next actions

1. On the next successful TejHQ status/action check, compare the published trading date to the ledger and trigger at most once for a genuinely new date.
2. Let the 18 December one-session candidate forecasts mature only after complete price and corporate-action evidence is available; append settlements, never rewrite forecasts.
3. Update the scorecard schema to emit mandatory accuracy fields and per-symbol/horizon coverage, with null/N/A and LOW_POWER labels when sample sizes are insufficient; test independently before scoring.
4. Keep historical holdout blocked unless rights are independently resolved without changing authorization flags or incurring spend.
5. Preserve the deployed engine pin and keep PR #155 unmerged/un-deployed.
