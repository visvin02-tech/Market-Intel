# MarketIntel IPO Intelligence V2 implementation notes

## Added APIs
- GET /api/ipo/v2/health
- GET /api/ipo/v2/source-rights
- POST /api/ipo/v2/gmp-sentiment
- POST /api/ipo/v2/scenario-economics
- POST /api/ipo/v2/underwriting-dossier
- POST /api/ipo/v2/calibration-metrics
- POST /api/ipo/v2/walk-forward-validation
- POST /api/ipo/v2/financial-and-valuation-metrics
- POST /api/ipo/v2/lifecycle-event/validate
- POST /api/ipo/v2/decision

## Design safeguards
GMP is a timestamped, source-attributed sentiment observation. Only permitted/licensed observations contribute to the aggregate. It is never used as intrinsic valuation or a standalone recommendation trigger. The scenario engine explicitly separates conditional listing P&L from allotment probability and marks supplied probabilities as user inputs. Calibration metrics are descriptive and are not model approval; fewer than 30 observations are rejected as insufficient sample. Dossier completeness does not prove claims: captured documents must be claim-reviewed and source rights must be permitted.

## Current source-rights policy
Default deny. NSE, BSE, SEBI and MCA are listed as unreviewed for automated ingestion. Public availability is not assumed to confer extraction, storage or redistribution rights. No new feed is enabled.

## Remaining implementation
This PR does not complete PDF/XBRL extraction, historical IPO ingestion, point-in-time reconstruction, peer database population, automated claim matching, calibration dataset creation, model approval or production deployment. Those require public-source adapters, data-rights review and testable historical source material. No APPLY probability is emitted until those gates are independently validated.

## Fail-closed decision endpoint
`POST /api/ipo/v2/decision` requires all seven factor scores, source observations, capital and IPO stage. It requires claim-reviewed, hash-bearing, rights-permitted primary and independent evidence. During an open issue it also requires a fresh official QIB snapshot. Even when these pass, `model_validation_status` must be `APPROVED` before APPLY or APPLY SPECULATIVELY is possible. The current production model is not approved; the expected response is therefore provisional/no apply signal unless a separate validated model approval is supplied. GMP is never an override.

Model approval is server-side only: `MARKETINTEL_IPO_MODEL_STATUS=APPROVED`, `MARKETINTEL_IPO_MODEL_VERSION`, and `MARKETINTEL_IPO_MODEL_VALIDATION_REF` must be configured by an authorized operator after validation. Client request fields cannot self-declare approval. These values are not currently configured in production.

Lifecycle and realized listing outcome persistence is provided by `ipo_lifecycle_ledger.py` and documented in `docs/IPO_LIFECYCLE_LEDGER.md`. Records require rights-permitted, hash-bearing source evidence. The aggregate is descriptive only and is not a calibrated model.
