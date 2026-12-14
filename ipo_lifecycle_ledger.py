"""Durable IPO lifecycle and realized-outcome ledger.

Only source-attributed, rights-permitted records can be persisted. This module
stores observations; it does not scrape exchange data or invent missing prices.
"""
from __future__ import annotations
import hashlib, json, os, re, sqlite3
from datetime import datetime, timezone
from urllib.parse import urlparse
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field, model_validator

router=APIRouter(prefix="/api/ipo/ledger",tags=["IPO Lifecycle & Outcomes"])
EVENTS={"DRHP_FILED","RHP_FILED","PRICE_BAND_ANNOUNCED","ANCHOR_ALLOCATION",
        "SUBSCRIPTION_SNAPSHOT","ISSUE_CLOSED","ALLOTMENT","LISTING","LOCKUP_EXPIRY",
        "POST_LISTING_REVIEW","WITHDRAWN","POSTPONED"}
RIGHTS={"PUBLIC_PERMITTED","LICENSED"}

def now(): return datetime.now(timezone.utc)
def validate_source(url,rights,digest):
    if urlparse(url).scheme!="https": raise ValueError("Source URL must use HTTPS.")
    if rights not in RIGHTS: raise ValueError("Only rights-permitted evidence can enter the durable IPO ledger.")
    if not re.fullmatch(r"[0-9a-fA-F]{64}",digest or ""): raise ValueError("A valid SHA-256 document hash is required.")

def connect():
    db=os.getenv("DATABASE_URL","").strip()
    if db:
        import psycopg
        from psycopg.rows import dict_row
        c=psycopg.connect(db,sslmode="require",row_factory=dict_row)
        c.execute("""CREATE TABLE IF NOT EXISTS ipo_lifecycle_events(
            id BIGSERIAL PRIMARY KEY,ipo_id TEXT NOT NULL,company TEXT NOT NULL,event_type TEXT NOT NULL,
            occurred_at TIMESTAMPTZ NOT NULL,source_url TEXT NOT NULL,source_hash TEXT NOT NULL,
            rights_status TEXT NOT NULL,payload_json JSONB NOT NULL,
            UNIQUE(ipo_id,event_type,occurred_at,source_hash))""")
        c.execute("CREATE INDEX IF NOT EXISTS idx_ipo_lifecycle_lookup ON ipo_lifecycle_events(ipo_id,occurred_at)")
        c.execute("""CREATE TABLE IF NOT EXISTS ipo_realized_outcomes(
            id BIGSERIAL PRIMARY KEY,ipo_id TEXT NOT NULL UNIQUE,company TEXT NOT NULL,
            issue_price DOUBLE PRECISION NOT NULL,listing_open DOUBLE PRECISION,listing_close DOUBLE PRECISION,
            day1_close DOUBLE PRECISION,day5_close DOUBLE PRECISION,day20_close DOUBLE PRECISION,
            day60_close DOUBLE PRECISION,allotment_date TIMESTAMPTZ,listing_date TIMESTAMPTZ NOT NULL,
            captured_at TIMESTAMPTZ NOT NULL,source_url TEXT NOT NULL,source_hash TEXT NOT NULL,
            rights_status TEXT NOT NULL,payload_json JSONB NOT NULL)""")
        c.commit()
        return c,True
    path=os.getenv("MARKETINTEL_DB","marketintel_v12.db")
    c=sqlite3.connect(path); c.row_factory=sqlite3.Row
    c.execute("""CREATE TABLE IF NOT EXISTS ipo_lifecycle_events(
        id INTEGER PRIMARY KEY AUTOINCREMENT,ipo_id TEXT NOT NULL,company TEXT NOT NULL,event_type TEXT NOT NULL,
        occurred_at TEXT NOT NULL,source_url TEXT NOT NULL,source_hash TEXT NOT NULL,
        rights_status TEXT NOT NULL,payload_json TEXT NOT NULL,
        UNIQUE(ipo_id,event_type,occurred_at,source_hash))""")
    c.execute("CREATE INDEX IF NOT EXISTS idx_ipo_lifecycle_lookup ON ipo_lifecycle_events(ipo_id,occurred_at)")
    c.execute("""CREATE TABLE IF NOT EXISTS ipo_realized_outcomes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,ipo_id TEXT NOT NULL UNIQUE,company TEXT NOT NULL,
        issue_price REAL NOT NULL,listing_open REAL,listing_close REAL,day1_close REAL,day5_close REAL,
        day20_close REAL,day60_close REAL,allotment_date TEXT,listing_date TEXT NOT NULL,
        captured_at TEXT NOT NULL,source_url TEXT NOT NULL,source_hash TEXT NOT NULL,
        rights_status TEXT NOT NULL,payload_json TEXT NOT NULL)""")
    c.commit()
    return c,False

