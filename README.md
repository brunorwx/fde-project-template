# FDE project template

A starting point for FDE projects on FastAPI and uv. It works with LangGraph, Strands or your own agent code, and nothing outside the adapters depends on which one you choose.

The example is a support agent that looks up and cancels orders. It runs on a rule-based demo agent, so you need no model or provider key to start.

## Architecture

```mermaid
flowchart LR
    U[User] --> API[FastAPI] --> R[Runner: limits, trace]
    R --> A{Agent adapter}
    A --> D[Demo] & L[LangGraph] & S[Strands]
    D & L & S --> T[ToolSession: validation]
    T -->|read| X[Your systems and MCP servers]
    T -->|write| Q[Pending action]
    P[Approver] -->|approve| Q --> X
```

Agents can't make changes. A write tool only creates a pending action, which runs when someone with the approver key accepts it.

## Setup

You need [uv](https://docs.astral.sh/uv/).

```bash
uv sync
cp .env.example .env    # then set API_KEY and APPROVER_API_KEY to different values
uv run uvicorn src.api.main:create_app --factory --reload
```

Try it, using your own keys. The interactive docs are at <http://localhost:8000/docs>.

```bash
curl localhost:8000/v1/runs -H "X-API-Key: $API_KEY" \
  -H "Content-Type: application/json" -d '{"message": "Please cancel order A100"}'
curl localhost:8000/v1/actions -H "X-API-Key: $APPROVER_API_KEY"
curl -X POST localhost:8000/v1/actions/ACTION_ID/approve -H "X-API-Key: $APPROVER_API_KEY"
```

`POST /v1/runs/stream` returns the same run as server-sent events.

## Choose a framework

| | LangGraph | Strands |
| --- | --- | --- |
| Install | `uv sync --extra langgraph` | `uv sync --extra strands` |
| Provider | `uv add --optional langgraph langchain-openai` (or another) | Amazon Bedrock, included |
| `AGENT_FRAMEWORK` | `langgraph` | `strands` |
| `MODEL` | `provider:model` | Bedrock model ID |
| Credentials | The provider's own variable, exported in your shell | The usual AWS credentials |

Provider credentials are read from the real environment, not from `.env`. To load both, start with `uv run --env-file .env uvicorn ...`.

**To use another framework,** write an adapter with the `stream` method from `src/agents/base.py`, add it to `src/agents/factory.py`, and add a builder to `tests/unit/test_agent_contract.py`. Then delete the adapters you don't use.

## Connect MCP servers

Set `MCP_SERVERS` to a JSON list, on one line in `.env`:

```json
[{"name": "crm", "url": "https://crm.example.com/mcp", "token": "...", "read_only_tools": ["get_customer"]}]
```

- Each tool appears to the agent as `<server>_<tool>`, for example `crm_get_customer`, in every framework.
- **Tools you don't list in `read_only_tools` need approval.** The server's own read-only labels are ignored.
- Tools are listed once, at startup. If a server is down or a listed tool doesn't exist, the service doesn't start.
- Only connect servers you trust: their tool descriptions and results reach the model.

## Start a project from this

1. Fill in [docs/scope.md](docs/scope.md) with the customer, then [docs/technical-design.md](docs/technical-design.md).
2. Replace `src/domain/orders.py` and the two tools with your own, and register them in `src/bootstrap.py`.
3. Replace `evals/datasets/golden.json` with real cases, before you tune any prompt.
4. Write the prompt in `src/prompts/assistant/`, and choose a framework.
5. Replace the in-memory parts and the shared keys listed under Known limits.

## Tests and evals

```bash
uv sync --all-extras    # without this, tests for missing frameworks are skipped
uv run pytest           # model calls are faked, API tests are generated
uv run pytest evals     # runs the configured agent against the release bar
uv run ruff check . && uv run ruff format --check . && uv run mypy
```

[Schemathesis](https://schemathesis.readthedocs.io) builds valid and invalid requests from the OpenAPI schema and checks each response against it. New routes are covered automatically, so document every error response a route can return.

**Add these when the project needs them:**

| Tool | When |
| --- | --- |
| DeepEval | Free-text answers need an LLM judge |
| Ragas | Retrieval quality needs its own scores |
| Testcontainers | A database replaces the in-memory storage |
| Langfuse | The customer has no tracing platform |
| Promptfoo | Red teaming, before outside users get access |

**Latest eval result:** [score, model, prompt version, date]

## Known limits

- **Pending actions and demo orders are in memory.** They're lost on restart, and only one worker is safe.
- **Auth is two shared keys.** There are no user identities, so approvals don't record who approved.
- **Runs are single messages,** with no conversation history.
- **Cost is recorded, not capped.** Steps and time are limited. Set provider budgets as well.
- **MCP covers remote HTTP servers with a fixed token.** There is no OAuth sign-in and no local (stdio) servers.
- **Retrieval isn't wired in.** `src/retrieval/` has an interface and a keyword baseline.

## More

- [Decisions](docs/decisions/)
- [Runbook](docs/runbook.md)
