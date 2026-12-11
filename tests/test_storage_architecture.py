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


def test_archive_verify_rejects_non_hex_digest_before_r2(monkeypatch):
    from fastapi import HTTPException
    import storage_architecture
    monkeypatch.setattr(storage_architecture, "r2_config", lambda: {
        "configured": False,
        "missing": ["R2_ACCOUNT_ID", "R2_ACCESS_KEY_ID", "R2_SECRET_ACCESS_KEY", "R2_BUCKET"],
        "endpoint": None,
    })
    try:
        storage_architecture.verify_archive_object(
            object_key="marketintel/exchange-bars/NSE/test.parquet",
            expected_sha256="not-a-digest",
        )
    except HTTPException as exc:
        assert exc.status_code == 422
    else:
        raise AssertionError("Invalid digest must be rejected before R2 configuration.")


def test_archive_verify_passes_digest_gate_before_reporting_missing_r2(monkeypatch):
    from fastapi import HTTPException
    import storage_architecture
    monkeypatch.setattr(storage_architecture, "r2_config", lambda: {
        "configured": False,
        "missing": ["R2_ACCOUNT_ID", "R2_ACCESS_KEY_ID", "R2_SECRET_ACCESS_KEY", "R2_BUCKET"],
        "endpoint": None,
    })
    try:
        storage_architecture.verify_archive_object(
            object_key="marketintel/exchange-bars/NSE/test.parquet",
            expected_sha256="a" * 64,
        )
    except HTTPException as exc:
        assert exc.status_code == 503
    else:
        raise AssertionError("Valid digest must proceed to the missing-R2 configuration gate.")