class LifecycleEvent(BaseModel):
    ipo_id:str=Field(min_length=2,max_length=100)
    company:str=Field(min_length=2,max_length=180)
    event_type:str
    occurred_at:datetime
    source_url:str
    source_hash:str
    rights_status:str
    details:dict=Field(default_factory=dict)
    @model_validator(mode="after")
    def validate(self):
        if self.event_type not in EVENTS: raise ValueError("Unsupported lifecycle event type.")
        if self.occurred_at.tzinfo is None or self.occurred_at>now(): raise ValueError("Event time must be timezone-aware and not future-dated.")
        validate_source(self.source_url,self.rights_status,self.source_hash)
        if len(json.dumps(self.details,default=str).encode())>12000: raise ValueError("Event details exceed 12 KB.")
        return self

class RealizedOutcome(BaseModel):
    ipo_id:str=Field(min_length=2,max_length=100)
    company:str=Field(min_length=2,max_length=180)
    issue_price:float=Field(gt=0)
    listing_open:float|None=Field(default=None,gt=0)
    listing_close:float|None=Field(default=None,gt=0)
    day1_close:float|None=Field(default=None,gt=0)
    day5_close:float|None=Field(default=None,gt=0)
    day20_close:float|None=Field(default=None,gt=0)
    day60_close:float|None=Field(default=None,gt=0)
    allotment_date:datetime|None=None
    listing_date:datetime
    source_url:str
    source_hash:str
    rights_status:str
    @model_validator(mode="after")
    def validate(self):
        if self.listing_date.tzinfo is None or self.listing_date>now(): raise ValueError("Listing date must be timezone-aware and not future-dated.")
        if self.allotment_date and (self.allotment_date.tzinfo is None or self.allotment_date>self.listing_date): raise ValueError("Allotment date must precede listing date.")
        validate_source(self.source_url,self.rights_status,self.source_hash)
        return self

def _return(price,issue):
    return round((price/issue-1)*100,4) if price is not None else None

@router.post("/events")
def record_event(event:LifecycleEvent):
    payload=event.model_dump(mode="json")
    c,pg=connect()
    try:
        if pg:
            row=c.execute("""INSERT INTO ipo_lifecycle_events
            (ipo_id,company,event_type,occurred_at,source_url,source_hash,rights_status,payload_json)
            VALUES(%s,%s,%s,%s,%s,%s,%s,%s::jsonb)
            ON CONFLICT(ipo_id,event_type,occurred_at,source_hash) DO NOTHING RETURNING id""",
            (event.ipo_id,event.company,event.event_type,event.occurred_at,event.source_url,event.source_hash,event.rights_status,json.dumps(payload))).fetchone()
            c.commit()
            if row: return {"status":"RECORDED","id":row["id"],"ipo_id":event.ipo_id,"event_type":event.event_type}
            row=c.execute("SELECT id FROM ipo_lifecycle_events WHERE ipo_id=%s AND event_type=%s AND occurred_at=%s AND source_hash=%s",
              (event.ipo_id,event.event_type,event.occurred_at,event.source_hash)).fetchone()
        else:
            cur=c.execute("""INSERT OR IGNORE INTO ipo_lifecycle_events
            (ipo_id,company,event_type,occurred_at,source_url,source_hash,rights_status,payload_json)
            VALUES(?,?,?,?,?,?,?,?)""",(event.ipo_id,event.company,event.event_type,event.occurred_at.isoformat(),
              event.source_url,event.source_hash,event.rights_status,json.dumps(payload)))
            c.commit()
            if cur.rowcount: return {"status":"RECORDED","id":cur.lastrowid,"ipo_id":event.ipo_id,"event_type":event.event_type}
            row=c.execute("SELECT id FROM ipo_lifecycle_events WHERE ipo_id=? AND event_type=? AND occurred_at=? AND source_hash=?",
              (event.ipo_id,event.event_type,event.occurred_at.isoformat(),event.source_hash)).fetchone()
        return {"status":"DUPLICATE_IGNORED","id":row["id"],"ipo_id":event.ipo_id,"event_type":event.event_type}
    finally: c.close()

