"""Historical-only predictive decision layer.

Uses only timestamped completed OHLCV bars. No live-feed, broker, or external
research dependency. Historical edge is measured with rolling-origin forecasts,
non-overlapping? windows are handled with a Newey-West/HAC uncertainty estimate.
The output is a research decision, never an order instruction.
"""
from __future__ import annotations

from datetime import datetime, timezone, time as dt_time
from zoneinfo import ZoneInfo
from math import sqrt
from statistics import mean
from typing import Literal

from fastapi import APIRouter, Query
from pydantic import BaseModel, Field, model_validator

router = APIRouter(prefix="/api/historical", tags=["Historical Predictive Decisions"])


class DailyBar(BaseModel):
    timestamp: str
    open: float = Field(gt=0)
    high: float = Field(gt=0)
    low: float = Field(gt=0)
    close: float = Field(gt=0)
    volume: float = Field(ge=0)


class HistoricalDecisionRequest(BaseModel):
    symbol: str = Field(min_length=1, max_length=32)
    bars: list[DailyBar] = Field(min_length=600, max_length=10000)
    source_references: list[str] = Field(default_factory=list, max_length=20)
    cost_bps_round_trip: float = Field(default=20.0, ge=0, le=500)
    minimum_signals: int = Field(default=30, ge=10, le=500)
    minimum_mean_net_return_pct: float = Field(default=0.0, ge=-10, le=10)
    horizons: list[Literal["SHORT", "MID", "LONG"]] = Field(
        default_factory=lambda: ["SHORT", "MID", "LONG"], min_length=1, max_length=3
    )

    @model_validator(mode="after")
    def validate_bars(self):
        parsed = []
        for bar in self.bars:
            dt = datetime.fromisoformat(bar.timestamp.replace("Z", "+00:00"))
            if dt.tzinfo is None:
                raise ValueError("Every bar timestamp must include a timezone.")
            parsed.append(dt.astimezone(timezone.utc))
            if bar.high < max(bar.open, bar.close, bar.low):
                raise ValueError("OHLC invalid: high must be the maximum price.")
            if bar.low > min(bar.open, bar.close, bar.high):
                raise ValueError("OHLC invalid: low must be the minimum price.")
        if any(parsed[i] >= parsed[i + 1] for i in range(len(parsed) - 1)):
            raise ValueError("Bars must be strictly chronological with no duplicate timestamps.")
        if parsed[-1] > datetime.now(timezone.utc):
            raise ValueError("Future-dated bars are not accepted.")
        if len({x.timestamp for x in self.bars}) != len(self.bars):
            raise ValueError("Duplicate timestamps are not accepted.")
        return self


# Trading-day horizons: one week, one month, one quarter, one year.
HORIZON_BARS = {"SHORT": 5, "MID": 21, "LONG": 252}


def _mean(values):
    return mean(values) if values else 0.0


def _sma(values, end, window):
    return sum(values[end-window+1:end+1]) / window


def _rsi(closes, end, window=14):
    changes = [closes[i] - closes[i-1] for i in range(end-window+1, end+1)]
    gains = sum(max(x, 0.0) for x in changes) / window
    losses = sum(max(-x, 0.0) for x in changes) / window
    if losses == 0:
        return 100.0 if gains > 0 else 50.0
    return 100.0 - 100.0 / (1.0 + gains / losses)


def _features(bars, i):
    closes = [x.close for x in bars]
    volumes = [x.volume for x in bars]
    sma50, sma200 = _sma(closes, i, 50), _sma(closes, i, 200)
    momentum20 = closes[i] / closes[i-20] - 1.0
    momentum60 = closes[i] / closes[i-60] - 1.0
    avg_volume = _mean(volumes[i-20:i])
    volume_ratio = volumes[i] / avg_volume if avg_volume > 0 else 0.0
    rsi = _rsi(closes, i)
    # Transparent, deterministic score; no claim that score is a probability.
    components = {
        "price_above_sma200": closes[i] > sma200,
        "sma50_above_sma200": sma50 > sma200,
        "positive_20d_momentum": momentum20 > 0,
        "positive_60d_momentum": momentum60 > 0,
        "rsi_constructive": 45 <= rsi <= 70,
        "volume_confirms_momentum": volume_ratio >= 1.2 and momentum20 > 0,
    }
    score = sum(1 for passed in components.values() if passed)
    return {
        "score": score, "components": components, "rsi14": round(rsi, 2),
        "momentum20_pct": round(momentum20 * 100, 3),
        "momentum60_pct": round(momentum60 * 100, 3),
        "price_vs_sma200_pct": round((closes[i] / sma200 - 1) * 100, 3),
        "volume_ratio20": round(volume_ratio, 3),
    }


