# MarketIntel: target-state architecture and global benchmark

## What exists today
The repository contains mounted specialist APIs, a seven-factor pre-listing IPO score, business-pull/QIB assessment, analyst-supplied scenario calculations, fail-closed trade preflight and a research-only EOD backtest foundation. The pre-listing endpoint accepts analyst-entered scores and evidence URLs. It validates URL shape, timestamps, declared source classes and factor linkage, but it does not fetch the URL, inspect the document, verify the claim or prove source independence. QIB is checked for official host and age, but not independently reconciled. GMP is explicitly excluded from valuation and recommendation triggers. No calibrated listing probability is claimed.

## What global platforms do differently
- **Bloomberg:** describes an integrated asset-management workflow connecting research, portfolio construction, trading, risk and compliance through a trusted common data model and APIs. Adopt one canonical issuer/security/event/evidence model.
- **FactSet:** describes point-in-time fundamentals, bias-aware factor testing, backtesting, simulation and optimization from idea to production. Adopt PIT snapshots, leakage controls, walk-forward tests and a model registry.
- **LSEG:** integrates fundamentals, broker research, macro time series, quantitative analytics and portfolio backtesting. Adopt source vintages and macro/sector/company joins.
- **Renaissance Capital IPO Intelligence:** covers the IPO lifecycle from pipeline and pre-IPO research through valuation, pricing insights, lock-up updates and trading tools. Adopt lifecycle state and post-listing feedback.
- **S&P Capital IQ Pro:** supports deal monitoring, comparable-company analysis, valuation and due diligence. Adopt reproducible peer selection and source-linked assumptions.
- **OpenBB:** normalizes provider-specific feeds into typed common schemas and a common API. Adopt typed provider adapters, keeping raw provider payloads out of scoring logic.
- **SEC EDGAR:** publishes unauthenticated submissions and XBRL company-facts APIs. Prefer primary filings and normalize facts with filing-period provenance.

These are public product/documentation descriptions, not a claim that MarketIntel can reproduce paid datasets or entitlements.

## Target architecture
1. Source/rights registry: owner, allowed use, storage/redistribution rights, cadence, rate limits, outage policy; unknown rights means disabled ingestion.
2. Typed provider adapters: NSE/BSE/SEBI/MCA/issuer documents and authorized data sources normalized to canonical schemas.
3. Immutable evidence ledger: URL, publisher, canonical domain, published/captured time, HTTP status, content hash, parser version, rights, claim links, reviewer and supersession.
4. Claim-level verification: link material claims to page/table/passage and independent corroboration; retrieval is not verification; preserve conflicts.
5. Issuer/issue master and IPO lifecycle: DRHP/RHP, anchor, subscription stages, allotment, listing, lockups and aftermarket.
6. Underwriting: business, financial quality, cash conversion, governance, valuation, proceeds, dilution/OFS, demand, market regime and listing setup. GMP is a separate noisy sentiment signal, never intrinsic value.
7. Scenario engine: bear/base/bull price, calibrated probabilities, allotment probability, lot economics, expected INR P&L conditional on allotment, downside, exit costs and capital/risk budget.
8. Validation: point-in-time universe, chronological and walk-forward tests, Brier/log loss/calibration, APPLY precision/recall, drawdown, sensitivity, withdrawn/delisted IPO coverage.
9. Decision and feedback: APPLY / APPLY SPECULATIVELY / WAIT / AVOID plus confidence/data quality; freeze evidence/model snapshot and record allotment/listing/1-5-20-60 session outcomes.
10. Controls: human approval, immutable audit, RBAC, external secrets, durable same-region DB, restore tests, rate limits, source rights and SSRF protections.

## Build sequence
**P0 Evidence trust:** rights registry; safe source capture; HTML/PDF/XBRL/CSV parsers; timestamped source snapshots; conflict resolver; claim review queue.
**P1 IPO underwriting:** RHP extraction; normalized statements (revenue, EBITDA, PAT, CFO, FCF, debt, working capital); peer valuation; fresh issue/OFS and proceeds; anchor concentration/lock-in; official subscription snapshots; timestamped GMP series; calibrated listing model.
**P2 Validation:** historical IPO universe including withdrawn/deferred deals; decision-date snapshots; walk-forward calibration; model cards and drift.
**P3 Portfolio/execution:** capital allocation, correlated exposure, max loss, liquidity; user-confirmed application only.

## Production APPLY gates
Require complete material factor evidence; captured primary documents and independent corroboration; latest offer-document reconciliation; timestamped and reconciled subscription/GMP; defensible peer valuation; out-of-sample calibrated listing probabilities; capital/risk/liquidity checks; reproducible input/model/override audit. Missing data should mean provisional/no action, not a fabricated APPLY.

## Implemented in this branch
`ipo_evidence_provenance.py` adds allowlisted HTTPS capture, public-IP DNS checks, redirect blocking, 1.5 MB limits, content hashes, basic HTML/text extraction and timestamped persistence. It marks each record `FETCHED_NEEDS_HUMAN_CLAIM_REVIEW`; it does not claim to prove the analyst's claim. PDF is hash-captured but not parsed.
