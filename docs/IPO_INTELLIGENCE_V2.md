# MarketIntel IPO Intelligence V2 implementation notes

## Added APIs
- GET /api/ipo/v2/health
- GET /api/ipo/v2/source-rights
- POST /api/ipo/v2/gmp-sentiment
- POST /api/ipo/v2/scenario-economics
- POST /api/ipo/v2/underwriting-dossier
- POST /api/ipo/v2/calibration-metrics

## Design safeguards
GMP is a timestamped, source-attributed sentiment observation. Only permitted/licensed observations contribute to the aggregate. It is never used as intrinsic valuation or a standalone recommendation trigger. The scenario engine explicitly separates conditional listing P&L from allotment probability and marks supplied probabilities as user inputs. Calibration metrics are descriptive and are not model approval; fewer than 30 observations are rejected as insufficient sample. Dossier completeness does not prove claims: captured documents must be claim-reviewed and source rights must be permitted.

## Current source-rights policy
Default deny. NSE, BSE, SEBI and MCA are listed as unreviewed for automated ingestion. Public availability is not assumed to confer extraction, storage or redistribution rights. No new feed is enabled.

## Remaining implementation
This PR does not complete PDF/XBRL extraction, historical IPO ingestion, point-in-time reconstruction, peer database population, automated claim matching, calibration dataset creation, model approval or production deployment. Those require public-source adapters, data-rights review and testable historical source material. No APPLY probability is emitted until those gates are independently validated.