def _hac_mean_interval(values, max_lag):
    """Newey-West standard error for a mean with Bartlett lag weights."""
    n = len(values)
    avg = _mean(values)
    if n < 2:
        return avg, None, None
    centered = [x - avg for x in values]
    gamma0 = sum(x*x for x in centered) / n
    variance = gamma0
    lag_limit = min(max_lag, n - 1)
    for lag in range(1, lag_limit + 1):
        covariance = sum(centered[t] * centered[t-lag] for t in range(lag, n)) / n
        weight = 1.0 - lag / (lag_limit + 1.0)
        variance += 2.0 * weight * covariance
    se = sqrt(max(variance, 0.0) / n)
    return avg, se, (avg - 1.645 * se if se is not None else None)


def _evaluate_horizon(bars, horizon, req):
    # Rolling-origin evaluation: every decision uses data available at that
    # origin only; its target is the subsequent close. HAC adjusts uncertainty
    # for overlapping holding-period returns.
    origins = []
    for i in range(200, len(bars) - horizon):
        feature = _features(bars, i)
        if feature["score"] >= 4:
            gross = bars[i + horizon].close / bars[i].close - 1.0
            net = gross - req.cost_bps_round_trip / 10000.0
            origins.append({
                "origin": bars[i].timestamp,
                "target": bars[i+horizon].timestamp,
                "score": feature["score"],
                "net_return": net,
                "benchmark_return": gross,
            })
    net_returns = [x["net_return"] for x in origins]
    avg, se, lower90 = _hac_mean_interval(net_returns, max_lag=horizon-1)
    win_rate = (sum(x > 0 for x in net_returns) / len(net_returns) * 100) if net_returns else 0.0
    enough = len(origins) >= req.minimum_signals
    edge_pass = enough and lower90 is not None and lower90 > req.minimum_mean_net_return_pct / 100
    if not enough:
        status, recommendation = "INSUFFICIENT_HISTORICAL_SIGNALS", "WAIT"
        reason = f"Only {len(origins)} qualifying historical signals; {req.minimum_signals} required."
    elif edge_pass:
        status, recommendation = "HISTORICAL_EDGE_SUPPORTED", "BUY_BIAS"
        reason = "Rolling-origin signals have positive net mean return with a positive one-sided 90% HAC lower confidence bound."
    elif avg <= 0:
        status, recommendation = "HISTORICAL_EDGE_NOT_FOUND", "AVOID"
        reason = "The tested signal has non-positive average net return after the configured transaction cost."
    else:
        status, recommendation = "EDGE_NOT_STATISTICALLY_ESTABLISHED", "WAIT"
        reason = "Average net return is positive, but the HAC uncertainty bound does not establish a reliable edge."
    return {
        "horizon_bars": horizon,
        "status": status,
        "recommendation": recommendation,
        "reason": reason,
        "historical_signal_count": len(origins),
        "mean_net_return_pct": round(avg * 100, 4),
        "hac_standard_error_pct": round(se * 100, 4) if se is not None else None,
        "one_sided_90pct_lower_bound_pct": round(lower90 * 100, 4) if lower90 is not None else None,
        "win_rate_pct": round(win_rate, 2),
        "transaction_cost_bps_round_trip": req.cost_bps_round_trip,
        "evaluation_method": "rolling_origin_with_newey_west_hac",
    }


@router.get("/health")
def historical_health():
    return {
        "status": "ready",
        "mode": "HISTORICAL_ONLY",
        "live_market_feed_required": False,
        "inputs": "timestamped completed daily OHLCV bars",
        "horizons": HORIZON_BARS,
        "broker_execution": False,
        "probability_claims": False,
    }


@router.post("/decision")
def historical_decision(req: HistoricalDecisionRequest):
    bars = req.bars
    latest = _features(bars, len(bars) - 1)
    results = {}
    for horizon_name in req.horizons:
        results[horizon_name] = _evaluate_horizon(bars, HORIZON_BARS[horizon_name], req)
    supported = [name for name, result in results.items()
                 if result["recommendation"] == "BUY_BIAS"]
    # A current signal must agree with the transparent score rule; backtest
    # performance alone cannot turn a weak latest setup into a BUY_BIAS.
    latest_signal = "BUY_BIAS" if latest["score"] >= 4 and supported else (
        "AVOID" if latest["score"] <= 1 else "WAIT"
    )
    return {
        "engine": "MarketIntel Historical-Only Predictive Decision Engine v1",
        "symbol": req.symbol.upper(),
        "as_of": bars[-1].timestamp,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "mode": "HISTORICAL_ONLY",
        "latest_signal": latest_signal,
        "latest_signal_score": latest["score"],
        "latest_signal_components": latest["components"],
        "latest_indicators": {k: v for k, v in latest.items() if k not in {"score", "components"}},
        "horizon_decisions": results,
        "decision_summary": "HISTORICAL_RESEARCH_ONLY; no trade permission and no order can be placed.",
        "research_signal": latest_signal,
        "trade_permission": "NO_TRADE",
        "execution_eligible": False,
        "data_provenance": {
            "source_references": req.source_references,
            "authenticated_by_marketintel": False,
            "as_of": bars[-1].timestamp,
            "warning": "Caller-supplied historical bars are not independently authenticated. This is a historical research decision, not a live quote or executable order."
        },
        "policy": {
            "live_feed_required_for_historical_analysis": False,
            "orders_placed": False,
            "probabilities_fabricated": False,
            "execution_status": "BROKER_EXECUTION_DISABLED; NO_TRADE",
        },
    }


