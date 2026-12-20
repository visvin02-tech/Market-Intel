"""OrderBlock benchmark intelligence for MarketIntel research.

Pure candle-derived calculations. No vendor scraping, data feed, execution,
investment advice, or claim that detected zones represent actual resting orders.
All outputs are research-only and force NO_TRADE.
"""
from __future__ import annotations

from datetime import datetime, timezone
from statistics import median
from typing import Literal
from fastapi import APIRouter
from pydantic import BaseModel, Field, model_validator

router = APIRouter(prefix="/api/orderblock", tags=["OrderBlock Research"])

class Candle(BaseModel):
    timestamp: str
    open: float = Field(gt=0)
    high: float = Field(gt=0)
    low: float = Field(gt=0)
    close: float = Field(gt=0)
    volume: float = Field(ge=0)
    closed: bool = True

    @model_validator(mode="after")
    def valid_ohlc(self):
        if self.high < max(self.open, self.close, self.low):
            raise ValueError("high must be >= open, close and low")
        if self.low > min(self.open, self.close, self.high):
            raise ValueError("low must be <= open, close and high")
        if not self.closed:
            raise ValueError("Only completed candles are accepted")
        try:
            dt = datetime.fromisoformat(self.timestamp.replace("Z", "+00:00"))
            if dt.tzinfo is None:
                raise ValueError("timezone required")
        except Exception as exc:
            raise ValueError("timestamp must be ISO-8601 with timezone") from exc
        return self

class ScanRequest(BaseModel):
    symbol: str = Field(min_length=1, max_length=32)
    timeframe: Literal["5m", "15m", "1d"]
    candles: list[Candle] = Field(min_length=30, max_length=3000)
    normal_daily_range: float = Field(gt=0)
    source_name: str = Field(min_length=2, max_length=120)
    source_class: Literal["EXCHANGE", "BROKER", "AUTHORIZED_PROVIDER", "USER_SUPPLIED"]
    source_url: str = ""
    source_observed_at: str
    rights_status: Literal["PERSONAL_RESEARCH_ONLY", "PRODUCT_CLEARED", "UNKNOWN"] = "UNKNOWN"

    @model_validator(mode="after")
    def chronological(self):
        parsed = [datetime.fromisoformat(x.timestamp.replace("Z", "+00:00")) for x in self.candles]
        if any(parsed[i] >= parsed[i+1] for i in range(len(parsed)-1)):
            raise ValueError("candles must be strictly chronological")
        if any(x.high < x.low for x in self.candles):
            raise ValueError("invalid candle range")
        return self

def _strength(candles, normal_daily_range):
    first = candles[0].open
    hi = max(x.high for x in candles)
    lo = min(x.low for x in candles)
    last = candles[-1].close
    up, down = max(0.0, hi-first), max(0.0, first-lo)
    dominant = "BULLISH" if up > down else "BEARISH" if down > up else "BALANCED"
    # OrderBlock.com-style one-sided filter: dominant side must exceed 2x the other.
    clean = (up > 2*down) if up >= down else (down > 2*up)
    a_score = (max(up, down)/normal_daily_range) if clean else 0.0
    # OrderBlocks.in-style retention: penalise the portion of the excursion given back.
    if dominant == "BULLISH":
        excursion, giveback = up, max(0.0, hi-last)
    elif dominant == "BEARISH":
        excursion, giveback = down, max(0.0, last-lo)
    else:
        excursion, giveback = 0.0, 0.0
    retention = max(0.0, 1.0-giveback/excursion) if excursion > 0 else 0.0
    b_score = (excursion/normal_daily_range)*retention
    return {
        "direction": dominant, "one_sided_filter_pass": clean,
        "benchmark_a_normalized_excursion": round(a_score, 4),
        "benchmark_b_retained_strength": round(b_score, 4),
        "excursion_from_open_pct": round((max(up,down)/first)*100, 4),
        "retained_fraction": round(retention, 4),
        "note": "Descriptive session strength only; not a prediction."
    }

