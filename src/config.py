"""Typed settings, read from environment variables or a local .env file."""

from enum import StrEnum
from typing import Self

from pydantic import BaseModel, Field, HttpUrl, SecretStr, model_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class AgentFramework(StrEnum):
    DEMO = "demo"
    LANGGRAPH = "langgraph"
    STRANDS = "strands"


class McpServer(BaseModel):
    name: str = Field(pattern=r"^[a-zA-Z0-9_-]{1,20}$")
    url: HttpUrl
    token: SecretStr | None = None
    # Every tool not listed here needs approval. A server's own read-only labels are ignored.
    read_only_tools: list[str] = []


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_ignore_empty=True, extra="ignore")

    api_key: SecretStr | None = None
    approver_api_key: SecretStr | None = None

    agent_framework: AgentFramework = AgentFramework.DEMO
    model: str | None = None
    prompt_version: str = "v1"

    mcp_servers: list[McpServer] = []

    max_steps: int = Field(default=8, gt=0)
    run_timeout_s: float = Field(default=60, gt=0)
    tool_timeout_s: float = Field(default=10, gt=0)
    model_timeout_s: float = Field(default=30, gt=0)

    input_cost_per_million: float | None = Field(default=None, ge=0)
    output_cost_per_million: float | None = Field(default=None, ge=0)

    @model_validator(mode="after")
    def _model_is_set(self) -> Self:
        if self.agent_framework is not AgentFramework.DEMO and not self.model:
            raise ValueError(f"MODEL is required when AGENT_FRAMEWORK={self.agent_framework}")
        return self
