# Repository Overview

## Stack

- **Language:** Python 3.12.
- **Package manager:** `uv`.
- **Contracts:** Pydantic v2.
- **Tests:** pytest.
- **Rendering:** Jinja2 (HTML Artifact).
- **CLI:** Typer + Rich.
- **AI:** Claude (Claude.ai Connectors or Claude Code) + Dropi MCP.
- **Persistence:** none in the MVP; JSON/CSV files.
- **Out of scope:** FastAPI, LangGraph, SQLite/Postgres, Docker.

## Bounded contexts

1. `margin` — `src/dropineto/domain/`, `src/dropineto/engine/` — calculates net margin, return loss and portfolio totals.
2. `fiscal` — `src/dropineto/fiscal/` — Venezuelan tax profile, calendar and monthly close draft.
3. `claude-integration` — `prompts/`, `docs/context/` — Claude instructions, MCP usage rules and examples.
4. `dashboard` — `src/dropineto/render/`, `artifacts/` — PII-masked HTML dashboard.

## Global commands

- Install: `uv sync`
- Test: `uv run pytest`
- Lint: `uv run ruff check .`
- Format: `uv run ruff format .`
- CLI: `uv run dropineto --help`

## Phase 0 status

- [x] Reconnaissance (greenfield)
- [x] Contexts detected (4)
- [x] Per-context documentation
- [x] Dependency map
- [x] Risk register
- [ ] Poseidon automated run (blocked: executor `opencode` hangs; NIM default model returns HTTP 410)

## Handoff → Phase 1

Mandatory reading for `01-sdd-spec-writer`:

- `docs/context/00-overview.md`
- `docs/context/01-dependency-map.md`
- `docs/context/margin.md`
