import os
from storage_architecture import r2_config, storage_status


def test_r2_missing_configuration_is_explicit(monkeypatch):
    for key in ("R2_ACCOUNT_ID", "R2_ACCESS_KEY_ID", "R2_SECRET_ACCESS_KEY", "R2_BUCKET"):
        monkeypatch.delenv(key, raising=False)
    result = r2_config()
    assert result["configured"] is False
    assert set(result["missing"]) == {
        "R2_ACCOUNT_ID", "R2_ACCESS_KEY_ID", "R2_SECRET_ACCESS_KEY", "R2_BUCKET"
    }


def test_storage_status_never_claims_local_fallback(monkeypatch):
    monkeypatch.delenv("DATABASE_URL", raising=False)
    result = storage_status()
    assert result["database"] == "NOT_CONFIGURED"
    assert result["object_archive"] == "NOT_CONFIGURED"
    assert result["local_fallback"] is False
