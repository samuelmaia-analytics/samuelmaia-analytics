from __future__ import annotations

import pytest

from config.settings import get_settings


@pytest.fixture(autouse=True)
def dev_environment(monkeypatch):
    """Tests use the demo key, which is only valid in an explicit dev environment."""
    monkeypatch.setenv("PORTFOLIO_ENV", "dev")
    get_settings.cache_clear()
    yield
    get_settings.cache_clear()
