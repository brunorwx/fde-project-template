# AGENTS.md

Instructions for AI coding agents working in this repository.

## What this is

A starter template for forward deployed engineering (FDE) projects: software built with and for a specific customer. A project is one of three types: **AI agent**, **ML**, or **both**. It uses Python 3.12+ and uv.

As shipped, it has a folder layout, settings, document templates and an API with only a health route. There is no agent or ML code. Check what exists before relying on it.

## Read first

1. [docs/scope.md](docs/scope.md): the problem, project type, what is in and out of scope, and success metrics.
2. [docs/technical-design.md](docs/technical-design.md): architecture, decisions, evaluation, folder layout and code standards.
3. [README.md](README.md): setup, settings and known limits.

Then:

- **If the parts you need still have [bracketed] placeholders,** they haven't been decided. Ask; don't guess or fill them in with invented facts.
- **If a request conflicts with the scope or design,** say so and ask before going ahead.
- **If your change makes a document wrong,** update it in the same change. Changes to the agreed scope, metrics or release bar need approval.

## Ask before you

- Delete or overwrite files, code, data, tests or documentation. This includes unused folders and anything that looks obsolete. Say what would go and why, then wait for a yes.
- Add, remove or upgrade a dependency.
- Change the architecture, a public API, the CI or the deployment.
- Commit, push, rewrite git history or deploy.
- Run anything that writes to a customer system or costs significant money.

Approval covers only what was asked about. Replacing lines as part of a requested edit is fine.

## How to work

- Make the smallest change that solves the request. Mention unrelated problems instead of fixing them.
- Follow the existing structure and the code standards in the technical design.
- Add or update tests with each behaviour change. Never weaken a test, eval or threshold to make it pass.
- Record significant decisions in `docs/decisions/`, using [the template](docs/decisions/template.md).
- Never commit or log secrets or customer data. New settings go in `src/config.py`, with their names in `.env.example`.
- **AI agent:** write actions need a person's approval. Validate model output before using it.
- **ML:** compare against a simple baseline, and keep test data out of training. Keep datasets and trained models out of git.

## Checks

Run these before saying the work is done:

```bash
uv sync --all-extras
uv run ruff check .
uv run ruff format --check .
uv run mypy
uv run pytest
```

When you finish, say what changed, what you checked, and what failed or wasn't checked.
