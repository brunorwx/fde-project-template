from fastapi.testclient import TestClient

from src.api.main import create_app
from src.config import Settings


def test_health() -> None:
    response = TestClient(create_app(Settings.model_construct())).get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}
