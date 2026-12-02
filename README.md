# MarketIntel V12.3 — IPO Apply-vs-Wait decision API

Live API: https://marketintel-v12-o4qc.onrender.com
Interactive API docs: /docs

## Current functions
- Authenticated direction ledger, fail-closed when evidence is incomplete.
- Consented testimony intake at POST /api/consumer/testimony.
- Scheduled testimony-only problem-cluster review at POST /api/consumer/reviews/run.
- Evidence-linked problem statement versions and internal VOC research queue.
- PostgreSQL configuration through Render's DATABASE_URL.

## Continuous review
GitHub Actions workflow `.github/workflows/consumer-voc-review.yml` runs every six hours and can also be started manually. Add repository secret `MARKETINTEL_API_TOKEN` at:
https://github.com/visvin02-tech/Market-Intel/settings/secrets/actions
Set it to the exact value of the Render service's `MARKETINTEL_API_TOKEN` (Render Dashboard > service > Environment). Do not paste it into chat.

## VOC evidence rules
Consumer testimony is the only evidence accepted to establish or validate consumer problems. Review clusters are based on testimony tags and verbatim statements, not engineering or competitor assumptions. Counts describe the captured sample and are not market prevalence. Personally identifying email/phone-like strings are scrubbed; capture requires consent. Internal research tasks preserve contrary-evidence review.

## Limits and production blockers
This is the deployed platform/API foundation, not yet the complete MarketIntel intelligence engine. No licensed/live market data, web research ingestion, automated testimony-source connectors, or approved LLM semantic analysis provider is configured. Scheduled reviews can only analyze testimony already ingested; they do not scrape/crawl consumer forums. Semantic deep analysis and autonomous code changes are intentionally not fabricated. Code upgrades are version-controlled and tested, not self-modified in production.
The free Render PostgreSQL trial expires 30 days after provisioning. For durable production, migrate/upgrade to a paid database plan with explicit budget approval and backups. The previously provisioned standalone free database is also a 30-day trial and is not yet connected to the service.


## IPO Apply-vs-Wait decision engine (V12.3)
- Authenticated POST /api/ipo/apply-vs-wait compares open IPO candidates against the upcoming pipeline.
- POST /api/ipo/rank returns comparable pipeline scores.
- Seven explicit dimensions: business quality, financial quality, valuation, governance, issue quality, liquidity, and risk-adjusted upside.
- Requires verified filings, dated evidence, source references, complete dimension coverage and no critical gaps before an APPLY verdict.
- Enforces the caller's capital ceiling against minimum lot; SMEs beyond budget are capital-ineligible.
- GMP is excluded; expected gains are not promises or standalone evidence. Listing trades remain a separate verified price/volume/trigger process.
- No live IPO feed or automatic source ingestion is connected yet; this API evaluates candidate evidence supplied by MarketIntel's research pipeline. It does not fabricate current IPO facts.
