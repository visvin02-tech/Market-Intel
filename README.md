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

## Market data and source monitoring (V12.4 adapter layer)
- `GET /api/market-data/status`: configured provider/feed state and freshness threshold.
- `GET /api/market-data/snapshot`: fetches the configured HTTPS JSON market-data adapter and returns a freshness-gated snapshot.
- `GET /api/market-data/news`: ingests permitted RSS feeds; news is contextual, never trade evidence by itself.
- Authenticated `POST /api/market-data/refresh`: refreshes price and news adapters; protected by the existing bearer-token middleware.
- GitHub Actions `.github/workflows/market-data-refresh.yml` invokes refresh every 15 minutes when `MARKETINTEL_API_TOKEN` is configured.

### Configure provider and permitted sources in Render
Set these environment variables on the MarketIntel web service:
- `MARKET_DATA_JSON_URL`: HTTPS endpoint from a licensed/authorized market-data provider. Expected JSON: `{"source":"provider-name","source_url":"https://provider-endpoint","as_of":"ISO-8601 UTC","prices":[{"symbol":"NIFTY","price":123.45,"timestamp":"ISO-8601 UTC","source":"provider-name","source_url":"https://provider-endpoint","currency":"INR"}]}`
- `MARKET_DATA_PROVIDER_TOKEN`: provider credential, if required (never put in GitHub source or chat).
- `MARKET_DATA_MAX_AGE_SECONDS`: freshness ceiling; default 900 seconds.
- `MARKETINTEL_NEWS_RSS_URLS`: comma-separated permitted HTTPS RSS feed URLs (up to 10 feeds).

This layer deliberately does not scrape NSE, ET Markets, or Moneycontrol pages. Use their licensed/authorized APIs, permitted RSS feeds, or an approved vendor feed. Fresh price data is a prerequisite—not sufficient by itself—for a trade; stale, malformed, missing, or conflicting data returns a NO TRADE gate. Provider credentials/rights and Render environment configuration remain operator-controlled.
