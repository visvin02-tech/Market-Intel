import hashlib
import pytest
import ipo_evidence_provenance as m

def test_rejects_unapproved_host(monkeypatch):
    monkeypatch.setattr(m.socket,"getaddrinfo",lambda *a,**k:[(None,None,None,None,("8.8.8.8",443))])
    item=m.Item(url="https://example.com/a",claim="Revenue grew substantially",factor="financial_quality")
    with pytest.raises(ValueError,match="not on"): m.capture_one(item,{"nseindia.com"})

def test_rejects_private_ip(monkeypatch):
    monkeypatch.setattr(m.socket,"getaddrinfo",lambda *a,**k:[(None,None,None,None,("127.0.0.1",443))])
    item=m.Item(url="https://nseindia.com/a",claim="Revenue grew substantially",factor="financial_quality")
    with pytest.raises(ValueError,match="non-public"): m.capture_one(item,{"nseindia.com"})

def test_capture_hashes_and_requires_human_review(monkeypatch,tmp_path):
    monkeypatch.setattr(m.socket,"getaddrinfo",lambda *a,**k:[(None,None,None,None,("8.8.8.8",443))])
    monkeypatch.setenv("MARKETINTEL_DB",str(tmp_path/"test.db")); monkeypatch.delenv("DATABASE_URL",raising=False)
    body=b"<html><script>secret</script><p>Revenue 100</p></html>"
    class R:
        status_code=200; headers={"Content-Type":"text/html"}
        def iter_content(self,n): yield body
        def close(self): pass
    monkeypatch.setattr(m.requests,"get",lambda *a,**k:R())
    item=m.Item(url="https://nseindia.com/a",claim="Revenue grew substantially",factor="financial_quality")
    out=m.capture_one(item,{"nseindia.com"})
    assert out["content_sha256"]==hashlib.sha256(body).hexdigest()
    assert out["claim_verified"] is False and out["human_review_required"] is True
    assert "secret" not in out["excerpt"]

def test_redirects_are_blocked(monkeypatch):
    monkeypatch.setattr(m.socket,"getaddrinfo",lambda *a,**k:[(None,None,None,None,("8.8.8.8",443))])
    class R:
        status_code=302; headers={}
        def close(self): pass
    monkeypatch.setattr(m.requests,"get",lambda *a,**k:R())
    item=m.Item(url="https://nseindia.com/a",claim="Revenue grew substantially",factor="financial_quality")
    with pytest.raises(ValueError,match="Redirect"): m.capture_one(item,{"nseindia.com"})
