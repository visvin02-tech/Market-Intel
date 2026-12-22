import re
from pathlib import Path


def test_live_smoke_sha_is_event_aware_and_covers_forecast_proxy_changes():
    root = Path(__file__).resolve().parents[1]
    workflow = (root / ".github" / "workflows" / "production-live-acceptance-smoke.yml").read_text(encoding="utf-8")
    logbook = (root / "docs" / "COMPLETION_PROGRAMME_LOGBOOK.md").read_text(encoding="utf-8")
    match = re.search(r"EXPECTED_APP_SHA:(.*)", workflow)
    deployed = re.findall(r"app SHA `([0-9a-f]{40})`", logbook)
    assert match is not None
    assert deployed
    expression = match.group(1).strip()
    # PR smoke checks target the pinned release; push/manual runs target the
    # exact commit that caused the run. The currently deployed main SHA is
    # recorded in the logbook, but is not expected to be hard-coded here.
    assert re.fullmatch(
        r"\$\{\{\s*github\.event_name == 'pull_request'\s*&&\s*'[0-9a-f]{40}'\s*\|\|\s*github\.sha\s*\}\}",
        expression,
    )
    assert re.fullmatch(r"[0-9a-f]{40}", deployed[-1])
    assert '"forecast_integration.py"' in workflow
    assert '"forecast_rate_limit.py"' in workflow
    assert "release_deadline=time.monotonic()+300" in workflow
    assert "reported==expected" in workflow
    assert "retry_transient_http and e.code in (502,503,504)" in workflow
    assert "retry_transient_http=True" in workflow
    assert "time.sleep(15)" in workflow
    assert "queue: max" in workflow
    assert "cancel-in-progress: false" in workflow
