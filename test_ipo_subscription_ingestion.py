from datetime import datetime,timezone
import pytest
from pydantic import ValidationError
from ipo_subscription_ingestion import SubscriptionRecord

def payload():
 return {"issuer":"Example Ltd","issue_id":"EXAMPLE-IPO","stage":"DAY1","qib_x":1.2,
  "observed_at":datetime.now(timezone.utc).isoformat(),"source_url":"https://www.nseindia.in/market-data/all-upcoming-issues-ipo"}

def test_official_subscription_record_accepted():
 r=SubscriptionRecord(**payload())
 assert r.qib_x==1.2 and r.nii_x is None

def test_third_party_subscription_source_rejected():
 p=payload();p["source_url"]="https://example.com/ipo"
 with pytest.raises(ValidationError): SubscriptionRecord(**p)

def test_future_subscription_timestamp_rejected():
 p=payload();p["observed_at"]="2999-01-01T00:00:00+00:00"
 with pytest.raises(ValidationError): SubscriptionRecord(**p)

def test_empty_subscription_record_rejected():
 p=payload();p["qib_x"]=None
 with pytest.raises(ValidationError): SubscriptionRecord(**p)
