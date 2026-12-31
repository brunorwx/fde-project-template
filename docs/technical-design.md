# [Project name]: technical design

For the engineering team. Start this once the [scope](scope.md) is agreed, and delete any module the project doesn't use.

## 1. Architecture

[Diagram: users, API, orchestration, models, data stores, external systems, and where a person approves]

**Request path:** [what happens from input to output, in three to five steps]

## 2. Decisions

*Record each choice when you make it. Longer ones get their own file in `docs/decisions/`.*

| Area | Choice | Rejected | Why |
| --- | --- | --- | --- |
| Models | [x] | [y] | [Result on the test set, cost, latency] |
| Orchestration | [x] | [y] | [Reason] |
| Storage | [x] | [y] | [Reason] |
| Hosting | [x] | [y] | [Reason] |

## 3. Evaluation

- **Test set:** [n real cases, how they were chosen, who labelled them]
- **Checks:** [exact rules first, then a model or human judge with a written rubric]
- **Release bar:** [minimum pass rate, and which failures always block]
- **Upkeep:** every production failure becomes a new test case

## 4. Module: retrieval

*Delete if unused.*

- **Sources and refresh:** [source, volume, how often it updates]
- **Chunking and search:** [approach, and the simpler baseline it beat]
- **Permissions:** [how a user is kept to documents they may see]
- **Quality:** [recall@k for retrieval, measured separately from answer accuracy]

## 5. Module: agent

*Delete if unused. If the steps are known in advance, use an ordinary workflow instead.*

| Tool | Reads or writes | Needs approval | On failure |
| --- | --- | --- | --- |
| [Tool] | [Read] | [No] | [Retry, then report] |
| [Tool] | [Write] | [Yes] | [Stop and roll back] |

**Limits:** [maximum steps, time and cost per run]

## 6. Operations

- **Trace per request:** prompt version, model, tool calls, latency, cost and errors
- **Personal data in logs:** [what is masked, how long traces are kept]
- **Alerts:** [metric, threshold, who is told]
- **Rollback:** [how to return to the previous prompt, model or release]

## 7. Repository

*Shown for Python. Delete folders the project doesn't need.*

```text
project-name/
├── src/
│   ├── api/            # HTTP routes, auth, streaming
│   ├── domain/         # Business rules, no framework imports
│   ├── agents/         # Framework adapters, runner, limits
│   ├── tools/          # One file per tool, plus MCP servers
│   ├── retrieval/      # Ingestion, chunking, search
│   ├── llm/            # Model clients, routing, retries
│   ├── prompts/        # Versioned prompt files
│   ├── observability/  # Tracing, metrics, masking
│   ├── bootstrap.py    # Wires everything together
│   └── config.py       # Typed settings from environment variables
├── tests/
│   ├── unit/           # Model calls faked
│   └── integration/    # Whole service, MCP, generated API tests
├── evals/
│   ├── datasets/       # Versioned cases, no customer data
│   └── test_quality.py # Release bar, run in CI
├── infra/              # Deployment and infrastructure code
├── docs/
│   ├── decisions/      # One short file per decision
│   └── runbook.md      # Alerts, rollback, contacts
├── .github/workflows/  # Lint, types, tests, evals
├── .env.example        # Variable names only, no secrets
├── Dockerfile
├── pyproject.toml      # Dependencies
├── uv.lock             # Exact versions, committed
└── README.md
```

**The release bar as code.** [`evals/test_quality.py`](../evals/test_quality.py) fails the build when quality drops below the bar agreed in section 3.

## 8. Code standards

- Type hints throughout, checked in CI.
- Docstrings on public functions, explaining what the signature doesn't.
- Model names, limits and thresholds in config; secrets in a secret manager.
- Validate model output against a schema before using it.
- Timeouts on every external call; retries only where repeating is safe.
- Notebooks for exploration only, never imported by the application.

## 9. README

1. What it does and for whom, in two sentences
2. Architecture diagram
3. Setup, from clone to running, in one short block of commands
4. How to run the tests and evals
5. Latest eval results, with the date
6. Known limits
7. Links to the decisions and the runbook

## 10. Release checklist

- [ ] Evals meet the release bar
- [ ] Security review passed
- [ ] Write actions need approval and can be rolled back
- [ ] Traces, cost limits and alerts work in production
- [ ] Rollback has been tried once
- [ ] The owning team has used the runbook
