# 2026-12-19 00:49 IST — hourly acceptance review

## Scope and constraints
Research-only review; $0 spend; no credentials/authorization requested; no restricted data accessed; no merge, rebase, deployment, security change, or investment execution. All decisions NO_TRADE. Results PERSONAL_RESEARCH_ONLY / NOT PRODUCT-CLEARED.

## Repository and PR
- PR #155 OPEN / UNMERGED; exact head at start of review `b6e6b589d1ede5bbe2c0740c8c4504b2c0858c04`; base/main commit `62c1b52488922173495cfd00c9edd06d38bdc3e2`.
- GitHub commit search confirms current main head is `62c1b52488922173495cfd00c9edd06d38bdc3e2`. PR base equals main; earlier apparent behind-main warning came from mistakenly treating README blob SHA `914e418e68ecc0fff786a033f68dbbd4ed8f18e1` as a commit. Corrected: no rebase needed on this evidence.
- PR-head workflow runs: model-proof 50357619576 SUCCESS; IPO V2 50357619497 SUCCESS; public-source tournament 50357619470 SUCCESS; three-barrier 50357619540 SUCCESS. Three live route smoke workflows failed: 50357619559 (main acceptance), 50357619464 (IPO prelisting), 50357619535 (forecast).
- Diagnosed all three failure logs: each fails in the live HTTP smoke step while JSON-decoding an empty/non-JSON response body, before assertions can evaluate service semantics. This points to an HTTP/proxy/cold-start/non-JSON response handling problem, not a demonstrated model regression. No blind rerun: diagnose/repair response handling and bounded retries/content-type diagnostics on the research branch first. No production service change.
- Links: https://github.com/visvin02-tech/Market-Intel/actions/runs/50357619559 ; https://github.com/visvin02-tech/Market-Intel/actions/runs/50357619464 ; https://github.com/visvin02-tech/Market-Intel/actions/runs/50357619535 .

## Render deployment inspection
- Main app service `srv-dc7rcbvlk1mc73fk1j1g`: latest LIVE deploy `dep-dcfrpi6gekts73e5vq40`, commit `8cb3cd113dd94df99a8ac8cf12649f8c6135974d`, free plan, Oregon.
- Forecast engine `srv-dcai65p7lnhs73bkr7ng`: latest LIVE deploy `dep-dce26ogn74is738pe56g`, commit `5ec59e3fe2bdebb43c0f015242fbcf5c701e5636`, free plan, Singapore.
- Research endpoint `srv-dcidcj7lot8c73adfa8g`: latest LIVE deploy `dep-dcidhitbedkc73ego4q0`, commit `1205f3dc69629eb9095812a8f9da2e5f853024ce`, free plan, Singapore. Network allowlist remains `0.0.0.0/0`; application write auth exists, but public ingress is an outstanding security-review item. No config changed.
- Render service metadata contains no secrets and none were read.

## Current public-source review (19 Dec 2026)
- TejHQ terms page last updated 2026-11-26: personal use includes private backtesting/paper trading; raw API responses/data cannot be redistributed; MIT licence covers code, not market data; exchange rights remain independently unresolved. Source: https://tejhq.dev/data-terms .
- Current docs distinguish keyless raw OHLCV/snapshot/actions/status from free-key adjusted prices, delivery and symbol history; paid tier includes point-in-time index membership/universe endpoints. No key requested or used. Sources: https://tejhq.dev/docs ; https://tejhq.dev/keys .
- RBI DBIE offers downloadable reusable-format series, but no dataset-specific licence/release-vintage contract was established in this review. Source: https://www.rbi.org.in/Scripts/AboutusDisplay.aspx/AboutUsDisplay.aspx?pg=AllPublications.htm .
- NSE policy document describes agreements, subscriber restrictions and redistribution limits; it does not grant rights to this research workflow. Source: https://nsearchives.nseindia.com/web/sites/default/files/inline-files/NSE_Data_Sharing%26Usage_Policy.pdf .

## Shadow and historical proof
- Direct public status endpoint retrieval `https://api.tejhq.dev/v1/status` failed in this web attempt (inaccessible). Therefore no new trading date confirmed, no trigger edited, no shadow workflow triggered, no corporate-action absence inferred.
- Latest known shadow state from prior ledger record: 60 frozen forecasts, 160 gate audits, 220 events, zero settlements; stored audit hash `6d1a0356ecbf2ebb5fb90e8b3f80a977a3984e5a8097fe76fab360c8927e0218`. No new independent ledger audit execution this run.
- Historical tournament run-41 remains the latest substantive scorecard; historical mechanical reproducibility PASS, predictive superiority NOT PROVEN. Prior 252-session candidate diagnostic (10 OOS forecasts, 2 folds, AUC 0.04, Brier 0.3791 vs 0.2788 baseline) remains LOW_POWER_NOT_PROVEN and adverse. Challenger ablations / chronological calibration NOT TESTED; untouched confirmatory holdout BLOCKED; sectors/index and full portfolio economics NOT TESTED; external human review NOT PERFORMED; long-horizon prospective outcomes NOT MATURED.
- Public-source run 50357619470 succeeded, but this does not establish new external observations or model superiority. Its core EOD holdout job passed; no claim of new scorecard is made.

## Next action
On research branch only: harden smoke-test HTTP response parsing to log status, content-type and a bounded redacted body excerpt before JSON parsing; classify HTML/empty responses as infrastructure transport failures; retry only idempotent GETs with bounded backoff. Then rerun the three affected smoke jobs after code correction. Separately execute controlled balanced/unweighted/prior-corrected probability ablations when the research harness is ready. Preserve deployed engine and official gate unchanged.
