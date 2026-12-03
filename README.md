# MarketIntel — evidence-gated platform

Live API: https://marketintel-v12-o4qc.onrender.com
Dashboard: https://marketintel-v12-o4qc.onrender.com/dashboard
Interactive API docs: https://marketintel-v12-o4qc.onrender.com/docs
Readiness: /api/system/readiness

## Current implementation
- Three-barrier CI recovery and scheduled API health monitor.
- Authenticated direction ledger, evidence-gated IPO Apply-vs-Wait and consumer VOC APIs.
- Market-data adapter with freshness/provenance checks and contextual RSS support.
- Readiness API checks PostgreSQL reachability without exposing credentials.
- Built-in status dashboard.
- Trade preflight that enforces fail-closed gates; does not place orders.

## Production configuration still required
1. Set Render DATABASE_URL to a same-region durable PostgreSQL connection. Do not expose its value in logs or chat. Render currently reports SQLite ephemeral if not configured. Current DB resource is a free trial in Singapore; app is in Oregon, the DB IP allowlist currently blocks external connections, and the trial expires. Select a production database plan, matching region and backup policy before relying on it.
2. Set MARKETINTEL_API_TOKEN on Render and set the matching GitHub Actions repository secret. The latest post-test monitor found the GitHub secret missing. Never paste token values into repository files.
3. Configure MARKET_DATA_JSON_URL and MARKET_DATA_PROVIDER_TOKEN from a licensed/authorized provider. Until configured and validated, trade preflight returns NO TRADE.
4. Connect a vetted research/evidence provider and automated official filing/source ingestion. A research API URL and token are configuration markers only; full intelligence is not considered connected until source verification and end-to-end evidence tests pass.
5. Keep broker execution disabled until broker credentials, order preview, idempotency, position/risk controls, human approval, and paper-trading validation are complete.

## API
- GET /api/system/readiness
- GET /dashboard
- POST /api/trade/preflight (authenticated; preflight only, never places orders)
- GET /api/market-data/status|snapshot|news
- POST /api/market-data/refresh (authenticated)
- POST /api/ipo/apply-vs-wait (authenticated)
