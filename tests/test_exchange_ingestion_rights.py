import os

from exchange_intelligence import _nse_collection_permitted


def test_nse_collection_fails_closed_when_rights_flag_missing(monkeypatch):
    monkeypatch.delenv("MARKETINTEL_NSE_DATA_RIGHTS_APPROVED", raising=False)
    assert _nse_collection_permitted() is False


def test_nse_collection_fails_closed_for_false_or_unrecognised_values(monkeypatch):
    for value in ("false", "yes", "1", ""):
        monkeypatch.setenv("MARKETINTEL_NSE_DATA_RIGHTS_APPROVED", value)
        assert _nse_collection_permitted() is False


def test_nse_collection_opens_only_for_explicit_true(monkeypatch):
    monkeypatch.setenv("MARKETINTEL_NSE_DATA_RIGHTS_APPROVED", "true")
    assert _nse_collection_permitted() is True
