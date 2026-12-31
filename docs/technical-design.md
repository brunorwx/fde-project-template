# [Project name]: technical design

For the engineering team. Start this once the [scope](scope.md) is agreed, and delete any module the project doesn't use.

**Project type:** [AI agent / ML / both, as agreed in the scope]

| Type | Modules to keep | Main folders |
| --- | --- | --- |
| AI agent | Agent, and retrieval if it searches documents | `src/agents/`, `src/tools/`, `src/prompts/`, `src/models/llm/` |
| ML | ML model | `src/models/ml/` |
| Both | All that apply, plus "Agent and ML together" | All of the above |

## 1. Architecture

[Diagram: users, API, orchestration, models, data stores, external systems, and where a person approves]

**Request path:** [what happens from input to output, in three to five steps]

## 2. Decisions

*Record each choice when you make it. Longer ones get their own file in `docs/decisions/`.*

| Area | Choice | Rejected | Why |
| --- | --- | --- | --- |
| LLM (AI agent) | [x] | [y] | [Result on the test set, cost, latency] |
| ML algorithm (ML) | [x] | [Simple baseline] | [Result on the held-out data, latency, how easy it is to explain] |
| Orchestration (AI agent) | [x] | [y] | [Reason] |
| Storage | [x] | [y] | [Reason] |
| Hosting | [x] | [y] | [Reason] |

## 3. Evaluation

- **Test set:** [n real cases, how they were chosen, who labelled them]
- **Checks (AI agent):** [exact rules first, then a model or human judge with a written rubric]
- **Checks (ML):** [metric and threshold on held-out data, against the baseline, and for each important group]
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

## 6. Module: ML model

*Delete if unused. Start with a simple baseline, and keep it if a complex model doesn't clearly beat it.*

- **Prediction:** [target, type (classification, regression, ranking, forecast), and when it is made]
- **Training data:** [source, period, rows, how labels are produced, how the dataset is versioned]
- **Features:** [main inputs, each known at prediction time, and computed by the same code in training and serving]
- **Split:** [by time or by customer, so the test data can't leak into training]
- **Baseline and result:** [current rule or simple model, and how much the chosen model improves on it]
- **Threshold:** [cut-off, and the cost of a false positive against a false negative]
- **Serving:** [batch or per request, latency target, what happens if the model is unavailable]
- **Artifacts:** [where trained models are stored, linked to the code, data and metrics that produced them]
- **Retraining:** [schedule or trigger, the checks a new model must pass, who approves it]

### Agent and ML together

*Keep only if the project uses both.*

- **Connection:** the agent calls the model through a read-only tool in `src/tools/`, with a validated input and output
- **What the agent sees:** [prediction, confidence, model version, main reasons]
- **Low confidence or failure:** [say so or hand over to a person; the agent never invents a prediction]
- **Evaluation:** test the model alone first, then the agent with fixed predictions, then both together

## 7. Operations

- **Trace per request (AI agent):** prompt version, model, tool calls, latency, cost and errors
- **Log per prediction (ML):** model version, inputs or a reference to them, output, latency, and the real outcome once known
- **Drift (ML):** [how changes in inputs and in accuracy are detected, how often, and the threshold for action]
- **Personal data in logs:** [what is masked, how long traces are kept]
- **Alerts:** [metric, threshold, who is told]
- **Rollback:** [how to return to the previous prompt, model or release]

## 8. Repository

*Shown for Python. This is the target layout: files marked "to add" aren't in the template. Delete folders the project doesn't need.*

```text
project-name/
├── src/
│   ├── api/            # HTTP routes, auth, streaming
│   ├── domain/         # Business rules, no framework imports
│   ├── agents/         # Framework adapters, runner, limits
│   ├── tools/          # One file per tool, plus MCP servers
│   ├── retrieval/      # Ingestion, chunking, search
│   ├── models/
│   │   ├── llm/        # LLM clients, routing, retries
│   │   └── ml/         # Features, training, prediction
│   ├── prompts/        # Versioned prompt files
│   ├── observability/  # Tracing, metrics, masking
│   ├── bootstrap.py    # Wires everything together (to add)
│   └── config.py       # Typed settings from environment variables
├── tests/
│   ├── unit/           # Model calls faked
│   └── integration/    # Whole service, MCP, generated API tests
├── evals/
│   ├── datasets/       # Versioned cases, no customer data
│   └── test_quality.py # Release bar, run in CI (to add)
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

**The release bar as code.** Add `evals/test_quality.py` and a CI step that runs it, so the build fails when quality drops below the bar agreed in section 3. For an agent, it runs the cases in [`evals/datasets/golden.json`](../evals/datasets/golden.json). For ML, it scores the model on held-out data.

## 9. Code standards

- Type hints throughout, checked in CI.
- Docstrings on public functions, explaining what the signature doesn't.
- Model names, limits and thresholds in config; secrets in a secret manager.
- Validate model output against a schema before using it.
- Timeouts on every external call; retries only where repeating is safe.
- Notebooks for exploration only, never imported by the application.
- Training runs from a script with a fixed seed and a recorded dataset version, never from a notebook.
- Training data and trained models stay out of git.

## 10. README

1. What it does and for whom, in two sentences
2. Architecture diagram
3. Setup, from clone to running, in one short block of commands
4. How to run the tests and evals
5. Latest eval results, with the date
6. Known limits
7. Links to the decisions and the runbook

## 11. Release checklist

*Delete the lines for the type you don't use.*

- [ ] Evals meet the release bar
- [ ] Security review passed
- [ ] AI agent: write actions need approval and can be rolled back
- [ ] ML: the model beats the baseline on held-out data, with no leakage found
- [ ] ML: the released model can be traced to its code and data, and drift alerts work
- [ ] Traces, cost limits and alerts work in production
- [ ] Rollback has been tried once
- [ ] The owning team has used the runbook
