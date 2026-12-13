import importlib
import sqlite3

import pytest
from fastapi import HTTPException


def _load_main(monkeypatch, tmp_path):
    monkeypatch.setenv("MARKETINTEL_DB", str(tmp_path / "marketintel-logbook-test.db"))
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.setenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", "true")
    import main
    return importlib.reload(main)


def test_programme_logbook_append_hash_chain_and_append_only(monkeypatch, tmp_path):
    main = _load_main(monkeypatch, tmp_path)
    main.initialize_database_schema()
    main.initialize_database_schema()  # migration is idempotent

    req = main.ProgrammeLogbookRequest(
        event_type="CI_VALIDATION",
        summary="Three-barrier checks passed.",
        status="PASS",
        repo_branch="test-branch",
        commit_sha="a" * 40,
        workflow_run_id="12345",
        details={"workflow": "three-barrier", "barrier_count": 3},
    )
    first = main.append_programme_logbook_entry(req)
    second = main.append_programme_logbook_entry(req)

    assert first["status"] == "recorded"
    assert second["previous_hash"] == first["entry_hash"]
    assert second["entry_hash"] != first["entry_hash"]

    verification = main.verify_programme_logbook()
    assert verification["valid"] is True
    assert verification["verified_entries"] == 2

    conn = main.connect()
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("UPDATE programme_logbook SET summary=? WHERE id=1", ("tampered",))
    with pytest.raises(sqlite3.IntegrityError):
        conn.execute("DELETE FROM programme_logbook WHERE id=1")
    conn.close()


def test_programme_logbook_rejects_secret_like_detail_keys(monkeypatch, tmp_path):
    main = _load_main(monkeypatch, tmp_path)
    main.initialize_database_schema()
    req = main.ProgrammeLogbookRequest(
        event_type="DEPLOYMENT",
        summary="Deployment metadata.",
        status="PASS",
        details={"render": {"api_token": "must-not-be-stored"}},
    )
    with pytest.raises(HTTPException) as exc:
        main.append_programme_logbook_entry(req)
    assert exc.value.status_code == 422


def test_programme_logbook_detects_hash_chain_tampering(monkeypatch, tmp_path):
    main = _load_main(monkeypatch, tmp_path)
    main.initialize_database_schema()
    req = main.ProgrammeLogbookRequest(
        event_type="SOURCE_AUDIT",
        summary="Public source coverage recorded.",
        status="PARTIAL",
        details={"source": "NSE EOD"},
    )
    main.append_programme_logbook_entry(req)

    conn = main.connect()
    conn.execute("DROP TRIGGER mi_programme_logbook_no_update")
    conn.execute("UPDATE programme_logbook SET summary=? WHERE id=1", ("tampered",))
    conn.commit()
    conn.close()

    verification = main.verify_programme_logbook()
    assert verification["valid"] is False



def test_runtime_logbook_requires_durable_postgres(monkeypatch, tmp_path):
    main = _load_main(monkeypatch, tmp_path)
    main.initialize_database_schema()
    req = main.ProgrammeLogbookRequest(
        event_type="DEPLOYMENT",
        summary="Should not write to ephemeral SQLite.",
        status="BLOCKED",
    )
    with pytest.raises(HTTPException) as exc:
        main.programme_logbook_append(req)
    assert exc.value.status_code == 503
    assert main.programme_logbook_health()["status"] == "blocked"


def test_logbook_schema_is_not_created_without_feature_flag(monkeypatch, tmp_path):
    monkeypatch.setenv("MARKETINTEL_DB", str(tmp_path / "disabled-logbook.db"))
    monkeypatch.delenv("DATABASE_URL", raising=False)
    monkeypatch.delenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", raising=False)
    import main
    main = importlib.reload(main)
    main.initialize_database_schema()
    conn = sqlite3.connect(str(tmp_path / "disabled-logbook.db"))
    try:
        tables = {row[0] for row in conn.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall()}
        assert "programme_logbook" not in tables
    finally:
        conn.close()


def test_postgres_logbook_trigger_function_uses_dollar_quoted_body(monkeypatch):
    import main

    statements = []

    class FakeCursor:
        def fetchone(self):
            return None

    class FakePgCompat:
        def execute(self, sql, params=()):
            statements.append(sql)
            return FakeCursor()
        def commit(self):
            pass
        def close(self):
            pass

    monkeypatch.setenv("MARKETINTEL_ENABLE_PROGRAMME_LOGBOOK", "true")
    monkeypatch.setattr(main, "PgCompat", FakePgCompat)
    monkeypatch.setattr(main, "connect", lambda: FakePgCompat())
    main.initialize_database_schema()

    function_sql = next(sql for sql in statements if "CREATE OR REPLACE FUNCTION mi_programme_logbook_reject_mutation" in sql)
    assert "LANGUAGE plpgsql AS $$" in function_sql
    assert "END; $$" in function_sql
