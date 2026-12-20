#!/usr/bin/env python3
"""Prospective, research-only MarketIntel shadow forecasts from TejHQ EOD bars.

The runner persists only derived forecasts and settlement events. It never stores
or publishes raw market bars. TejHQ terms permit private personal research and
paper trading; exchange-level rights remain unconfirmed, so this workflow is not
for a user-facing or commercial MarketIntel product.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

import numpy as np
import pandas as pd
import requests
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
ENGINE_SOURCE = Path(os.getenv("FORECAST_ENGINE_SOURCE", "/tmp/forecast_engine_src"))
sys.path.insert(0, str(ENGINE_SOURCE))
try:
    import forecast_api
from probability_challengers import fit_probability_candidates, predict_probability_candidates
except Exception as exc:  # fail closed; do not silently substitute another model
    forecast_api = None
    ENGINE_IMPORT_ERROR = str(exc)
else:
    ENGINE_IMPORT_ERROR = None

SOURCE_BASE = "https://api.tejhq.dev"
SOURCE_TERMS = "https://tejhq.dev/data-terms"
SOURCE_SYMBOLS = (
    "RELIANCE", "TCS", "INFY", "HDFCBANK", "ICICIBANK",
    "ITC", "SBIN", "LT", "MARUTI", "AXISBANK",
)
HORIZONS = (1, 5, 21, 60, 126, 252)
TZ = ZoneInfo("Asia/Kolkata")
SESSION_CLOSE = (15, 30)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def canonical_hash(value) -> str:
    raw = json.dumps(value, sort_keys=True, separators=(",", ":"), default=str)
    return sha256_bytes(raw.encode("utf-8"))


def extract_rows(payload):
    if isinstance(payload, list):
        return payload
    if isinstance(payload, dict):
        for key in ("data", "rows", "items", "ohlcv", "actions"):
            value = payload.get(key)
            if isinstance(value, list):
                return value
    raise ValueError("Source response did not contain a recognized row list")


class TejClient:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({"User-Agent": "MarketIntel-private-shadow-research/1.0"})
        self.last_request = 0.0

    def get_json(self, path, params=None):
        for attempt in range(5):
            wait = 2.5 - (time.monotonic() - self.last_request)
            if wait > 0:
                time.sleep(wait)
            response = self.session.get(SOURCE_BASE + path, params=params, timeout=40)
            self.last_request = time.monotonic()
            if response.status_code == 429:
                retry_after = response.headers.get("Retry-After")
                try:
                    delay = max(10.0, float(retry_after))
                except (TypeError, ValueError):
                    delay = 10.0 * (attempt + 1)
                time.sleep(delay)
                continue
            response.raise_for_status()
            return response.json()
        raise RuntimeError(f"TejHQ rate limit persisted after bounded retries: {path}")

    def status(self):
        return self.get_json("/v1/status")

    def bars(self, symbol):
        payload = self.get_json(
            f"/v1/ohlcv/nse/{symbol}",
            params={"from": "2010-01-04"},
        )
        rows = extract_rows(payload)
        frame = pd.DataFrame(rows)
        required = {"date", "open", "high", "low", "close", "volume"}
        if not required.issubset(frame.columns):
            raise ValueError(f"{symbol}: OHLCV response missing required fields")
        frame["date"] = pd.to_datetime(frame["date"], errors="coerce").dt.date
        for col in ("open", "high", "low", "close", "volume"):
            frame[col] = pd.to_numeric(frame[col], errors="coerce")
        frame = frame.dropna(subset=["date", "open", "high", "low", "close", "volume"])
        frame = frame.sort_values("date").drop_duplicates("date", keep="last").reset_index(drop=True)
        if frame.empty or (frame[["open", "high", "low", "close"]] <= 0).any().any():
            raise ValueError(f"{symbol}: empty or invalid OHLCV history")
        if (frame.high < frame[["low", "close"]].max(axis=1)).any() or (frame.low > frame.close).any():
            raise ValueError(f"{symbol}: inconsistent OHLC history")
        return frame

    def actions(self, symbol):
        payload = self.get_json(f"/v1/actions/{symbol}")
        rows = extract_rows(payload)
        frame = pd.DataFrame(rows)
        if frame.empty:
            return frame
        if "ex_date" not in frame or "type" not in frame:
            raise ValueError(f"{symbol}: corporate-action response schema incomplete")
        frame["ex_date"] = pd.to_datetime(frame["ex_date"], errors="coerce").dt.date
        frame["type"] = frame["type"].astype(str).str.lower()
        return frame.dropna(subset=["ex_date"])


def model_code_identity():
    paths = [ENGINE_SOURCE / "forecast_api.py", ENGINE_SOURCE / "forecast_validation.py", ROOT / "probability_challengers.py"]
    missing = [str(p) for p in paths if not p.exists()]
    if missing:
        raise RuntimeError(f"Pinned forecast engine source missing: {missing}")
    hashes = {p.name: sha256_bytes(p.read_bytes()) for p in paths}
    return hashes, canonical_hash(hashes)


def input_history_hash(frame):
    bars = frame.tail(2500)
    return canonical_hash([
        [r.date.isoformat(), float(r.open), float(r.high), float(r.low),
         float(r.close), float(r.volume)]
        for r in bars.itertuples(index=False)
    ])


def as_bars(frame):
    return [
        {
            "timestamp": row.date.isoformat(),
            "close": float(row.close),
            "high": float(row.high),
            "low": float(row.low),
            "volume": float(row.volume),
        }
        for row in frame.itertuples(index=False)
    ]


def diagnostic_forecast(frame, horizon):
    """Same feature/model family as forecast_api, scored even when its gate abstains."""
    x = forecast_api.features(frame.rename(columns={"date": "timestamp"}))
    x["target"] = x.close.shift(-horizon) / x.close - 1
    x["target_up"] = (x.target > 0).astype(int)
    features = forecast_api.FEATURES
    train = x.iloc[:-horizon].dropna(subset=features + ["target", "target_up"])
    latest = x.dropna(subset=features).tail(1)
    if len(train) < 250 or train.target_up.nunique() < 2 or latest.empty:
        return None
    clf = make_pipeline(
        SimpleImputer(strategy="median"), StandardScaler(),
        LogisticRegression(max_iter=1500, class_weight="balanced", random_state=17),
    )
    reg = make_pipeline(
        SimpleImputer(strategy="median"), StandardScaler(), Ridge(alpha=10.0),
    )
    clf.fit(train[features], train.target_up)
    reg.fit(train[features], train.target)
    candidate_models = fit_probability_candidates(train[features], train.target_up.to_numpy())
    candidate_probabilities = predict_probability_candidates(candidate_models, latest[features])
    classes = list(clf.classes_)
    if 1 not in classes:
        return None
    p = float(clf.predict_proba(latest[features])[0, classes.index(1)])
    predicted_return = float(reg.predict(latest[features])[0])
    if not np.isfinite(p) or not np.isfinite(predicted_return) or not 0 <= p <= 1:
        return None
    return {"probability_up": p, "predicted_return": predicted_return,
            "training_rows": int(len(train)),
            "candidate_probabilities": {name: float(values[0])
                                        for name, values in candidate_probabilities.items()},
            "candidate_training_positive_rate": float(candidate_models["training_positive_rate"]),
            "candidate_family_version": "probability_challengers_v1"}


def official_engine_gate(frame, horizon):
    if horizon > 60 or len(frame) < 625:
        return {"status": "NOT_SUPPORTED_BY_DEPLOYED_ENGINE"}
    try:
        req = forecast_api.TechnicalRequest(
            bars=as_bars(frame.tail(2500)),
            horizon_bars=horizon,
        )
        result = forecast_api.technical(req)
        return {
            "status": result.get("status", "UNKNOWN"),
            "validation_decision": result.get("validation_decision"),
            "validation_metrics": result.get("validation_metrics"),
            "probability_up": result.get("probability_up"),
            "eligible_for_live_trading": result.get("eligible_for_live_trading", False),
            "action": result.get("action", "NO_TRADE"),
            "reason": result.get("reason"),
        }
    except Exception as exc:
        # Preserve the abstention/error as evidence; never turn it into a signal.
        return {"status": "INPUT_REJECTED_OR_ABSTAINED",
                "detail": getattr(exc, "detail", None),
                "reason": f"{type(exc).__name__}: {str(exc)[:300]}"}


def candidate_validation_gate(frame, horizon):
    """Research-only validation with horizon-scaled test folds; never authorizes trading."""
    from types import SimpleNamespace
    try:
        from forecast_validation import evaluate_walk_forward
        n_splits = 2 if horizon >= 252 else 4
        test_size = max(80, 5 * horizon)
        bars = as_bars(frame.tail(6000))
        min_train_size = 625
        required = min_train_size + 2 * horizon + n_splits * test_size
        if len(bars) < required:
            return {"status": "INSUFFICIENT_HISTORY", "required_bars": required,
                    "available_bars": len(bars), "research_power_status": "NOT_PROVEN"}
        req = SimpleNamespace(
            bars=bars, data_source="TejHQ_PERSONAL_RESEARCH_ONLY",
            horizon_bars=horizon, n_splits=n_splits, min_train_size=min_train_size,
            test_size=test_size, transaction_cost_bps=20.0,
            factor_rows=[], probability_threshold=0.55,
        )
        result = evaluate_walk_forward(req)
        oos_n = int(result.get("observations", {}).get("oos_forecasts", 0))
        result["research_power_status"] = (
            "LOW_POWER_NOT_PROVEN" if oos_n < 30 else "ELIGIBLE_FOR_INDEPENDENT_REVIEW"
        )
        result["candidate_fold_design"] = {
            "test_size": test_size, "n_splits": n_splits,
            "min_train_size": min_train_size, "minimum_bars": required,
            "minimum_test_origins_per_fold": 5,
        }
        result["trading_authorized"] = False
        return result
    except Exception as exc:
        return {"status": "CANDIDATE_VALIDATION_ERROR",
                "reason": f"{type(exc).__name__}: {str(exc)[:300]}",
                "trading_authorized": False}


def forecast_event(symbol, frame, horizon, model_hash, model_hashes, latest_status):
    origin = frame.date.iloc[-1].isoformat()
    bars = frame.tail(2500).copy()
    input_hash = input_history_hash(bars)
    diagnostic = diagnostic_forecast(bars, horizon)
    if diagnostic is None:
        return None
    gate = official_engine_gate(frame, horizon)
    forecast_id = canonical_hash({
        "symbol": symbol, "origin": origin, "horizon": horizon,
        "model_hash": model_hash,
    })
    origin_dt = datetime.fromisoformat(origin).replace(
        hour=SESSION_CLOSE[0], minute=SESSION_CLOSE[1], tzinfo=TZ
    )
    created = datetime.now(timezone.utc).isoformat()
    return {
        "event_id": "forecast-" + forecast_id,
        "event_type": "FORECAST",
        "forecast_id": forecast_id,
        "symbol": symbol,
        "exchange": "NSE",
        "horizon_sessions": horizon,
        "forecast_origin_date": origin,
        "forecast_origin_timestamp": origin_dt.isoformat(),
        "forecast_created_at_utc": created,
        "source_latest_trading_date": str(latest_status),
        "source": "TejHQ keyless EOD OHLCV API",
        "source_url": f"{SOURCE_BASE}/v1/ohlcv/nse/{symbol}?from=2010-01-04",
        "source_terms_url": SOURCE_TERMS,
        "source_rights_status": "PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED",
        "source_data_hash": input_hash,
        "source_rows_used": int(len(bars)),
        "model_family": "MarketIntel LogisticRegression + Ridge technical model",
        "model_code_hash": model_hash,
        "model_code_file_hashes": model_hashes,
        "forecast_engine_commit": os.getenv("FORECAST_ENGINE_COMMIT", "UNPINNED"),
        "shadow_probability_up": diagnostic["probability_up"],
        "shadow_predicted_return": diagnostic["predicted_return"],
        "training_rows": diagnostic["training_rows"],
        "candidate_probabilities": diagnostic["candidate_probabilities"],
        "candidate_training_positive_rate": diagnostic["candidate_training_positive_rate"],
        "candidate_family_version": diagnostic["candidate_family_version"],
        "official_engine_gate": gate,
        "decision": "NO_TRADE",
        "eligibility": "SHADOW_ONLY_NOT_AUTHORIZED_FOR_TRADING",
        "raw_market_data_persisted": False,
    }


def settlement_event(forecast, frame, actions):
    origin = pd.to_datetime(forecast["forecast_origin_date"]).date()
    horizon = int(forecast["horizon_sessions"])
    dates = list(frame.date)
    try:
        origin_index = dates.index(origin)
    except ValueError:
        return None
    target_index = origin_index + horizon
    if target_index >= len(frame):
        return None
    target_date = dates[target_index]
    if actions is None:
        return None  # retry on a later run; do not freeze a temporary source failure as a settlement
    if actions.empty:
        action_types = []
    else:
        relevant = actions[
            (actions.ex_date > origin) & (actions.ex_date <= target_date)
        ]
        action_types = sorted(set(relevant.type.astype(str).str.lower())) if not relevant.empty else []
    if action_types:
        status = "BLOCKED_CORPORATE_ACTION_WINDOW"
        actual_return = None
    else:
        start_price = float(frame.iloc[origin_index].close)
        end_price = float(frame.iloc[target_index].close)
        actual_return = end_price / start_price - 1.0
        status = "MATURED_PRICE_RETURN"
    action_hash = canonical_hash(actions.to_dict("records"))
    settle_hash = canonical_hash({
        "symbol": forecast["symbol"], "origin": origin, "target": target_date,
        "horizon": horizon, "actual_return": actual_return,
        "status": status, "action_history_hash": action_hash,
    })
    settlement_id = canonical_hash({"forecast_id": forecast["forecast_id"], "settlement_hash": settle_hash})
    return {
        "event_id": "settlement-" + settlement_id,
        "event_type": "SETTLEMENT",
        "forecast_id": forecast["forecast_id"],
        "symbol": forecast["symbol"],
        "horizon_sessions": horizon,
        "forecast_origin_date": origin.isoformat(),
        "target_date": target_date.isoformat(),
        "settlement_status": status,
        "actual_return": actual_return,
        "actual_up": (actual_return > 0) if actual_return is not None else None,
        "corporate_action_types_in_window": action_types,
        "settlement_source_hash": settle_hash,
        "action_history_hash": action_hash,
        "settled_at_utc": datetime.now(timezone.utc).isoformat(),
    }


def run(ledger_path: Path, status_path: Path):
    from shadow_validation import append_events, parse_ledger, verify_ledger

    if ENGINE_IMPORT_ERROR:
        raise RuntimeError(f"Cannot import pinned forecast engine: {ENGINE_IMPORT_ERROR}")
    model_hashes, model_hash = model_code_identity()
    client = TejClient()
    status_payload = client.status()
    latest_status = status_payload.get("trading_date") or status_payload.get("latest_date")
    if not latest_status:
        raise RuntimeError("TejHQ status did not provide trading_date/latest_date")
    latest_status = str(latest_status)[:10]

    frames, actions_by_symbol, fetch_errors = {}, {}, {}
    for symbol in SOURCE_SYMBOLS:
        try:
            frame = client.bars(symbol)
            latest_bar = frame.date.iloc[-1].isoformat()
            if latest_bar != latest_status:
                raise ValueError(f"symbol latest bar {latest_bar} differs from source status {latest_status}")
            frames[symbol] = frame
        except Exception as exc:
            fetch_errors[symbol] = f"{type(exc).__name__}: {str(exc)[:250]}"
    for symbol in frames:
        try:
            actions_by_symbol[symbol] = client.actions(symbol)
        except Exception as exc:
            fetch_errors[symbol + "_ACTIONS"] = f"{type(exc).__name__}: {str(exc)[:250]}"

    existing_text = ledger_path.read_text(encoding="utf-8") if ledger_path.exists() else ""
    existing = parse_ledger(existing_text)
    audit = verify_ledger(existing)
    if audit["status"] != "VALID":
        raise RuntimeError(f"Existing shadow ledger failed integrity: {audit['errors']}")
    forecast_events = [e for e in existing if e.get("event_type") == "FORECAST"]
    settled_ids = {e.get("forecast_id") for e in existing if e.get("event_type") == "SETTLEMENT"}
    gate_audited_ids = {(e.get("forecast_id"), e.get("audit_version", "official_gate_reproduction_v1"))
                        for e in existing if e.get("event_type") == "GATE_AUDIT"}
    new_events = []

    # Re-run the official gate against the exact frozen input history where the
    # hash still matches. This adds an immutable audit event; it never rewrites
    # the original forecast or upgrades an abstention.
    gate_audits_appended = 0
    for forecast in forecast_events:
        fid = forecast["forecast_id"]
        horizon = int(forecast["horizon_sessions"])
        symbol = forecast["symbol"]
        if (fid, "candidate_validation_v3") in gate_audited_ids or symbol not in frames:
            continue
        origin = pd.to_datetime(forecast["forecast_origin_date"]).date()
        asof = frames[symbol][frames[symbol].date <= origin].copy()
        if len(asof) < 625:
            continue
        reconstructed_hash = input_history_hash(asof)
        matches = reconstructed_hash == forecast["source_data_hash"]
        gate = official_engine_gate(asof, horizon) if matches else {
            "status": "RECONSTRUCTION_HASH_MISMATCH",
            "reason": "Source history changed since the immutable forecast was recorded.",
        }
        candidate_frame = asof.tail(2500) if horizon <= 60 else asof
        candidate_gate = candidate_validation_gate(candidate_frame, horizon)
        # Only append a supplemental audit when the exact frozen input is
        # reconstructed. A mismatch is not an auditable reproduction.
        if not matches:
            continue
        audit_version = "candidate_validation_v3"
        audit_payload = {
            "audit_version": audit_version,
            "forecast_id": fid, "input_hash": reconstructed_hash,
            "gate": gate, "candidate_gate": candidate_gate, "hash_matches": True,
        }
        audit_id = canonical_hash(audit_payload)
        new_events.append({
            "event_id": "gate-audit-" + audit_id,
            "event_type": "GATE_AUDIT",
            "audit_version": "candidate_validation_v3",
            "forecast_id": fid,
            "symbol": symbol,
            "horizon_sessions": horizon,
            "audited_at_utc": datetime.now(timezone.utc).isoformat(),
            "original_source_hash": forecast["source_data_hash"],
            "reconstructed_input_hash": reconstructed_hash,
            "reconstructed_input_hash_matches": matches,
            "official_engine_gate": gate,
            "candidate_validation_gate": candidate_gate,
            "forecast_engine_commit": forecast["forecast_engine_commit"],
            "note": "Supplemental gate audit; original FORECAST event remains immutable.",
        })
        gate_audited_ids.add((fid, "candidate_validation_v3"))
        gate_audits_appended += 1

    # Settle previously frozen predictions before adding today's forecasts.
    for forecast in forecast_events:
        fid = forecast["forecast_id"]
        if fid in settled_ids or forecast["symbol"] not in frames:
            continue
        action_frame = actions_by_symbol.get(forecast["symbol"])
        new_settlement = settlement_event(forecast, frames[forecast["symbol"]], action_frame)
        if new_settlement is not None:
            new_events.append(new_settlement)

    # One frozen forecast per symbol/horizon/source date/model hash.
    known_forecasts = {
        (e.get("symbol"), e.get("horizon_sessions"), e.get("forecast_origin_date"), e.get("model_code_hash"))
        for e in forecast_events
    }
    for symbol, frame in frames.items():
        for horizon in HORIZONS:
            key = (symbol, horizon, frame.date.iloc[-1].isoformat(), model_hash)
            if key in known_forecasts:
                continue
            event = forecast_event(symbol, frame, horizon, model_hash, model_hashes, latest_status)
            if event is not None:
                new_events.append(event)

    new_text, appended = append_events(existing_text, new_events)
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger_path.write_text(new_text, encoding="utf-8")
    final_events = parse_ledger(new_text)
    final_audit = verify_ledger(final_events)
    status = {
        "status": "PARTIAL" if fetch_errors else "RECORDED",
        "source": "TejHQ keyless EOD API",
        "source_terms_url": SOURCE_TERMS,
        "source_rights_status": "PERSONAL_USE_ONLY_EXCHANGE_RIGHTS_UNCONFIRMED",
        "latest_trading_date": latest_status,
        "symbols_requested": len(SOURCE_SYMBOLS),
        "symbols_loaded": len(frames),
        "fetch_errors": fetch_errors,
        "horizons_sessions": list(HORIZONS),
        "model_code_hash": model_hash,
        "forecast_engine_commit": os.getenv("FORECAST_ENGINE_COMMIT", "UNPINNED"),
        "new_events_appended": appended,
        "gate_audits_appended": gate_audits_appended,
        "ledger_audit": final_audit,
        "raw_market_data_persisted": False,
        "trading_authorized": False,
        "note": "Ungated diagnostic probabilities are for shadow scoring only; official engine gate output is recorded separately. Every decision remains NO_TRADE.",
        "completed_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    status_path.parent.mkdir(parents=True, exist_ok=True)
    status_path.write_text(json.dumps(status, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": status["status"], "latest_trading_date": latest_status,
        "symbols_loaded": len(frames), "new_events_appended": appended,
        "forecast_count": final_audit["forecasts"],
        "settlement_count": final_audit["settlements"],
        "fetch_error_count": len(fetch_errors),
    }, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ledger", default="data/shadow/shadow_predictions.jsonl")
    parser.add_argument("--status", default="data/shadow/latest_run.json")
    args = parser.parse_args()
    run(Path(args.ledger), Path(args.status))
