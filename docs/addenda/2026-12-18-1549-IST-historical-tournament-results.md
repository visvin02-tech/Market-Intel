# 2026-12-18 15:49 IST — Historical tournament run 41 results

## Execution evidence

- Workflow: [MarketIntel historical model-proof tournament](https://github.com/visvin02-tech/Market-Intel/actions/runs/50265988758), run #41, completed successfully on 2026-12-18.
- Research branch commit: `6b6aaee9cff90d07426500d2efcc8dff7ded7619`; PR #155 remains open and unmerged.
- Exact deployed forecast engine: `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`.
- Exact TejHQ dataset revision: `261894de7299e026e4366ea51e5c622ceedaea62`; downloaded 2026-12-18T09:26:05Z.
- Frozen cohort: 50 symbols dated 2022-01-03; 49 symbols yielded forecast rows. 213,057 derived forecast rows across 1/5/21/63/126/252-session horizons.
- Manifest hash: `2f83eccfbe7f0c900c401093683837057510b38e9f934887636827bb49559893`.
- Artifact: [derived-only evidence pack](https://github.com/visvin02-tech/Market-Intel/actions/runs/50265988758/artifacts/17213228044); ZIP SHA-256 `d6193cb66dc571a54ed1beaf90eac2c122bb00dc593e6a1d7befa104c8e81278`. Individual hashes: scorecard `d7925ee0a9e02c45697329dd9e9e1076420eb7746051e2b6ac880b70539f57ec`; forecasts `93a80788f1fc4e567958c38ba6a19861ac1d2c2f95eb87f1f21e6728934990ea`; manifest `8162544dcb703d8733a5e6973aece59e26cf09a79bc151676ecf24542c3b6231`; independent audit `80ffe4efb7ace2df130cecf72d0c9ad825d86c5f0e565c7fb1a79b1de3472dcd`.
- Job steps 1–8 all completed successfully. Raw cache deletion completed before upload; only scorecard, derived forecasts, manifest and independent audit were published.

## Findings — no predictive superiority

- Tournament status: `EXPLORATORY_NOT_CERTIFIED`; decision `RESEARCH_ONLY`.
- Independent audit: `PASS_MECHANICAL_REPRODUCIBILITY`, 0 errors, 18 groups recomputed, 213,057 rows checked; independently recomputed bootstrap and Holm results. This is computational reproducibility, not a model-accuracy certificate or external review.
- The primary probability head did not beat the zero-return, expanding historical-mean or 20-session momentum baselines on Brier loss at the scored horizons. Mean Brier-loss improvement (positive means MarketIntel better) was negative across scored groups. The 1-, 5-, 21- and 63-session paired intervals versus the baselines are adverse; 63/126/252 have too few date clusters for confirmatory inference (18/9/7 or fewer as reported). Holm-adjusted tests do not establish positive superiority.
- Representative model Brier vs zero-return: 1 session 0.25037 vs 0.25000; 5 sessions 0.25165 vs 0.25000; 21 sessions 0.25789 vs 0.25000; 63 sessions 0.26417 vs 0.25000; 126 sessions 0.26165 vs 0.25000; 252 sessions 0.27872 vs 0.25000. Direction accuracy/MCC and RMSE do not overturn the result.
- Source sectors are unverified, so sector tests NOT TESTED. Official index levels and a true stock buy-and-hold portfolio benchmark are absent, so index validation NOT TESTED. Full portfolio simulation (position sizing, liquidity, turnover, drawdown, taxes, capacity) NOT TESTED. Cost sensitivity is not a portfolio backtest.
- The historical period was previously inspected in earlier programme work; it is exploratory, not an untouched confirmatory holdout. Source publication timestamps are assumed next-session 08:30 IST, not independently observed. Corporate-action and symbol continuity limitations remain.
- Rights: PERSONAL_RESEARCH_ONLY; product clearance false; exchange-level reuse rights UNCONFIRMED. No raw bars persisted in the artifact. TejHQ terms updated 2026-11-26: https://tejhq.dev/data-terms.

## Prospective shadow status at this run

- Branch ledger `data/shadow/latest_run.json` still records trading date 2026-12-16, 60 forecasts, 160 gate audits, 0 settlements, ledger status VALID (220 events; no hash errors). The latest official gate records abstention / input rejection for several horizon diagnostics; every decision remains NO_TRADE.
- The source status endpoint could not be read through the available retrieval surface in this run. Therefore no newer trading date was confirmed, no trigger was written, and no shadow workflow was dispatched. Do not infer that no corporate action occurred. Recheck the exact TejHQ status endpoint on the next run.
- The separate main-branch source-refresh workflow run 50273541524 completed but skipped its adapter refresh because MARKETINTEL_API_TOKEN was missing. This does not supply shadow freshness evidence and no secret was changed.

## Acceptance matrix

- Historical tournament execution: PASS.
- Raw-cache deletion / derived-only artifact publication: PASS.
- Independent computational recomputation and artifact hash capture: PASS.
- Historical predictive superiority: NOT PROVEN (current result is adverse vs simple baselines).
- Untouched confirmatory holdout: BLOCKED / NOT TESTED.
- Sector/index validation and full portfolio economics: NOT TESTED.
- Prospective shadow ledger integrity: PASS as of 2026-12-16; accuracy not yet assessable because no matured settlements.
- Prospective freshness after 2026-12-16: BLOCKED pending direct source-status check.
- Exchange-level data rights / product clearance: BLOCKED.
- External human review: NOT PERFORMED.
- 126/252-session prospective outcomes: NOT MATURED; remain BLOCKED / NOT PROVEN.
- Production deployment, merge, and live trading: NOT AUTHORIZED; NO_TRADE.

Next actions: diagnose why the primary probability head loses to the naive baselines without tuning on the inspected holdout; repair the 21/60-session deployed validation sample-size defect only on the research branch; add an untouched, pre-registered holdout and genuine publication-time evidence; recheck source status and settle only matured non-action windows. Keep all work $0 and personal-research-only.
