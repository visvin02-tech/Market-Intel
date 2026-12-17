# MarketIntel IPO ingestion runbook

## 1. Official filing ingestion

Endpoints: `POST /api/ipo/filings/ingest`, `POST /api/ipo/filings/ingest-discovered`, and `GET /api/ipo/filings/{document_id}`.

The discovered-ingestion route forces an exchange-feed refresh and attempts only filing URLs explicitly returned by that feed. Missing URLs and disallowed hosts are reported separately; it does not search arbitrary issuer websites.

Required JSON fields:
- `issuer`
- `filing_type`: DRHP, RHP, ADDENDUM, ANNUAL_REPORT or OTHER
- `url`: final HTTPS PDF URL hosted on an approved domain
- optional `published_at`: timezone-aware ISO-8601 timestamp

Default host allowlist: `nseindia.com,nseindia.in,bseindia.com,bsesme.com,sebi.gov.in`.
For an issuer-hosted filing, review the issuer domain first, then add it to
`MARKETINTEL_IPO_FILING_ALLOWED_HOSTS`. Do not use wildcard public suffixes.

The reader blocks redirects, requires public DNS, caps downloads at 20 MB and
PDFs at 500 pages, hashes the source bytes, extracts page text, stores the
extraction and returns page-numbered candidate snippets. A scan or textless PDF
is marked as such. OCR is not implemented. Extraction does not verify claims.

## 2. Official subscription observations

Manual verified-record endpoint: `POST /api/ipo/subscriptions/ingest`.
Configured polling endpoint: `POST /api/ipo/subscriptions/poll-configured`.
Latest observations: `GET /api/ipo/subscriptions/latest/{issue_id}`.

Configure `MARKETINTEL_IPO_SUBSCRIPTION_JSON_URLS` as a comma-separated list
of reviewed HTTPS JSON endpoints on official NSE/BSE domains. The adapter does
not guess exchange API paths. It accepts only known field aliases and rejects
unknown schemas, non-official domains, redirects, non-JSON responses, future
timestamps and empty category data. No GMP fields are accepted.

SEBI's official market-data curation directory identifies NSE and BSE primary
market issue pages and bid-detail routes:
https://www.sebi.gov.in/Curation_Links_for_Securities_Market_Data.html

The exchange pages expose category-wise bid details, but a reviewed machine
readable JSON endpoint/schema must be confirmed before unattended polling is
enabled. Until then, the poller reports NOT_CONFIGURED; do not substitute an
unofficial subscription provider as primary evidence.

## 3. Data and safety controls

- Use Postgres via `DATABASE_URL` for durable production storage. Without it,
  the application uses the configured SQLite file and may be ephemeral on a
  hosted service without a persistent disk.
- POST endpoints are protected by the existing MarketIntel write middleware.
- Keep filing host allowlists narrow and review new domains before adding them.
- Reconcile every extracted financial figure to the filed statement, unit,
  reporting period, restatement and auditor qualification.
- Compare subscription values with the exchange's visible category bid detail
  and record source timestamp, issue identifier and stage.
- Do not turn retrieved documents or subscription observations directly into
  APPLY recommendations. The existing evidence gates and human verification
  remain mandatory.

## 4. CI

The GitHub Actions workflow `.github/workflows/ipo-intelligence-tests.yml`
runs the IPO orchestration, financial calculator, filing and subscription
regression tests on pushes to main/feature branches and pull requests.
