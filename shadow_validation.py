"""Append-only event ledger for prospective MarketIntel shadow forecasts.

Only derived forecasts and settlement outcomes are persisted. Raw market bars are
never written to this ledger. Forecast events are immutable; later outcomes are
separate settlement events linked by forecast_id.
"""
from __future__ import annotations

import hashlib
import json
from typing import Iterable


def canonical_json(value: dict) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def event_hash(event: dict) -> str:
    payload = {k: v for k, v in event.items() if k != "event_hash"}
    return hashlib.sha256(canonical_json(payload).encode("utf-8")).hexdigest()


def make_event(payload: dict) -> dict:
    event = dict(payload)
    event["event_hash"] = event_hash(event)
    return event


def parse_ledger(text: str) -> list[dict]:
    events = []
    for line_no, line in enumerate(text.splitlines(), start=1):
        if not line.strip():
            continue
        try:
            event = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSONL at line {line_no}") from exc
        if not isinstance(event, dict):
            raise ValueError(f"Ledger line {line_no} must be a JSON object")
        if event.get("event_hash") != event_hash(event):
            raise ValueError(f"Event hash mismatch at line {line_no}")
        events.append(event)
    return events


def verify_ledger(events: Iterable[dict]) -> dict:
    events = list(events)
    ids, forecasts, settlements, gate_audits = set(), {}, set(), set()
    errors = []
    for index, event in enumerate(events):
        event_id = event.get("event_id")
        if not event_id or event_id in ids:
            errors.append({"index": index, "error": "MISSING_OR_DUPLICATE_EVENT_ID"})
        ids.add(event_id)
        kind = event.get("event_type")
        if kind == "FORECAST":
            fid = event.get("forecast_id")
            if not fid or fid in forecasts:
                errors.append({"index": index, "error": "MISSING_OR_DUPLICATE_FORECAST_ID"})
            forecasts[fid] = event
        elif kind == "SETTLEMENT":
            fid = event.get("forecast_id")
            if not fid or fid not in forecasts:
                errors.append({"index": index, "error": "ORPHAN_SETTLEMENT"})
            if fid in settlements:
                errors.append({"index": index, "error": "DUPLICATE_SETTLEMENT"})
            settlements.add(fid)
        elif kind == "GATE_AUDIT":
            fid = event.get("forecast_id")
            if not fid or fid not in forecasts:
                errors.append({"index": index, "error": "ORPHAN_GATE_AUDIT"})
            version = event.get("audit_version", "official_gate_reproduction_v1")
            key = (fid, version)
            if key in gate_audits:
                errors.append({"index": index, "error": "DUPLICATE_GATE_AUDIT_VERSION"})
            gate_audits.add(key)
        else:
            errors.append({"index": index, "error": "UNKNOWN_EVENT_TYPE"})
    return {"status": "VALID" if not errors else "BLOCKED",
            "events": len(events), "forecasts": len(forecasts),
            "settlements": len(settlements), "gate_audits": len(gate_audits), "errors": errors}


def append_events(existing_text: str, new_events: Iterable[dict]) -> tuple[str, int]:
    """Append new immutable events; exact duplicate event IDs are idempotent."""
    existing = parse_ledger(existing_text)
    current = {e.get("event_id"): e for e in existing}
    forecast_ids = {e.get("forecast_id"): e for e in existing if e.get("event_type") == "FORECAST"}
    settlement_ids = {e.get("forecast_id") for e in existing if e.get("event_type") == "SETTLEMENT"}
    gate_audit_ids = {(e.get("forecast_id"), e.get("audit_version", "official_gate_reproduction_v1"))\n                       for e in existing if e.get("event_type") == "GATE_AUDIT"}
    appended = []
    for raw in new_events:
        event = make_event(raw)
        event_id = event.get("event_id")
        if not event_id:
            raise ValueError("Every event requires event_id")
        if event_id in current:
            if current[event_id] != event:
                raise ValueError("An existing event_id cannot be overwritten")
            continue
        if event.get("event_type") == "FORECAST":
            fid = event.get("forecast_id")
            if not fid:
                raise ValueError("Forecast event requires forecast_id")
            if fid in forecast_ids:
                raise ValueError("An existing forecast_id cannot be rewritten")
            forecast_ids[fid] = event
        elif event.get("event_type") == "SETTLEMENT":
            fid = event.get("forecast_id")
            if fid not in forecast_ids:
                raise ValueError("Settlement must reference an existing forecast")
            if fid in settlement_ids:
                raise ValueError("A forecast may be settled only once")
            settlement_ids.add(fid)
        elif event.get("event_type") == "GATE_AUDIT":
            fid = event.get("forecast_id")
            if fid not in forecast_ids:
                raise ValueError("Gate audit must reference an existing forecast")
            version = event.get("audit_version", "official_gate_reproduction_v1")
            key = (fid, version)
            if key in gate_audit_ids:
                raise ValueError("A forecast may have only one gate audit per audit_version")
            gate_audit_ids.add(key)
        else:
            raise ValueError("Only FORECAST, SETTLEMENT and GATE_AUDIT events are accepted")
        current[event_id] = event
        appended.append(event)
    all_events = existing + appended
    result = "".join(canonical_json(e) + "\n" for e in all_events)
    audit = verify_ledger(all_events)
    if audit["status"] != "VALID":
        raise ValueError(f"Ledger verification failed: {audit['errors']}")
    return result, len(appended)
