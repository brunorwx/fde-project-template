"""HTTP entry point: `uvicorn src.api.main:create_app --factory`."""

from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

from src.config import Settings


class Health(BaseModel):
    status: Literal["ok"] = "ok"


def create_app(settings: Settings | None = None) -> FastAPI:
    """Build the app. Invalid settings raise here, so the service doesn't start."""
    app = FastAPI(title="AI project")
    app.state.settings = settings or Settings()

    @app.get("/health")
    async def health() -> Health:
        """Show that the service is up, not that a model works."""
        return Health()

    return app
