# FDE project template

A starting point for FDE projects that build **AI agents, ML models, or both**, in Python with uv.

It gives you the folder layout, typed settings, dependencies, CI and document templates. **It has no agent or ML code yet:** the service only answers `GET /health`, and the other packages in `src/` are empty until you fill them.

## Choose a project type

| Type | Choose it when | Build in |
| --- | --- | --- |
| **AI agent** | The work is reading, writing or acting across systems, and the steps vary | `src/agents/`, `src/tools/`, `src/prompts/`, `src/models/llm/`, and `src/retrieval/` if it searches documents |
| **ML** | The output is a number, label or ranking learned from past data | `src/models/ml/` |
| **Both** | An agent needs a prediction to decide or explain what to do | All of the above, with the model behind a read-only tool |

Every type can use `src/api/`, `src/domain/`, `src/observability/` and `evals/`. Delete the folders you don't need.

## Intended architecture

This is the design to build towards, not what exists today.

```mermaid
flowchart LR
    U[User or system] --> API[API]
    API --> A[Agent] --> T[Tools]
    A --> L[LLM]
    T -->|read| X[Your systems]
    T -->|write| Q[Pending action] -->|person approves| X
    T -->|read-only tool| M[ML model]
    API -->|ML only| M
    D[Past data] -->|training| M
```

- **AI agent:** write actions wait for a person's approval.
- **ML:** predictions are served per request, or in batches without the API.
- **Both:** the agent calls the model as a tool, and never invents a prediction.

## Setup

You need [uv](https://docs.astral.sh/uv/).

```bash
uv sync
cp .env.example .env
uv run uvicorn src.api.main:create_app --factory --reload
```

Then open <http://localhost:8000/health>, which returns `{"status": "ok"}`.

For an agent, you can add a framework: `uv sync --extra langgraph` or `uv sync --extra strands`. For ML, no libraries are included, so add the ones you choose, for example `uv add scikit-learn pandas`.

## Start a project from this

1. Agree the type and fill in [docs/scope.md](docs/scope.md) with the customer, then [docs/technical-design.md](docs/technical-design.md).
2. Delete the folders, settings and dependencies your type doesn't use.
3. Prepare the evaluation before tuning anything:
   - **AI agent:** replace the sample order cases in `evals/datasets/golden.json` with real ones.
   - **ML:** set aside held-out data and measure a simple baseline.
4. Build the application, adding routes to `create_app` in `src/api/main.py`. The Dockerfile starts that function; change its `CMD` if you rename it, or if the project has no API.
5. Add tests in `tests/`, and the release bar in `evals/`.
6. Fill in the [runbook](docs/runbook.md), and rewrite this README using the list in the technical design.

## Settings

`src/config.py` reads these from environment variables or `.env`. The service checks them at startup, but nothing else uses them yet. **The API keys don't protect anything until you add authentication.**

| Variable | For | Purpose |
| --- | --- | --- |
| `API_KEY`, `APPROVER_API_KEY` | API | Separate keys for callers and for approvers |
| `AGENT_FRAMEWORK` | AI agent | `demo` (default), `langgraph` or `strands` |
| `MODEL` | AI agent | LLM to use; required unless the framework is `demo` |
| `PROMPT_VERSION` | AI agent | Prompt version to load |
| `MCP_SERVERS` | AI agent | JSON list of MCP servers, on one line. Tools not in `read_only_tools` are meant to need approval |
| `MAX_STEPS`, `RUN_TIMEOUT_S`, `TOOL_TIMEOUT_S`, `MODEL_TIMEOUT_S` | AI agent | Limits per run and per call |
| `INPUT_COST_PER_MILLION`, `OUTPUT_COST_PER_MILLION` | AI agent | Token prices in USD, for cost tracking |

There are no ML settings yet. Add your own, such as the model version and decision threshold.

## Checks

```bash
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```

The tests cover the settings and the health route. CI runs all four checks, but not evals; add that step once you have a release bar.

**Add these when the project needs them:**

| Tool | Type | When |
| --- | --- | --- |
| DeepEval | AI agent | Free-text answers need an LLM judge |
| Ragas | AI agent | Retrieval quality needs its own scores |
| Langfuse | AI agent | The customer has no tracing platform |
| Promptfoo | AI agent | Red teaming, before outside users get access |
| MLflow | ML | Experiments and model versions need tracking |
| Evidently | ML | Drift in inputs or predictions needs monitoring |
| Testcontainers | Any | Tests need a real database |

## Known limits

- **No agent, ML model, authentication or eval runner.** The API only has a health route.
- **ML has a folder but no libraries, settings or training script.**
- **Git ignores only common model formats** and a root `datasets/` folder. Add any others you use to `.gitignore`.

## More

- [Scope](docs/scope.md)
- [Technical design](docs/technical-design.md)
- [Decision template](docs/decisions/template.md)
- [Runbook](docs/runbook.md)
