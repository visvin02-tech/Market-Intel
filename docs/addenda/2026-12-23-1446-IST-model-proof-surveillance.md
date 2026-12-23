# MarketIntel MODEL-PROOF surveillance — 23 December 2026, 14:46 IST

## Verified engineering evidence

- Latest main commit observed: `723e94e8cecbb81fe2e3a4e30bae3dd859e97d08`.
- Recovery workflow run [#51284897918](https://github.com/visvin02-tech/Market-Intel/actions/runs/51284897918), run #1088, head branch `main`, failed. Barrier jobs 1 and 2 each ran 221 tests with one failure. Barrier 3 compiled, imported and checked required API paths successfully, but the full suite had one test failure.
- Exact failure: `tests/test_production_smoke_sha.py::test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes`. It requires deployed SHA `934af443d0e3ccb8f1d91471351f53c76b9bcfa5` to appear literally in `EXPECTED_APP_SHA`, while workflow expression is event-aware: PR event uses old SHA `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`; other events use `github.sha`. This is a brittle test assertion, not evidence that the live service is unhealthy. The final aggregator correctly received false from each failed validation job; the aggregator is not the root cause.
- Barrier-3 artifact: [diagnostics](https://github.com/visvin02-tech/Market-Intel/actions/runs/51284897918/artifacts/17642965716), artifact SHA-256 `51b55abd7cff6ccd4a33331be8071a9f6a6ba22685ef5ed2f976bb08c9f31b1d`. Extracted test summary: 1 failed, 221 passed; compile=0, import=0, tests=1, api=0.
- PR #171 proposes correcting the stale SHA test, but remains draft/unmerged. PR #168 and #169 remain open; PR #170 remains draft. PR #155 is closed/merged. No merge or deployment was performed.

## Shadow and statistical evidence

- `data/shadow/latest_run.json`: last recorded run 2026-12-20 20:18:54 UTC; latest source trading date 2026-12-18; 350 events (120 forecasts, 220 gate audits, 10 settlements); zero new events; no fetch errors in that historical run.
- `data/shadow/independent_audit.json`: PASS_LEDGER_INTEGRITY; 350 events; zero hash errors; zero reconstruction mismatches; ledger SHA-256 `c6ff76218345da3a4b1bd6dcf6d568c6b2d95c459ae095a255b8d616dd38c12f`. This audit checks ledger structure only, not predictive accuracy; external human review NOT_PERFORMED.
- `data/shadow/challenger_scorecard.json`: zero matured candidate forecasts; 48 predeclared comparisons; zero date clusters; directional accuracy, balanced accuracy, confidence intervals and forecast skill are NOT_TESTED / null. Do not report 0% accuracy; denominator is zero.
- Trigger file unchanged: `initial-shadow-run-2026-12-16`, blob SHA `7ec4fd2981cb4b8ebe0c358272a8da156a6cc970`.
- Direct status endpoint [api.tejhq.dev/v1/status](https://api.tejhq.dev/v1/status) was inaccessible in this run. No new source date or corporate-action completeness verified; no trigger or settlement performed.

## Data rights and historical validation

TejHQ terms revision 2026-11-26: [terms](https://tejhq.dev/data-terms). The MIT licence covers code, not exchange-derived data; TejHQ states it holds no NSE/BSE/NSE Indices licence. Personal research is permitted under TejHQ terms, but exchange rights remain unconfirmed; raw data cannot be redistributed. Free Hugging Face dataset: [tejhq/indian-markets](https://huggingface.co/datasets/tejhq/indian-markets), through the end of the month before last. Paid latest-close bulk access excluded.

Main historical workflow still limits push trigger to the research branch. No completed historical tournament artifact or independently recomputed scorecard was verified in this run. Top-50 scenario matrix, Jan–Jun to July strict forward test, per-symbol/month/regime accuracy, date-cluster bootstrap, Holm correction and full portfolio economics remain NOT TESTED.

## Acceptance matrix

| Gate | Status | Evidence |
|---|---|---|
| Main recovery full suite | FAIL | Run #51284897918; one stale-SHA assertion |
| Shadow ledger integrity | PASS | `independent_audit.json`, 350 events |
| Prospective predictive accuracy | NOT TESTED | 0 matured candidate forecasts |
| Main shadow workflow activation | BLOCKED | Main absent from push branch filters |
| Historical tournament | NOT TESTED | No verified completed artifact |
| Top-50 scenario matrix | NOT TESTED | No scenario outputs |
| 126/252-session maturity | NOT PROVEN | Unmatured horizons remain blocked |
| External human review | NOT PERFORMED | No independent reviewer |

All outputs remain PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED. Every decision remains NO_TRADE. No spending, restricted data, secret access, rights changes, merge, deployment or investment execution.

## Next actions

1. Verify PR #171 exact-head CI and ensure it removes only the brittle test assumption, not runtime release identity/ancestry checks.
2. Review PR #170 workflow activation; do not bypass rights gate.
3. Run historical tournament only under existing personal-research boundary, with raw data ephemeral and deleted before artifact upload.
4. Independently recompute derived outputs; keep scenario cells NOT TESTED until evidence exists.
