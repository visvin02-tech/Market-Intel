# GitHub Actions OIDC for official NSE ingestion

## Trust model

The NSE backfill workflow no longer depends on the missing long-lived repository secret `MARKETINTEL_API_TOKEN`. It requests a short-lived GitHub Actions OIDC JWT with audience `marketintel-nse-ingestion`. The Render application verifies the JWT signature against GitHub's public JWKS and validates issuer, audience, expiry, repository ID/name, main branch, workflow path and event type.

OIDC trust is accepted only for:
- `POST /api/exchange-intelligence/ingest/nse-history`
- `GET /api/admin/development-logbook`
- `POST /api/admin/development-logbook`

All other mutations still require the existing API token. No token is logged or stored. The OIDC token is short-lived, masked in Actions logs and refreshed before expiry during long-running backfills.

## Fail-closed gates

Before any ingestion request, the workflow verifies the protected admin logbook read, then checks the public readiness payload for:
- durable PostgreSQL connected;
- provider region `oregon`;
- schema ready;
- migration version at least 4.

The ingestion script repeats the schema/region check. Schema v3 is insufficient and aborts before exchange health/ingest calls. The workflow also requires explicit `confirm_ingestion=true` for manual backfills; scheduled daily ingestion requires the repository variable `MARKETINTEL_NSE_DAILY_INGEST_ENABLED=true`. Push-triggered workflow runs only perform preflight and cannot ingest.

## Safety and acceptance

- OIDC verification is unit-tested with valid, wrong-repository, wrong-repository-ID, wrong-ref, wrong-workflow, wrong-event, invalid-signature, oversized-token and disallowed-route cases.
- Ingestion unit tests verify schema v3 blocks before any POST.
- Live OIDC acceptance must be observed after deployment: workflow should read the protected logbook successfully, report schema v3 blocked, and produce no ingestion POST.
- No production database migration, data write, secret change or deployment is performed by this PR.


## Data-rights gate
The ingestion workflow also requires the repository variable `MARKETINTEL_NSE_DATA_RIGHTS_APPROVED=true`. It defaults to false. This is intentionally separate from the OIDC, schema-v4 and operator-confirmation gates. NSE's Data Sharing & Usage Policy covers EOD/historical/corporate market data, retains exchange ownership and restricts redistribution absent an applicable agreement. NSE website terms also prohibit systematic automated collection except as permitted for downloadable content. TejHQ's current terms say its MIT licence covers code only, it has no NSE/BSE data licence, and its free dataset terms are for personal/private use, not business/client use or raw-data redistribution. Do not set the variable until the permitted personal-use scope, automated retrieval and private-app exposure are confirmed. No paid data plan is permitted under the user's $0 rule.
