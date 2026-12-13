# Competitive Intelligence Workstream — 2026-12-13 19:21 IST

## Decision

Competitive intelligence and engineering benchmarking are now a permanent workstream in the hourly MarketIntel Completion Programme. This is an engineering-learning process, not a request to copy competitors or to weaken the existing acceptance/safety gates.

## Public primary-source scan

Reviewed public documentation on 2026-12-13:

1. **NautilusTrader architecture** — https://nautechsystems.github.io/nautilus_docs/latest/concepts/architecture/
   - Documents domain-driven design, event-driven messaging, ports-and-adapters, crash-only design, explicit DataEngine/Cache/MessageBus/RiskEngine boundaries, and a common kernel across backtest, sandbox and live contexts.
   - Relevant lesson: separate adapters and runtimes behind explicit contracts; preserve deterministic event ordering and state recovery. MarketIntel should adopt only the data/research/replay and risk-control concepts. Live/broker execution remains disabled.

2. **NautilusTrader overview** — https://nautechsystems.github.io/nautilus_docs/latest/concepts/overview/
   - Documents shared research/simulation/live architecture and a Parquet data catalog; also warns that live execution introduces transport, timing, persistence and reconciliation differences that simulation cannot fully reproduce.
   - Relevant lesson: record the differences between historical replay and current production ingestion; do not assume parity merely because code paths are shared.

3. **Freqtrade lookahead analysis** — https://www.freqtrade.io/en/latest/lookahead-analysis/
   - Describes detecting lookahead bias by comparing indicator values and entry/exit changes between full and perturbed backtests.
   - Relevant lesson: add a perturbation-based leakage test to MarketIntel's validation suite, alongside point-in-time availability checks, purging and embargo. This is a candidate adaptation, not yet implemented or accepted.

4. **MLflow Model Registry** — https://www.mlflow.org/docs/latest/registry/
   - Documents model lineage, versioning, metadata, annotations and controlled lifecycle management.
   - Relevant lesson: every MarketIntel scorecard should bind model artifact to source-data manifest hash, code SHA, parameters, seed, fold boundaries, environment/dependency snapshot and evaluation results. A registry product is not being adopted until a free local footprint and operational cost are justified.

5. **QuantConnect LEAN repository architecture** — https://github.com/QuantConnect/Lean/blob/master/Documentation/readme.md
   - Public repository documentation describes modular datafeed sourcing, result processing, transaction processing, realtime event management and algorithm state setup.
   - Relevant lesson: MarketIntel should keep ingestion, normalization, decision/evaluation, audit/result publication and orchestration as explicit independently testable boundaries. This does not authorize any transaction execution.

## Initial competitor gap register

| Priority | Capability/pattern | MarketIntel evidence / gap | Proposed $0 adaptation | Acceptance test | Status |
|---|---|---|---|---|---|
| Critical | Explicit timestamp/frequency contracts (Nautilus/Freqtrade ecosystem) | Recent Chronos3 folds failed because frequency could not be inferred. | Validate index monotonicity, uniqueness, timezone, expected calendar/frequency and missing intervals before model invocation; pass explicit frequency only when evidence supports it. | Unit tests for daily NSE calendar, holidays, duplicate timestamps, gaps, irregular series; model run reports inferred/declared frequency and rejects ambiguity. | OPEN |
| Critical | Lookahead/leakage perturbation testing (Freqtrade) | PIT adjustments and publication timestamps are incomplete; no complete leakage audit accepted. | Build a small test that perturbs/removes future rows and verifies earlier features/signals/predictions remain unchanged; pair with fold embargo and publication-time gates. | Future-data perturbation does not alter prior-period outputs; intentionally leaky fixture is detected. | PROPOSED |
| Critical | Reproducible model lineage (MLflow) | Artifacts exist, but model failures and dataset limitations need consistent machine-readable linkage. | Produce a compact immutable JSON manifest for every run: code SHA, data hash, source/provenance, package lock, seed, folds, parameters, metrics, warnings and artifact IDs. Store with artifacts/logbook; no paid registry. | Re-run from manifest yields matching row counts and deterministic outputs within declared tolerances. | OPEN |
| High | Event-driven boundaries and replay (NautilusTrader) | Ingestion, normalized market records, evidence, model runs and decision output need independently replayable transitions. | Define typed event envelopes and deterministic replay tests for data ingestion/quality/decision evaluation; no execution events or broker adapter. | Same ordered event stream + code/config produces same decision and audit hash; replay detects missing/duplicate events. | PROPOSED |
| High | Modular plugin/datafeed/result boundaries (LEAN) | Data-source failures can currently be entangled with benchmark/model execution. | Separate source adapters, normalization, QA, model evaluation and artifact publishing; each stage writes explicit status and resumable manifest. | Failure in optional source/model stage does not erase accepted core artifact; retries are idempotent. | PARTIAL |
| High | Checkpointing and bounded recovery | Previous tournament timed out after a monolithic job; bounded split is now in place, but resumability/coverage still needs proof. | Add partition checkpoints, per-partition checksums, retry/backoff and coverage manifests for date windows; never silently skip. | Kill/restart test resumes from last verified checkpoint and final manifest proves exact date coverage/no duplicates. | PARTIAL |
| High | Risk controls and fail-closed state | MarketIntel already enforces RESEARCH ONLY / NO TRADE; no evidence-supported predictive edge. | Keep evidence gate separate from model score; missing/stale/conflicting evidence blocks all actionable labels. | Stale/missing/conflicting fixtures always return NO TRADE and cannot be overridden by model confidence. | PARTIAL |
| Medium | Model registry and lifecycle | No validated model promotion gate or accepted registry lifecycle. | Use versioned manifests and explicit candidate/shadow/rejected/promoted states before considering an MLflow local registry. | Promotion is impossible without untouched holdout, costs, calibration, uncertainty and review metadata. | OPEN |

## Diagnosis policy for future failures

For each material failure, classify it before changing code:
- implementation defect;
- missing architectural capability;
- data/source rights or provenance limitation;
- compute/runtime/resource constraint;
- validation-methodology gap;
- external/provider limitation.

Then inspect relevant maintained competitors' primary docs, source code, release notes and issue discussions. Record the exact link/revision/date, what is proven versus inferred, the MarketIntel evidence, candidate adaptation, risks, test, measured before/after result and adopt/defer/reject decision. Do not cargo-cult features or add dependencies without measured need.

## Safety and scope

- $0 spend; open-source software and genuinely free resources only.
- No paid service activation, trials requiring payment details, paid endpoints or automatic overages.
- No secrets in chat, logs or benchmark artifacts.
- No production migration, deploy, auth/network weakening or destructive change as part of this scan.
- No live trading, broker orders, IPO applications or execution adapters.
- Preserve same-region PostgreSQL and all existing data-rights restrictions.
- Maintain RESEARCH ONLY / NO TRADE until every independent evidence and model-promotion gate passes.

## Automation

Updated the existing hourly automation **MarketIntel — Hourly Live Surveillance** to include a proportionate competitive scan when blockers recur or material design decisions arise, plus a broader weekly scan. It must maintain this gap register in the version-controlled logbook and report only material findings in hourly updates.

## Outcome

**PASS:** Permanent competitive-intelligence protocol added to the active hourly automation and this append-only addendum committed.

**PARTIAL / OPEN:** The benchmark findings are an initial design review only. None of the proposed adaptations above is accepted as implemented until code, tests and measurable before/after evidence are committed. Existing production/data/model blockers remain open. NO TRADE.
