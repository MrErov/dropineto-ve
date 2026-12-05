# Risk Register

| ID | Context | Risk | Evidence | Severity |
|----|---------|------|----------|----------|
| R1 | `claude-integration` | Dropi MCP tool names and schemas are not verified. | Only public docs and the live demo; no probe yet. | high |
| R2 | `claude-integration` | Hackathon forbids a test database; demo data must come from the real account or be declared as simulation. | Official rules: "No hay base de datos de prueba". | high |
| R3 | `fiscal` | Venezuelan tax rules are complex and change by municipality. | Multiple rates and assumptions; no accountant validation yet. | high |
| R4 | `claude-integration` | Claude is the only allowed AI; any other model invalidates the solution. | Official live: "No podemos utilizar otra inteligencia artificial". | high |
| R5 | `dashboard` | PII can leak into the video or the artifact. | Buyer names, phones and addresses are available in orders. | high |
| R6 | `delivery` | 60-second video may not explain the value clearly. | Evaluation gives 10% to clarity and demo. | medium |
| R7 | `delivery` | Poseidon automated phases are blocked by executor/model issues. | `opencode` timeout; NIM model HTTP 410. | medium |
| R8 | `margin` | Currency mismatch (USD/VES) can distort margins. | Dropi operates in multiple currencies. | medium |
| R9 | `claude-integration` | Claude may present numbers not produced by the engine. | LLM hallucination risk. | high |

## Uncovered zones

- No code yet; all `src/` and `tests/` paths are planned, not implemented.
- MCP OAuth flow not tested in this environment.

## Change hotspots (if git available)

- `COMPACT.md`, `docs/context/hackathon.md` — updated after the live.