@router.get("/decision/{symbol}")
def historical_decision_from_store(
    symbol: str,
    exchange: Literal["NSE", "BSE"] = "NSE",
    horizon: Literal["SHORT", "MID", "LONG"] = "SHORT",
    minimum_signals: int = 30,
    cost_bps_round_trip: float = 20.0,
):
    """Run the historical model directly on already-ingested exchange EOD bars."""
    from exchange_intelligence import _bars, verify_adjustment_manifest

    clean_symbol = "".join(ch for ch in symbol.upper() if ch.isalnum() or ch in "._-")[:32]
    if not clean_symbol:
        from fastapi import HTTPException
        raise HTTPException(422, "A valid exchange symbol is required.")
    try:
        rows = _bars(exchange, clean_symbol, "1900-01-01", "9999-12-31")
    except Exception as exc:
        from fastapi import HTTPException
        raise HTTPException(503, "Historical bar store unavailable: " + type(exc).__name__) from exc
    if len(rows) < 600:
        from fastapi import HTTPException
        raise HTTPException(422, {
            "code": "INSUFFICIENT_HISTORICAL_BARS",
            "symbol": clean_symbol, "exchange": exchange, "available_bars": len(rows),
            "required_bars": 600,
            "next_step": "Ingest at least 600 completed daily sessions using the official NSE EOD adapter."
        })
    raw_rows = [row for row in rows if row.get("adjustment_status") != "ADJUSTED_TOTAL_RETURN"
                or not row.get("adjustment_manifest_sha256")
                or len(str(row.get("adjustment_manifest_sha256"))) != 64
                or any(row.get(k) is None for k in ("adjusted_open","adjusted_high","adjusted_low","adjusted_close"))]
    if raw_rows:
        from fastapi import HTTPException
        raise HTTPException(422, {
            "code": "UNADJUSTED_DATA",
            "symbol": clean_symbol, "exchange": exchange, "available_bars": len(rows),
            "unadjusted_rows": len(raw_rows), "required_adjustment": "ADJUSTED_TOTAL_RETURN",
            "required_manifest": "SHA-256 adjustment manifest",
            "next_step": "Validate point-in-time corporate actions, write adjusted OHLC and manifest hash, then rerun."
        })
    manifest_hashes = {str(row.get("adjustment_manifest_sha256", "")) for row in rows}
    if len(manifest_hashes) != 1:
        from fastapi import HTTPException
        raise HTTPException(422, {
            "code": "ADJUSTMENT_MANIFEST_MISMATCH",
            "symbol": clean_symbol, "manifest_count": len(manifest_hashes),
            "next_step": "Use one validated point-in-time adjustment manifest for the full decision window."
        })
    manifest_hash = next(iter(manifest_hashes))
    if not verify_adjustment_manifest(manifest_hash):
        from fastapi import HTTPException
        raise HTTPException(422, {
            "code": "UNVERIFIED_ADJUSTMENT_MANIFEST",
            "symbol": clean_symbol, "manifest_sha256": manifest_hash,
            "next_step": "Register and verify the adjustment manifest in mi_data_manifests before any stored decision."
        })
    rows = rows[-10000:]
    bars = []
    for row in rows:
        day = datetime.fromisoformat(str(row["trade_date"])).date()
        timestamp = datetime.combine(day, dt_time(15, 30), tzinfo=ZoneInfo("Asia/Kolkata")).isoformat()
        bars.append(DailyBar(
            timestamp=timestamp, open=row["adjusted_open"], high=row["adjusted_high"], low=row["adjusted_low"],
            close=row["adjusted_close"], volume=row["volume"]
        ))
    req = HistoricalDecisionRequest(
        symbol=clean_symbol, bars=bars, horizons=[horizon],
        minimum_signals=minimum_signals, cost_bps_round_trip=cost_bps_round_trip,
        source_references=sorted({str(x.get("source_url", "")) for x in rows if x.get("source_url")})[:20]
    )
    result = historical_decision(req)
    result["exchange"] = exchange
    result["data_source"] = "MarketIntel exchange EOD historical store"
    result["historical_rows_available"] = len(rows)
    result["data_provenance"]["storage_source"] = "mi_exchange_bars"
    result["data_provenance"]["adjustment_status"] = "ADJUSTED_TOTAL_RETURN"
    result["data_provenance"]["adjustment_manifest_sha256"] = manifest_hash
    result["data_provenance"]["dataset_classes"] = sorted({str(x.get("dataset_class")) for x in rows})
    result["data_provenance"]["provenance_verified"] = True
    result["data_provenance"]["adjustment_manifest_registered"] = True
    result["trade_permission"] = "NO_TRADE"
    result["execution_eligible"] = False
    return result
