# Context Log

## 2026-12-04

- Se extrajo la transcripción completa del live de lanzamiento (1.299 segmentos).
- Se confirmaron las reglas oficiales: Claude como única IA, MCP de Dropi como única integración, sin base de datos de prueba, PII prohibida, simulación declarada.
- Se actualizó el plan a **Claude-first + motor Python determinista**.
- Se documentaron los contextos: `margin`, `fiscal`, `dashboard`, `claude-integration`.
- Se escribió la spec `US-001` (margen neto por pedido) en estado `draft`.
- Se lanzó la auditoría Goldfish con un subagente ciego.
- Poseidon automatizado quedó bloqueado: `--executor opencode` se cuelga; el modelo NIM por defecto devuelve HTTP 410. Se usó el formato manual de Poseidon.
