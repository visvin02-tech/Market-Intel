from types import SimpleNamespace

import github_oidc


def valid_claims():
    return {
        "repository": github_oidc.REPOSITORY,
        "repository_id": github_oidc.REPOSITORY_ID,
        "ref": github_oidc.MAIN_REF,
        "workflow_ref": github_oidc.WORKFLOW_REF,
        "event_name": "workflow_dispatch",
    }


def install_fake_verifier(monkeypatch, claims):
    class FakeJwks:
        def get_signing_key_from_jwt(self, token):
            assert token == "short-lived-test-jwt"
            return SimpleNamespace(key="public-key")
    monkeypatch.setattr(github_oidc, "_jwks_client", lambda: FakeJwks())
    monkeypatch.setattr(github_oidc.jwt, "decode", lambda *args, **kwargs: claims)


def test_valid_nse_workflow_oidc_is_accepted(monkeypatch):
    claims = valid_claims()
    install_fake_verifier(monkeypatch, claims)
    assert github_oidc.verify_github_actions_oidc(
        "short-lived-test-jwt", "POST", "/api/exchange-intelligence/ingest/nse-history"
    )


def test_valid_oidc_is_limited_to_admin_logbook_and_ingestion_routes(monkeypatch):
    install_fake_verifier(monkeypatch, valid_claims())
    assert github_oidc.verify_github_actions_oidc(
        "short-lived-test-jwt", "GET", "/api/admin/development-logbook"
    )
    assert not github_oidc.verify_github_actions_oidc(
        "short-lived-test-jwt", "POST", "/api/historical/decision"
    )
    assert not github_oidc.verify_github_actions_oidc(
        "short-lived-test-jwt", "DELETE", "/api/admin/development-logbook"
    )


def test_oidc_rejects_wrong_repository_branch_workflow_and_event(monkeypatch):
    for key, value in [
        ("repository", "attacker/other-repo"),
        ("repository_id", "123"),
        ("ref", "refs/heads/feature"),
        ("workflow_ref", "visvin02-tech/Market-Intel/.github/workflows/other.yml@refs/heads/main"),
        ("event_name", "pull_request_target"),
    ]:
        claims = valid_claims()
        claims[key] = value
        install_fake_verifier(monkeypatch, claims)
        assert not github_oidc.verify_github_actions_oidc(
            "short-lived-test-jwt", "POST", "/api/exchange-intelligence/ingest/nse-history"
        ), key


def test_oidc_rejects_invalid_signature_or_claim_validation(monkeypatch):
    class FakeJwks:
        def get_signing_key_from_jwt(self, token):
            return SimpleNamespace(key="public-key")
    monkeypatch.setattr(github_oidc, "_jwks_client", lambda: FakeJwks())
    def fail(*args, **kwargs):
        raise ValueError("invalid signature")
    monkeypatch.setattr(github_oidc.jwt, "decode", fail)
    assert not github_oidc.verify_github_actions_oidc(
        "short-lived-test-jwt", "POST", "/api/exchange-intelligence/ingest/nse-history"
    )


def test_oidc_rejects_empty_oversized_or_wrong_audience_request(monkeypatch):
    install_fake_verifier(monkeypatch, valid_claims())
    assert not github_oidc.verify_github_actions_oidc("", "POST", "/api/exchange-intelligence/ingest/nse-history")
    assert not github_oidc.verify_github_actions_oidc("x" * 8193, "POST", "/api/exchange-intelligence/ingest/nse-history")
    assert not github_oidc.verify_github_actions_oidc("short-lived-test-jwt", "GET", "/api/health")
