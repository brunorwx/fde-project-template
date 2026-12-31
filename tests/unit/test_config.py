import pytest
from pydantic import ValidationError

from src.config import AgentFramework, Settings


@pytest.fixture(autouse=True)
def clean_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Keep the developer's own environment and .env file out of these tests."""
    for name in ("AGENT_FRAMEWORK", "MODEL"):
        monkeypatch.delenv(name, raising=False)
    monkeypatch.setitem(Settings.model_config, "env_file", None)


def test_demo_needs_no_model() -> None:
    settings = Settings()

    assert settings.agent_framework is AgentFramework.DEMO
    assert settings.model is None


@pytest.mark.parametrize("framework", ["langgraph", "strands"])
def test_other_frameworks_require_a_model(monkeypatch: pytest.MonkeyPatch, framework: str) -> None:
    monkeypatch.setenv("AGENT_FRAMEWORK", framework)

    with pytest.raises(ValidationError, match="MODEL is required"):
        Settings()

    monkeypatch.setenv("MODEL", "some-model")
    assert Settings().model == "some-model"
