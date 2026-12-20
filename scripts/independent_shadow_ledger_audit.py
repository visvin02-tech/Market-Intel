#!/usr/bin/env python3
"""Independent integrity audit of the prospective shadow event ledger.

This script intentionally does not import shadow_validation.py or the forecast
engine. It recomputes event hashes and validates append-only relationships.
It does not certify predictive accuracy or constitute an external human audit.
"""
from __future__ import annotations

import argparse
import hashlib
import math
import json
import re
from pathlib import Path

EXPECTED_ENGINE = "5ec59e3fe2bdebb43c0f015242fbcf5c701e5636"
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def event_hash(event):
    payload = {k: v for k, v in event.items() if k != "event_hash"}
    return hashlib.sha256(canonical(payload).encode("utf-8")).hexdigest()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ledger", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    path = Path(args.ledger)
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    events, errors = [], []
    for line_no, line in enumerate(text.splitlines(), start=1):
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            errors.append({"line": line_no, "error": "INVALID_JSON"})
            continue
        if not isinstance(event, dict):
            errors.append({"line": line_no, "error": "NOT_AN_OBJECT"})
            continue
        if event.get("event_hash") != event_hash(event):
            errors.append({"line": line_no, "error": "EVENT_HASH_MISMATCH"})
        events.append(event)

    event_ids, forecasts, settlements, gate_audits = set(), {}, set(), set()
    for i, event in enumerate(events):
        eid = event.get("event_id")
        if not eid or eid in event_ids:
            errors.append({"index": i, "error": "MISSING_OR_DUPLICATE_EVENT_ID"})
        event_ids.add(eid)
        kind = event.get("event_type")
        if kind == "FORECAST":
            fid = event.get("forecast_id")
            if not fid or fid in forecasts:
                errors.append({"index": i, "error": "MISSING_OR_DUPLICATE_FORECAST"})
            forecasts[fid] = event
            if event.get("decision") != "NO_TRADE":
                errors.append({"index": i, "error": "FORECAST_NOT_NO_TRADE"})
            if event.get("eligibility") != "SHADOW_ONLY_NOT_AUTHORIZED_FOR_TRADING":
                errors.append({"index": i, "error": "FORECAST_ELIGIBILITY_INVALID"})
            if event.get("raw_market_data_persisted") is not False:
                errors.append({"index": i, "error": "RAW_DATA_PERSISTENCE_ASSERTION_FAILED"})
            if event.get("source_rights_status") != "PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED":
                errors.append({"index": i, "error": "SOURCE_RIGHTS_LABEL_MISSING"})
            if event.get("forecast_engine_commit") != EXPECTED_ENGINE:
                errors.append({"index": i, "error": "ENGINE_COMMIT_MISMATCH"})
            if not HEX64.match(str(event.get("source_data_hash", ""))):
                errors.append({"index": i, "error": "INVALID_INPUT_HISTORY_HASH"})
            candidate_probabilities = event.get("candidate_probabilities")
            if candidate_probabilities is not None:
                required_candidates = {
                    "unweighted_logistic", "balanced_logistic",
                    "balanced_prior_corrected", "hist_gradient_boosting",
                }
                if not isinstance(candidate_probabilities, dict) or not required_candidates.issubset(candidate_probabilities):
                    errors.append({"index": i, "error": "CANDIDATE_PROBABILITY_SET_INCOMPLETE"})
                else:
                    for candidate_name in sorted(required_candidates):
                        try:
                            candidate_probability = float(candidate_probabilities[candidate_name])
                            if not math.isfinite(candidate_probability) or not 0 <= candidate_probability <= 1:
                                raise ValueError("candidate probability outside [0,1]")
                        except (TypeError, ValueError):
                            errors.append({"index": i, "error": "INVALID_CANDIDATE_PROBABILITY",
                                           "candidate": candidate_name})
                try:
                    candidate_prior = float(event.get("candidate_training_positive_rate"))
                    if not math.isfinite(candidate_prior) or not 0 < candidate_prior < 1:
                        raise ValueError("training prior outside (0,1)")
                except (TypeError, ValueError):
                    errors.append({"index": i, "error": "INVALID_CANDIDATE_TRAINING_PRIOR"})
                if event.get("candidate_family_version") != "probability_challengers_v1":
                    errors.append({"index": i, "error": "CANDIDATE_FAMILY_VERSION_MISSING"})
        elif kind == "SETTLEMENT":
            fid = event.get("forecast_id")
            if fid not in forecasts:
                errors.append({"index": i, "error": "ORPHAN_SETTLEMENT"})
            if fid in settlements:
                errors.append({"index": i, "error": "DUPLICATE_SETTLEMENT"})
            settlements.add(fid)
            if event.get("settlement_status") == "MATURED_PRICE_RETURN":
                if not isinstance(event.get("actual_return"), (int, float)):
                    errors.append({"index": i, "error": "MATURED_SETTLEMENT_MISSING_RETURN"})
            elif event.get("actual_return") is not None:
                errors.append({"index": i, "error": "BLOCKED_SETTLEMENT_HAS_RETURN"})
        elif kind == "GATE_AUDIT":
            fid = event.get("forecast_id")
            if fid not in forecasts:
                errors.append({"index": i, "error": "ORPHAN_GATE_AUDIT"})
            version = event.get("audit_version", "official_gate_reproduction_v1")
            key = (fid, version)
            if key in gate_audits:
                errors.append({"index": i, "error": "DUPLICATE_GATE_AUDIT_VERSION"})
            gate_audits.add(key)
            if event.get("reconstructed_input_hash_matches") is True:
                if event.get("original_source_hash") != event.get("reconstructed_input_hash"):
                    errors.append({"index": i, "error": "GATE_AUDIT_HASH_CLAIM_FALSE"})
        else:
            errors.append({"index": i, "error": "UNKNOWN_EVENT_TYPE"})

    ledger_hash = hashlib.sha256(text.encode("utf-8")).hexdigest()
    mismatch_count = sum(
        1 for e in events if e.get("event_type") == "GATE_AUDIT"
        and e.get("reconstructed_input_hash_matches") is False
    )
    result = {
        "status": "PASS_LEDGER_INTEGRITY" if not errors else "FAIL",
        "audit_type": "INDEPENDENT_SHADOW_LEDGER_INTEGRITY_RECOMPUTATION",
        "events": len(events),
        "forecasts": len(forecasts),
        "settlements": len(settlements),
        "gate_audits": len(gate_audits),
        "input_reconstruction_mismatches": mismatch_count,
        "ledger_sha256": ledger_hash,
        "errors": errors,
        "predictive_accuracy": "NOT_CERTIFIED_BY_THIS_AUDIT",
        "external_human_review": "NOT_PERFORMED",
        "trading_authorized": False,
    }
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": result["status"], "events": len(events),
        "forecasts": len(forecasts), "settlements": len(settlements),
        "gate_audits": len(gate_audits), "errors": len(errors),
    }, sort_keys=True))
    if errors:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
