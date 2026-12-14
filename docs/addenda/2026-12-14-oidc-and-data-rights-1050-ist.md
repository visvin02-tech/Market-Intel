# MarketIntel OIDC and data-rights remediation addendum — 2026-12-14 10:50 IST

## OIDC ingestion remediation
- Branch: `fix/github-oidc-nse-ingestion-20261214`; PR #79.
- Replaces the missing long-lived Actions API token dependency with a short-lived GitHub Actions OIDC JWT, verified against GitHub JWKS using RS256, issuer, audience, expiry, repository name/ID, main ref, exact workflow path and event.
- OIDC is accepted only for NSE ingestion POST and canonical development_logbook GET/POST. All other mutations/admin routes remain API-token protected.
- OIDC tokens are refreshed before expiry during long-running backfills, masked in logs, and not stored.
- Ingestion script and workflow both require Oregon PostgreSQL, schema v4, data-rights approval and explicit manual confirmation. Schema v3 and unapproved rights stop before any ingestion POST. Scheduled ingestion requires a separate explicit repository variable; push runs only preflight.
- Unit tests cover OIDC claim restrictions, route scope, token refresh, schema-v3 no-write and missing-rights no-call behavior. Exact-head CI and post-deploy OIDC preflight remain pending.

## Data-rights review
- NSE Data Sharing & Usage Policy: https://www.nseindia.in/static/market-data/nse-data-policy (updated 2025-12-11). It covers EOD, historical and corporate market data; exchange ownership remains; redistribution is restricted except under relevant agreement.
- NSE Terms of Use: https://www.nse.in/static/nse-terms-of-use. It prohibits systematic/automated collection except where specifically permitted for downloadable content. Whether this exact automated archive ingestion is permitted remains unconfirmed.
- TejHQ data terms: https://tejhq.dev/data-terms (updated 2026-11-26). TejHQ states its MIT licence covers code only, it has no NSE/BSE data licence, free access is personal/private research use, business/client use requires paid Pro, and raw data redistribution is prohibited.
- Decision: no TejHQ or NSE collection started. The application has public ingress, so private-use scope and data exposure must be resolved before integrating personal-use-only datasets. The workflow defaults `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=false`; no paid plan is permitted.
- Status: BLOCKED pending confirmed permitted use and private exposure controls. No secret, production DB mutation, schema migration, ingestion POST, paid service, trade or IPO application.
