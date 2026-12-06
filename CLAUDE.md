# DropiNeto VE — Claude Code

@prompts/system.md
@prompts/tool-policy.md

## Contexto del proyecto

- Este repo es la capa de verificación determinista de DropiNeto VE.
- Claude es el cerebro y la interfaz; el MCP de Dropi es la única fuente de datos.
- No uses otra IA ni la API directa de Dropi.
- No crees ni modifiques órdenes; el MVP es read-only.
- No muestres PII de compradores.
- Si la demo usa datos simulados, dilo explícitamente.

## Flujo obligatorio con el MCP

1. Autoriza el servidor `dropi` definido en `.mcp.json` (en Claude Code: `/mcp`).
2. Consulta solo lectura: pedidos, detalle, envíos, catálogo y huella del comprador.
3. Escribe `artifacts/scenario-<periodo>.json` con el contrato de `prompts/system.md`. Sin PII.
4. Ejecuta el motor; no calcules a mano:

```powershell
uv run dropineto margin --input artifacts/scenario-<periodo>.json
```

5. Explica el resultado del motor y genera el dashboard:

```powershell
uv run dropineto dashboard --input artifacts/scenario-<periodo>.json --fiscal config/fiscal-ve-2026.json --output artifacts/dashboard.html
```

6. Si falta un dato o el motor falla, dilo. Nunca inventes el margen.

## Comandos

```powershell
uv sync --all-groups
uv run pytest -q
uv run ruff check .
uv run dropineto --help
uv run dropineto demo
uv run dropineto margin --input examples/demo-orders.json
```

## Regla de oro

> **DropiNeto no te dice cuánto vendiste; te dice cuánto te quedó.**
