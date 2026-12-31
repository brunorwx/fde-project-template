FROM python:3.13-slim AS build
COPY --from=ghcr.io/astral-sh/uv:0.11 /uv /bin/uv
WORKDIR /app
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy UV_PYTHON_DOWNLOADS=never
COPY pyproject.toml uv.lock .python-version ./
# Set to langgraph or strands. Empty installs neither.
ARG AGENT_EXTRA=""
RUN uv sync --frozen --no-dev ${AGENT_EXTRA:+--extra "$AGENT_EXTRA"}

FROM python:3.13-slim
WORKDIR /app
RUN useradd --no-create-home app
COPY --from=build /app/.venv .venv
COPY src src
ENV PATH="/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1
USER app
EXPOSE 8000
# One worker: pending approvals are in memory until ActionQueue uses a database.
CMD ["uvicorn", "src.api.main:create_app", "--factory", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]