def _zones(candles, lookback=10, displacement_multiple=1.5):
    bodies = [abs(x.close-x.open) for x in candles]
    zones = []
    for i in range(20, len(candles)):
        c = candles[i]
        baseline = median(bodies[max(0,i-20):i])
        prior_high = max(x.high for x in candles[max(0,i-lookback):i])
        prior_low = min(x.low for x in candles[max(0,i-lookback):i])
        bullish = c.close > c.open and c.close > prior_high and bodies[i] >= displacement_multiple*max(baseline, 1e-9)
        bearish = c.close < c.open and c.close < prior_low and bodies[i] >= displacement_multiple*max(baseline, 1e-9)
        if not (bullish or bearish):
            continue
        origin = None
        for j in range(i-1, max(-1,i-6), -1):
            x = candles[j]
            if (bullish and x.close < x.open) or (bearish and x.close > x.open):
                origin = (j,x)
                break
        if origin is None:
            continue
        j,x = origin
        low, high = min(x.open,x.close,x.low), max(x.open,x.close,x.high)
        after = candles[i+1:]
        invalid = any((z.close < low) if bullish else (z.close > high) for z in after)
        retests = sum(1 for z in after if z.low <= high and z.high >= low)
        zones.append({
            "direction": "DEMAND" if bullish else "SUPPLY",
            "formed_at": c.timestamp, "origin_candle_at": x.timestamp,
            "low": round(low,6), "high": round(high,6),
            "status": "INVALIDATED" if invalid else "FRESH" if retests == 0 else "TESTED_HOLDING",
            "retests_after_formation": retests,
            "confirmation": "completed candle displacement and close beyond prior swing",
            "lookahead_free_at_formation": True
        })
    return zones[-20:]

def _liquidity(candles, tolerance_pct=0.12, window=60):
    recent = candles[-window:]
    levels=[]
    for kind, vals in (("HIGH", [x.high for x in recent]), ("LOW", [x.low for x in recent])):
        clusters=[]
        for idx,value in enumerate(vals):
            match=next((g for g in clusters if abs(value-g[0])/max(g[0],1e-9)*100 <= tolerance_pct),None)
            if match is None: clusters.append([value,[idx]])
            else: match[1].append(idx)
        for group in clusters:
            if len(group[1]) >= 2:
                level=sum(vals[k] for k in group[1])/len(group[1])
                latest=recent[-1]
                swept=(latest.high>level and latest.close<level) if kind=="HIGH" else (latest.low<level and latest.close>level)
                levels.append({"side":kind,"level":round(level,6),"touches":len(group[1]),"swept_and_reclaimed":swept})
    return levels[-20:]

def analyse(req: ScanRequest):
    candles=req.candles
    strength=_strength(candles,req.normal_daily_range)
    zones=_zones(candles)
    liquidity=_liquidity(candles)
    observed=datetime.fromisoformat(req.source_observed_at.replace("Z","+00:00"))
    age=(datetime.now(timezone.utc)-observed.astimezone(timezone.utc)).total_seconds()/60
    provenance={
        "source_name":req.source_name,"source_class":req.source_class,
        "source_url":req.source_url,"observed_at":req.source_observed_at,
        "age_minutes":round(age,2),"rights_status":req.rights_status,
        "rights_gate":"PASS" if req.rights_status in ("PERSONAL_RESEARCH_ONLY","PRODUCT_CLEARED") else "BLOCKED",
        "freshness_gate":"PASS" if -5 <= age <= (10 if req.timeframe != "1d" else 1440) else "BLOCKED"
    }
    return {
        "symbol":req.symbol.upper(),"timeframe":req.timeframe,
        "strength":strength,"order_blocks":zones,"liquidity_levels":liquidity,
        "provenance":provenance,
        "research_status":"RESEARCH_ONLY",
        "decision":"NO_TRADE",
        "orders_placed":False,
        "limitations":[
            "A candle-derived order block is a price-pattern proxy, not proof of actual institutional orders.",
            "No live market-data connection is implied by this endpoint.",
            "No predictive edge is claimed; walk-forward validation is required."
        ]
    }


class MarketMapItem(BaseModel):
    symbol: str = Field(min_length=1, max_length=32)
    sector: str = Field(min_length=2, max_length=80)
    change_from_open_pct: float = Field(ge=-100, le=100)
    volume_ratio: float = Field(ge=0, le=1000)

