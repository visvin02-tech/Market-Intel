# MarketIntel MODEL-PROOF — 2026-12-18 22:44 IST run review

## Scope and controls
Read-only GitHub/Render verification, CI log inspection, shadow-ledger inspection, and public source/terms screening. No data collection, credentials, rights approval, code changes to forecasting logic, deployment, merge, spend, or trading. All work remains PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED; every decision NO_TRADE.

## Repository and current-head execution
- PR #155: OPEN, UNMERGED; branch `research/model-proof-framework-2026-12-16`; exact head `b496b8be98f4036afa151fd7610a46359292339b`; PR base SHA `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- The current main README fetch resolved to blob SHA `914e418e68ecc0fff786a033f68dbbd4ed8f18e1`. PR base is therefore not the current main tip observed in this check; no rebase or merge performed. The compare API returned 404 for the supplied SHA pair, so ahead/behind status was not independently established.
- Exact PR-head pull_request runs on commit `b496b8be98f4036afa151fd7610a46359292339b`: 50335636585 (three-barrier recovery), 50335636136 (forecast service smoke), 50335636134 (model-proof tests), 50335636042 (production acceptance smoke), 50335635990 (IPO V2 tests), 50335635973 (IPO pre-listing smoke), 50335635971 (public-source tournament). All completed SUCCESS.
- Model-proof job 155274744543 log explicitly shows `21 passed in 2.28s`.
- Public-source job 155275106816 log explicitly shows `9 passed in 0.08s`; then rights gate observed `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`, wrote `BLOCKED_DATA_RIGHTS_REVIEW`, and skipped all external collection. Artifact 17244102267, 816 bytes, SHA-256 `e351b4acaa22120b3794af871c73d9ba9d553842009008001d839f5920324f54`. This is a gate-status artifact, not a new market sample.
- Historical tournament run 50265988758 remains the full executed historical sample. Derived-only artifact 17213228044 SHA-256 `d6193cb66dc571a54ed1beaf90eac2c122bb00dc593e6a1d7befa104c8e81278`; raw cache removed before upload. Historical workflow was not rerun because there is no newly authorized adjusted-price input and repeating the same fixed-revision tournament would not add evidence.

## Render deployments
- Research endpoint service `srv-dcidcj7lot8c73adfa8g`: latest live deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`, free plan, branch `research/authenticated-continuous-ingestion-2026-12-18`.
- Forecast engine service `srv-dcai65p7lnhs73bkr7ng`: latest live deploy `dep-dce26ogn74is738pe56g`, exact pinned commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, free plan.
- Main application service `srv-dc7rcbvlk1mc73fk1j1g`: latest live deploy `dep-dcfrpi6gekts73e5vq40`, commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, free plan.
- All three service configurations expose `0.0.0.0/0`; the research endpoint ingress review remains open. No network settings changed. No secrets/environment values inspected.
- The deployed forecast engine remains pinned to its exact deployed SHA; no branch-head code treated as deployed.

## Prospective shadow ledger
- `latest_run.json`: source date 2026-12-16, 60 forecasts, 160 gate audits, 0 settlements, 220 events; source TejHQ keyless EOD API; raw data persistence false; rights status PERSONAL_USE_ONLY / EXCHANGE_RIGHTS_UNCONFIRMED.
- `shadow_predictions.jsonl` contains 220 events. Stored independent audit: PASS_LEDGER_INTEGRITY, zero errors, zero reconstruction mismatches, zero settlements; ledger SHA-256 `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. This run inspected the stored audit; did not rerun the audit script.
- `trigger.txt` remains `initial-shadow-run-2026-12-16`.
- Direct web open of `https://api.tejhq.dev/v1/status` failed with an inaccessible endpoint response. No current trading date was established; no trigger, forecast, or settlement was written. Do not infer no corporate actions from unavailable status/action feed.