@router.get("/{ipo_id}/events")
def list_events(ipo_id:str):
    c,pg=connect()
    try:
        rows=c.execute("SELECT id,company,event_type,occurred_at,source_url,source_hash,rights_status,payload_json FROM ipo_lifecycle_events WHERE ipo_id=%s ORDER BY occurred_at,id" if pg else "SELECT id,company,event_type,occurred_at,source_url,source_hash,rights_status,payload_json FROM ipo_lifecycle_events WHERE ipo_id=? ORDER BY occurred_at,id",(ipo_id,)).fetchall()
        items=[]
        for r in rows:
            d=dict(r); p=d.pop("payload_json")
            if isinstance(p,str): p=json.loads(p)
            d["details"]=p.get("details",{}) if isinstance(p,dict) else {}
            items.append(d)
        return {"ipo_id":ipo_id,"event_count":len(items),"events":items}
    finally: c.close()

@router.post("/outcomes")
def record_outcome(outcome:RealizedOutcome):
    payload=outcome.model_dump(mode="json")
    returns={k:_return(getattr(outcome,k),outcome.issue_price) for k in
             ("listing_open","listing_close","day1_close","day5_close","day20_close","day60_close")}
    c,pg=connect()
    try:
        if pg:
            row=c.execute("""INSERT INTO ipo_realized_outcomes
            (ipo_id,company,issue_price,listing_open,listing_close,day1_close,day5_close,day20_close,day60_close,
             allotment_date,listing_date,captured_at,source_url,source_hash,rights_status,payload_json)
            VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s::jsonb)
            ON CONFLICT(ipo_id) DO UPDATE SET
            listing_open=EXCLUDED.listing_open,listing_close=EXCLUDED.listing_close,day1_close=EXCLUDED.day1_close,
            day5_close=EXCLUDED.day5_close,day20_close=EXCLUDED.day20_close,day60_close=EXCLUDED.day60_close,
            captured_at=EXCLUDED.captured_at,source_url=EXCLUDED.source_url,source_hash=EXCLUDED.source_hash,
            rights_status=EXCLUDED.rights_status,payload_json=EXCLUDED.payload_json RETURNING id""",
            (outcome.ipo_id,outcome.company,outcome.issue_price,outcome.listing_open,outcome.listing_close,
             outcome.day1_close,outcome.day5_close,outcome.day20_close,outcome.day60_close,outcome.allotment_date,
             outcome.listing_date,now(),outcome.source_url,outcome.source_hash,outcome.rights_status,json.dumps(payload))).fetchone()
            c.commit()
        else:
            c.execute("""INSERT INTO ipo_realized_outcomes
            (ipo_id,company,issue_price,listing_open,listing_close,day1_close,day5_close,day20_close,day60_close,
             allotment_date,listing_date,captured_at,source_url,source_hash,rights_status,payload_json)
            VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
            ON CONFLICT(ipo_id) DO UPDATE SET listing_open=excluded.listing_open,listing_close=excluded.listing_close,
            day1_close=excluded.day1_close,day5_close=excluded.day5_close,day20_close=excluded.day20_close,
            day60_close=excluded.day60_close,captured_at=excluded.captured_at,source_url=excluded.source_url,
            source_hash=excluded.source_hash,rights_status=excluded.rights_status,payload_json=excluded.payload_json""",
            (outcome.ipo_id,outcome.company,outcome.issue_price,outcome.listing_open,outcome.listing_close,
             outcome.day1_close,outcome.day5_close,outcome.day20_close,outcome.day60_close,
             outcome.allotment_date.isoformat() if outcome.allotment_date else None,outcome.listing_date.isoformat(),
             now().isoformat(),outcome.source_url,outcome.source_hash,outcome.rights_status,json.dumps(payload)))
            c.commit()
            row=c.execute("SELECT id FROM ipo_realized_outcomes WHERE ipo_id=?",(outcome.ipo_id,)).fetchone()
        return {"status":"UPSERTED","id":row["id"],"ipo_id":outcome.ipo_id,
                "listing_returns_pct":returns,"source_rights":outcome.rights_status}
    finally: c.close()

@router.get("/outcomes/summary")
def outcome_summary():
    c,pg=connect()
    try:
        row=c.execute("SELECT COUNT(*) AS count,AVG(CASE WHEN listing_close IS NOT NULL THEN (listing_close/issue_price-1)*100 END) AS avg_listing_close_return_pct,AVG(CASE WHEN day20_close IS NOT NULL THEN (day20_close/issue_price-1)*100 END) AS avg_day20_return_pct FROM ipo_realized_outcomes").fetchone()
        return {"outcome_count":row["count"],"average_listing_close_return_pct":round(row["avg_listing_close_return_pct"],4) if row["avg_listing_close_return_pct"] is not None else None,
                "average_day20_return_pct":round(row["avg_day20_return_pct"],4) if row["avg_day20_return_pct"] is not None else None,
                "model_training_approved":False,"warning":"A complete, representative point-in-time universe and validation are required before training or probability calibration."}
    finally: c.close()
