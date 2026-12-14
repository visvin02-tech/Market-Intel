import re
from pathlib import Path


def test_live_smoke_sha_matches_latest_logged_render_app_deployment():
    root = Path(__file__).resolve().parents[1]
    workflow = (root / ".github" / "workflows" / "production-live-acceptance-smoke.yml").read_text(encoding="utf-8")
    logbook = (root / "docs" / "COMPLETION_PROGRAMME_LOGBOOK.md").read_text(encoding="utf-8")
    match = re.search(r"EXPECTED_APP_SHA:\s*([0-9a-f]{40})", workflow)
    # Ignore the separate forecast service SHA; this smoke targets the main Render app.
    deployed = re.findall(r"(?i)(?:main Render|Render main|main application)[^\n]*app SHA `([0-9a-f]{40})`", logbook)
    assert match is not None
    assert deployed
    assert match.group(1) == deployed[-1]
