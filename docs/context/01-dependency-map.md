# Dependency Map

| Context | Depends on | Depended on by | Coupling |
|---------|-----------|----------------|----------|
| `margin` | — | `fiscal`, `dashboard`, `claude-integration` | low |
| `fiscal` | `margin` | `dashboard`, `claude-integration` | low |
| `dashboard` | `margin`, `fiscal` | `claude-integration` | low |
| `claude-integration` | `margin`, `fiscal`, `dashboard` | — | medium |

## External services

- **Dropi MCP** — orders, shipments, catalog, buyer footprint — configured in Claude (Connectors or `claude mcp add`).
- **Claude** — reasoning, tool calling, conversation, Artifact generation — Claude.ai / Claude Code.

## Data stores

- **None in the MVP.** JSON/CSV files for input and output; HTML artifact for the dashboard.
