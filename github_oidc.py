"""Narrow GitHub Actions OIDC trust for the official NSE ingestion workflow."""
from __future__ import annotations

from functools import lru_cache

import jwt
from jwt import PyJWKClient

ISSUER = "https://token.actions.githubusercontent.com"
AUDIENCE = "marketintel-nse-ingestion"
REPOSITORY = "visvin02-tech/Market-Intel"
REPOSITORY_ID = "1480302568"
MAIN_REF = "refs/heads/research/authenticated-continuous-ingestion-2026-12-18"
WORKFLOW_REF = f"{REPOSITORY}/.github/workflows/exchange-ingestion.yml@{MAIN_REF}"
ALLOWED_EVENTS = {"push", "schedule", "workflow_dispatch"}
ALLOWED_REQUESTS = {
    ("POST", "/api/exchange-intelligence/ingest/run"),
    ("GET", "/api/exchange-intelligence/health"),
    ("GET", "/api/admin/development-logbook"),
    ("POST", "/api/admin/development-logbook"),
}


@lru_cache(maxsize=1)
def _jwks_client():
    return PyJWKClient(
        f"{ISSUER}/.well-known/jwks",
        cache_keys=True,
        lifespan=3600,
    )


def verify_github_actions_oidc(token: str, method: str, path: str) -> bool:
    """Verify short-lived OIDC token for one repository/workflow and narrow routes."""
    if not token or len(token) > 8192 or (method.upper(), path) not in ALLOWED_REQUESTS:
        return False
    try:
        signing_key = _jwks_client().get_signing_key_from_jwt(token)
        claims = jwt.decode(
            token,
            signing_key.key,
            algorithms=["RS256"],
            audience=AUDIENCE,
            issuer=ISSUER,
            leeway=30,
            options={"require": ["exp", "iat", "nbf", "iss", "aud", "sub"]},
        )
        return (
            claims.get("repository") == REPOSITORY
            and str(claims.get("repository_id")) == REPOSITORY_ID
            and claims.get("ref") == MAIN_REF
            and claims.get("workflow_ref") == WORKFLOW_REF
            and claims.get("event_name") in ALLOWED_EVENTS
        )
    except Exception:
        # Fail closed; never log or echo the bearer token.
        return False
