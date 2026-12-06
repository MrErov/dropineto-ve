# CONTEXT: claude-integration

## Purpose

Define how Claude uses the Dropi MCP and the deterministic engine to answer profitability and fiscal questions without inventing numbers.

## Responsibilities

- Provide the system instructions, response format and guardrails.
- Define the read-only MCP tool policy.
- Route every monetary result through the Python engine.
- Mask PII and declare simulations.
- Keep examples for daily review, order triage and monthly close.

## Public interface

- `prompts/system.md` — Claude project instructions.
- `prompts/examples/daily-review.md` — "¿Cuánto gané ayer?".
- `prompts/examples/order-triage.md` — "¿Qué pedidos me conviene despachar?".
- `prompts/examples/monthly-close.md` — "¿Qué tengo que declarar este mes?".
- `prompts/tool-policy.md` — allowed/forbidden MCP operations.
- `.mcp.json` — servidor MCP oficial de Dropi para Claude Code.
- `dropineto margin|dashboard|demo` — motor determinista y dashboard.

## Dependencies

- Internal: `margin`, `fiscal`, `dashboard`.
- External: Claude (Claude.ai con conector personalizado o Claude Code) and Dropi MCP.

## Persistence / State

- N/A. Instructions, examples and scenarios are versioned in Git; `artifacts/` es salida local.

## Estado de la conexión

- Claude.ai es accesible con VPN; la cuenta existente es Plan Free y permite conectores personalizados.
- Conector `Dropi MCP` creado con `https://mcp.dropi.co/mcp`; OAuth DCR detectado.
- Pendiente: login de Dropi con la cuenta real. Ver `docs/demo/claude-connector-setup.md`.

## Commands

```powershell
uv run dropineto demo
uv run dropineto margin --input examples/demo-orders.json
uv run dropineto dashboard --input examples/demo-orders.json --fiscal config/fiscal-ve-2026.json --output artifacts/dashboard.html
```

- Manual test: connect the MCP in Claude and run the examples.
- Runbook: `docs/demo/demo-runbook.md`.
- No automated test for the model; the engine, fiscal draft and dashboard are tested.

## Gotchas / Observed tech debt

- Claude is the only allowed AI; no OpenAI, DeepSeek or Gemini.
- Only the Dropi MCP is allowed; no direct Dropi API or other data APIs.
- No order creation, wallet access, money movement or password handling.
- No PII in prompts, logs or the demo.
- If the demo uses simulated data, say it explicitly.

## Last updated

2026-12-04 (skill 0.1.0)
