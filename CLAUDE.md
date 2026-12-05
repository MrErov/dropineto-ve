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

## Comandos

```powershell
uv sync
uv run pytest
uv run ruff check .
uv run dropineto --help
```
