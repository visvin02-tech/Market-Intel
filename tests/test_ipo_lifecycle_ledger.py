from datetime import datetime, timezone, timedelta
import pytest
from ipo_lifecycle_ledger import LifecycleEvent, RealizedOutcome, record_event, list_events, record_outcome, outcome_summary

def event(**kw):
    now=datetime.now(timezone.utc)
    data={"ipo_id":"DEMO-2026","company":"Demo Ltd","event_type":"RHP_FILED","occurred_at":now,
      "source_url":"https://www.nseindia.com/rhp","source_hash":"a"*64,"rights_status":"PUBLIC_PERMITTED",
      "details":{"document":"RHP"}}
    data.update(kw)
    return LifecycleEvent(**data)

def test_event_ledger_is_idempotent(monkeypatch,tmp_path):
    monkeypatch.delenv("DATABASE_URL",raising=False); monkeypatch.setenv("MARKETINTEL_DB",str(tmp_path/"ledger.db"))
    same_event=event()
    first=record_event(same_event); second=record_event(same_event)
    assert first["status"]=="RECORDED"
    assert second["status"]=="DUPLICATE_IGNORED"
    assert list_events("DEMO-2026")["event_count"]==1

def test_event_rejects_unknown_rights():
    with pytest.raises(ValueError,match="rights-permitted"):
        event(rights_status="UNKNOWN")

def test_outcome_records_returns_and_summary(monkeypatch,tmp_path):
    monkeypatch.delenv("DATABASE_URL",raising=False); monkeypatch.setenv("MARKETINTEL_DB",str(tmp_path/"outcomes.db"))
    now=datetime.now(timezone.utc)
    x=RealizedOutcome(ipo_id="DEMO-2026",company="Demo Ltd",issue_price=100,listing_open=120,
      listing_close=115,day1_close=110,day5_close=105,day20_close=90,listing_date=now,
      source_url="https://www.bseindia.com/listing",source_hash="b"*64,rights_status="LICENSED")
    result=record_outcome(x)
    assert result["listing_returns_pct"]["listing_open"]==20
    assert result["listing_returns_pct"]["day20_close"]==-10
    assert outcome_summary()["outcome_count"]==1

def test_outcome_rejects_unpermitted_source():
    now=datetime.now(timezone.utc)
    with pytest.raises(ValueError,match="rights-permitted"):
      RealizedOutcome(ipo_id="DEMO-2026",company="Demo Ltd",issue_price=100,listing_date=now,
       source_url="https://bseindia.com/listing",source_hash="b"*64,rights_status="UNKNOWN")
