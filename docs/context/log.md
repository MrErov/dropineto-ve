# Context Log

## 2026-12-12

- Bootcamp 3 revisado (Esteban Hype, 2 h 05): selección de producto, oportunidad por país, análisis de proveedor, página de venta y campaña, todo orquestado por Claude Code con Apify, Octopus y el MCP de Dropi. No cambia reglas, fechas ni criterios de la hackatón.
- Validación externa del enfoque: el expositor presenta el “costeo para no perder dinero” y el CPA máximo como parte obligatoria de la operación (52:57), pero atado a una plataforma paga. Refuerza el semáforo de margen como pieza reusable y auditable.
- Sin cambios en la entrega; la transcripción del bootcamp se mantiene fuera del control de versiones.
- US-009 (solo documentación y prompts): el README declara “Fuera de alcance” y el CPA máximo, `margin.md` define el CPA máximo y excluye publicidad, y `prompts/system.md` añade la acción por cada razón de decisión. Sin cambios en `src/` ni `tests/`; 74 tests y Ruff limpios.
- Flujo Poseidon: fase 1a (spec) → fase 1b (Goldfish). La ronda 1 se rechazó por un gap real (el prompt no declaraba el CPA); la ronda 2 quedó auditada con 0 bloqueantes y se implementó la documentación. Sin fase 2: no había código que testear.

## 2026-12-11

- Repo público limpio: se sacaron del control de versiones la transcripción del live, el checklist interno, el guion duplicado y la configuración local de asistentes; las referencias se corrigieron y `.gemini/` quedó ignorado.
- README reescrito para la portada: semáforo como idea central, tabla de la demo con probabilidad de entrega, qué es real y qué es simulado, vista del dashboard, comando de prueba y especificaciones del video.
- Descripción y temas del repo actualizados en GitHub (`claude-code`, `dropshipping`, `llm`, `mcp`, `python`, `venezuela`).
- Video verificado: `artifacts/dropineto-demo-60s-final.mp4`, 54,048 s, 1920×1080, H.264/AAC, 2,07 MB.

## 2026-12-10

- Se auditó US-008 en la ronda 9 (`specs/US-008.audit.9.md`, 0 bloqueantes) y se implementó `application/audit.py`: JSONL append-only con inputs saneados, outputs, supuestos, versión, timestamp UTC y hashes SHA-256; `--audit PATH` en `margin`, `dashboard` y `demo` (default `artifacts/audit.jsonl`).
- `verify_audit_record` detecta mutaciones de inputs, outputs y supuestos; suite en **74 tests**, Ruff limpio.
- Respuesta 5 del cuestionario reforzada con la evidencia de US-008 (JSONL append-only + hashes SHA-256 verificables); respuesta 1 aterriza el impacto (4 pedidos: 2 despachar, 1 revisar, 1 bloquear) y respuesta 3 lidera con el semáforo; las 5 respuestas quedan entre 410 y 529 caracteres (límite 800).
- Se añadió US-006: pérdida esperada evitable como escenario separado (+10 puntos, tope 95%), sin alterar el margen ni la decisión.
- Se añadió US-007: política de despacho determinista en `domain/policy.py` (`ship` / `review` / `do_not_ship` con razones), consumida por CLI, dashboard y prompt; motor `0.3.0` y suite en **58 tests**.
- Spec US-006 auditada sin bloqueantes (`specs/US-006.audit.1.md`); motor actualizado a `0.2.0` y suite en **41 tests**.
- Dashboard con KPI de pérdida evitable, columna por pedido y advertencia de que no es un ahorro garantizado.
- Cuestionario y README alineados con la rúbrica: impacto en pedidos, reproducibilidad y separación real/simulado.
- Video re-renderizado (54 s, 1080p) con voz `es-VE-SebastianNeural`, subtítulos y dashboard actualizado. Respaldo con voz ElevenLabs en `artifacts/dropineto-demo-60s-elevenlabs.mp4`.

## 2026-12-04

- Se extrajo la transcripción completa del live de lanzamiento (1.299 segmentos).
- Se confirmaron las reglas oficiales: Claude como única IA, MCP de Dropi como única integración, sin base de datos de prueba, PII prohibida, simulación declarada.
- Se actualizó el plan a **Claude-first + motor Python determinista**.
- Se documentaron los contextos: `margin`, `fiscal`, `dashboard`, `claude-integration`.
- Se escribió la spec `US-001` (margen neto por pedido) en estado `draft`.
- Se lanzó la auditoría Goldfish con un subagente ciego.
- Poseidon automatizado quedó bloqueado: `--executor opencode` se cuelga; el modelo NIM por defecto devuelve HTTP 410. Se usó el formato manual de Poseidon.

## 2026-12-05

- El subagente Goldfish se truncó dos veces sin escribir el reporte; se hizo auditoría de escritorio con los inputs permitidos y se documentó la desviación en `specs/US-001.audit.1.md`.
- Spec `US-001` corregida a `0.3.0` y marcada `audited`: tipo de error de moneda (`ValueError`), redondeo `ROUND_HALF_UP`, portafolio vacío, campo `engine_version` y límites de entrada.
- Fase 2 (TDD) completada: 10 tests en verde para AC-1..AC-7, Ruff limpio.
- Implementación: `src/dropineto/domain/models.py` y `engine.py` (funciones puras, `Decimal`, sin FX implícito).

## 2026-12-06

- Se añadió el cierre fiscal referencial (`fiscal.py`), el dashboard HTML sin PII, el cargador de escenarios, el dataset demo y la CLI `dropineto margin|dashboard|demo`.
- 28 tests en verde; Ruff limpio; dashboard generado en `artifacts/dashboard.html`.
- Se documentó el flujo Claude + MCP (`CLAUDE.md`, `.mcp.json`, `docs/demo/demo-runbook.md`).
- Se activó ExpressVPN (`usa-miami`): Claude.ai ya carga. La cuenta existente es Plan Free y permite conectores personalizados.
- Se creó el conector `Dropi MCP` en Claude.ai con OAuth DCR; quedó pendiente el login de Dropi con la cuenta real.
- GitHub CLI se instaló, pero su OAuth quedó bloqueado por un botón “Authorize” deshabilitado; el zip sigue siendo el respaldo.
- Zip `dropineto-ve.zip` regenerado (64 archivos) y probado en una carpeta limpia: `uv sync`, 28 tests y dashboard OK.
- Repo público publicado y verificado: `https://github.com/MrErov/dropineto-ve` (rama `main`).
- Proyecto `DropiNeto VE` creado en Claude.ai con las instrucciones del copiloto.
