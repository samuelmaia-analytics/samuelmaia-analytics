from __future__ import annotations

import pytest
from fastapi.testclient import TestClient

from config.settings import get_settings
from core.governance_policy import build_governance_policy_report
from services.api.main import app
from services.api.security import reset_rate_limiter

DEMO_HEADERS = {"X-API-Key": "portfolio-demo-key"}


def _auth_check() -> dict[str, str]:
    report = build_governance_policy_report(get_settings())
    return next(item for item in report["checks"] if item["check"] == "auth_configuration")


@pytest.mark.parametrize("environment", [None, "", "prod", "staging"])
def test_demo_key_is_refused_outside_dev(monkeypatch, environment) -> None:
    if environment is None:
        monkeypatch.delenv("PORTFOLIO_ENV")
    else:
        monkeypatch.setenv("PORTFOLIO_ENV", environment)
    get_settings.cache_clear()
    reset_rate_limiter(limit=30)
    assert TestClient(app).get("/metrics", headers=DEMO_HEADERS).status_code == 401


def test_configured_demo_key_is_refused_and_reported_outside_dev(monkeypatch) -> None:
    monkeypatch.setenv("PORTFOLIO_ENV", "prod")
    monkeypatch.setenv("PORTFOLIO_SERVICE_API_KEYS", "portfolio-demo-key,private-key")
    monkeypatch.setenv(
        "PORTFOLIO_SERVICE_API_KEY_SCOPES", "portfolio-demo-key:admin;private-key:metrics"
    )
    get_settings.cache_clear()
    reset_rate_limiter(limit=30)
    client = TestClient(app)
    assert client.get("/metrics", headers=DEMO_HEADERS).status_code == 401
    assert client.get("/metrics", headers={"X-API-Key": "private-key"}).status_code == 200
    assert _auth_check()["status"] == "fail"


def test_auth_check_passes_with_private_key_outside_dev(monkeypatch) -> None:
    monkeypatch.setenv("PORTFOLIO_ENV", "prod")
    monkeypatch.setenv("PORTFOLIO_SERVICE_API_KEYS", "private-key")
    get_settings.cache_clear()
    assert _auth_check()["status"] == "pass"


def test_published_jwt_secret_is_refused(monkeypatch) -> None:
    monkeypatch.setenv("PORTFOLIO_JWT_ENABLED", "true")
    monkeypatch.setenv("PORTFOLIO_JWT_SECRET", "replace-with-a-32-char-minimum-secret")
    get_settings.cache_clear()
    with pytest.raises(ValueError, match="published example"):
        get_settings()


def test_invalid_jwt_returns_401(monkeypatch) -> None:
    monkeypatch.setenv("PORTFOLIO_JWT_ENABLED", "true")
    monkeypatch.setenv("PORTFOLIO_JWT_SECRET", "test-secret-portfolio-jwt-00000001")
    get_settings.cache_clear()
    reset_rate_limiter(limit=30)
    client = TestClient(app, raise_server_exceptions=False)
    response = client.get("/metrics", headers={"Authorization": "Bearer not-a-token"})
    assert response.status_code == 401