class MarketMapRequest(BaseModel):
    as_of: str
    source_observed_at: str
    source_name: str = Field(min_length=2, max_length=120)
    source_class: Literal["EXCHANGE", "BROKER", "AUTHORIZED_PROVIDER", "USER_SUPPLIED"]
    rights_status: Literal["PERSONAL_RESEARCH_ONLY", "PRODUCT_CLEARED", "UNKNOWN"] = "UNKNOWN"
    expected_universe_count: int = Field(default=0, ge=0, le=1000)
    items: list[MarketMapItem] = Field(min_length=1, max_length=500)

    @model_validator(mode="after")
    def unique_symbols(self):
        symbols=[x.symbol.strip().upper() for x in self.items]
        if len(symbols)!=len(set(symbols)):
            raise ValueError("Market map must contain one row per symbol.")
        return self

@router.post("/market-map")
def market_map(req: MarketMapRequest):
    observed=datetime.fromisoformat(req.source_observed_at.replace("Z","+00:00"))
    age=(datetime.now(timezone.utc)-observed.astimezone(timezone.utc)).total_seconds()/60
    advancing=sum(1 for x in req.items if x.change_from_open_pct>0.05)
    declining=sum(1 for x in req.items if x.change_from_open_pct < -0.05)
    unchanged=len(req.items)-advancing-declining
    groups={}
    for x in req.items:
        groups.setdefault(x.sector.strip(),[]).append(x)
    sectors=[]
    for name, rows in groups.items():
        avg=sum(x.change_from_open_pct for x in rows)/len(rows)
        breadth=sum(1 for x in rows if x.change_from_open_pct>0.05)/len(rows)*100
        volume=sum(x.volume_ratio for x in rows)/len(rows)
        sectors.append({"sector":name,"average_change_from_open_pct":round(avg,4),
                        "advancing_breadth_pct":round(breadth,2),
                        "average_volume_ratio":round(volume,3),"stock_count":len(rows)})
    sectors.sort(key=lambda x:x["average_change_from_open_pct"],reverse=True)
    rights_ok=req.rights_status in ("PERSONAL_RESEARCH_ONLY","PRODUCT_CLEARED")
    fresh=-5 <= age <= 5
    coverage=(len(req.items)/req.expected_universe_count) if req.expected_universe_count else None
    return {
        "as_of":req.as_of,"universe_count":len(req.items),
        "coverage_ratio":round(min(coverage,1.0),4) if coverage is not None else None,
        "coverage_status":"COMPLETE" if coverage is not None and coverage>=1 else "PARTIAL" if coverage is not None else "UNKNOWN",
        "breadth":{"advancing":advancing,"declining":declining,"unchanged":unchanged,
                   "advance_decline_ratio":round(advancing/declining,3) if declining else None,
                   "advancing_pct":round(advancing/len(req.items)*100,2),
                   "declining_pct":round(declining/len(req.items)*100,2)},
        "sector_leadership":sectors,
        "provenance":{"source_name":req.source_name,"source_class":req.source_class,
                      "source_observed_at":req.source_observed_at,"age_minutes":round(age,2),
                      "freshness_gate":"PASS" if fresh else "BLOCKED",
                      "rights_status":req.rights_status,"rights_gate":"PASS" if rights_ok else "BLOCKED"},
        "research_status":"RESEARCH_ONLY","decision":"NO_TRADE","orders_placed":False,
        "note":"Descriptive breadth and sector leadership only; no predictive inference."
    }

@router.get("/health")
def health():
    return {"status":"ready","engine":"candle-derived order blocks, liquidity, dual benchmark strength",
            "data_feed_connected":False,"orders_placed":False,"decision":"NO_TRADE",
            "data_rights_default":"UNKNOWN_BLOCKED","research_only":True}

@router.post("/analyse")
def analyse_endpoint(req: ScanRequest):
    try:
        return analyse(req)
    except Exception as exc:
        return {"symbol":req.symbol.upper(),"research_status":"BLOCKED",
                "decision":"NO_TRADE","reason":type(exc).__name__,"orders_placed":False}