## Historical scorecard and known diagnostic
- Existing 252-session candidate gate audit: 4,207 bars, 2 folds, 10 OOS forecasts, ROC-AUC 0.04, Brier 0.3791 vs zero/prior baseline 0.2788, balanced accuracy 0.10; regression MAE 0.3487 vs zero baseline 0.2912; R² -0.418. Simplified long-only diagnostic: -80.2% vs same-origin buy-and-hold -27.9%, 3 trades, 0% after-cost win rate, max drawdown -80.2%.
- Gate checks fail; research power LOW_POWER_NOT_PROVEN. Source/corporate-action adjustments not independently authenticated; simplified simulation omits market impact, taxes, liquidity, borrow and portfolio constraints. This is diagnostic, not confirmatory proof.
- Candidate ablations (unweighted vs balanced logistic, prior correction, chronological calibration, nonlinear challenger) remain NOT TESTED in an evidenced controlled run. Current 2022+ historical holdout has been inspected and cannot be relabelled untouched confirmatory data.

## Fresh public source and rights screening
- TejHQ terms page currently reports revision 2026-11-26: personal use includes private research/backtesting/paper shadow; no NSE/BSE/NSE Indices licence; MIT applies to code, not data; raw data redistribution prohibited. Citation/source: https://tejhq.dev/data-terms.
- Current docs distinguish keyless `/v1/ohlcv`, `/v1/snapshot`, `/v1/actions`; a free ₹0 API key adds adjusted prices, delivery and symbol history; Retail-only endpoints include universe/index membership and other extended features. Source: https://tejhq.dev/docs and https://tejhq.dev/keys. User's no-credential/no-authorization instruction remains binding; no key was requested or used. Keyless raw prices do not substitute for adjusted total returns; corporate-action windows must remain excluded unless verified.
- TejHQ's current homepage says its free parquet dataset is current only through the end of the month before last, while the API carries later EOD data. Source: https://tejhq.dev/.
- RBI DBIE is a public statistical dissemination portal (RBI press release 2024-06-21, https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=58132), but dataset-level reuse licence and publication/vintage timestamps were not established in this review; macro feature integration remains NOT TESTED.
- No new data collected and no rights bypass.

## Acceptance matrix
| Gate | Status | Evidence / residual |
|---|---|---|
| Current PR-head deterministic model-proof tests | PASS | 21/21, run 50335636134 |
| Public-source safety tests | PASS | 9/9, run 50335635971 |
| Actual public-source collection | BLOCKED / SKIPPED | Explicit rights gate false; no new observations |
| Historical tournament execution | PASS | Run 50265988758 |
| Historical mechanical independent recomputation | PASS (mechanical only) | Artifact 17213228044; not human certification |
| Statistical superiority | NOT PROVEN | 252-session diagnostic adverse and underpowered |
| Controlled challenger ablations/calibration | NOT TESTED | No evidenced execution |
| Untouched confirmatory holdout | BLOCKED | Inspected historical holdout; fresh forward sample insufficient |
| Shadow ledger integrity | PASS (stored audit) | 220 events; SHA above; audit not rerun this check |
| Shadow freshness / new trading-date trigger | BLOCKED | status endpoint inaccessible; no trigger |
| Shadow settlements | 0 / NOT TESTED | no complete verified adjusted-price/action evidence |
| Sector/index validation | NOT TESTED | no verified index series rights/vintage contract in current route |
| Full portfolio economics | NOT TESTED | prior simplified diagnostic is not full portfolio simulation |
| External human review | NOT PERFORMED | computational audit only |
| Long-horizon prospective outcomes | NOT MATURED / NOT PROVEN | cannot mature by deadline without sufficient elapsed sessions |
| Product/data rights clearance | NOT CLEARED | personal research only; exchange rights unconfirmed |

## Next actions
1. Preserve exact deployed engine pin and research-only boundary.
2. Run controlled ablations only on chronological development folds, with training-only calibration and identical paired rows; do not touch the inspected holdout for selection.
3. Confirm any future source date before a single daily trigger; require complete action/adjusted-price evidence before settlement.
4. Re-execute independent scorecard and ledger audits on actual updated artifacts, retaining hashes.
5. Keep the research endpoint ingress exposure documented for a separately approved security review; no configuration changes here.
6. At 28 Dec, publish actual acceptance matrix; long-horizon outcomes remain BLOCKED/NOT PROVEN if not matured.
