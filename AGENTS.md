# Reglas del proyecto DropiNeto VE

## Antes de tocar código

1. Lee `COMPACT.md` completo.
2. Lee `docs/context/hackathon.md` y `docs/context/dropi-mcp.md`.
3. Usa **Poseidon Agent / Keel Nav**. No improvises un flujo paralelo.
4. La Fase 2 (TDD) solo arranca cuando la spec esté `audited` o `approved`.

## Restricciones de la hackatón (no negociables)

- **La IA es Claude.** No usar OpenAI, DeepSeek, Gemini ni otro modelo en el producto.
- **La única integración de datos es el MCP de Dropi.** No usar la API directa de Dropi ni otras APIs de datos.
- **No hay base de datos de prueba.** La demo ideal usa la cuenta real de Dropi.
- **No crear pedidos de prueba.** Un pedido creado por la IA es real y se despacha; requiere aprobación humana.
- **No mostrar PII de compradores** (nombres, teléfonos, direcciones, llaves, credenciales).
- **Declarar qué funciona y qué es simulado.** Si la demo usa un dataset simulado, decirlo en el video y en el cuestionario.
- **Una entrega por perfil y por usuario.**

## Principios

- **TDD estricto:** test primero, luego implementación. No borres ni debilites tests para pasar el build.
- **Dinero con `Decimal`, nunca `float`.** Moneda explícita y tipo de cambio explícito.
- **Claude orquesta y explica; los cálculos de margen e impuestos son deterministas y testeables.**
- **El motor Python es la capa de verdad.** Claude no debe presentar un número que el motor no pueda reproducir.
- **No inventes reglas fiscales.** Toda regla debe estar documentada, parametrizada y con supuestos visibles.
- **No escribas credenciales ni tokens en el repo.** Usa `.env` (ignorado).
- **Operaciones de escritura en Dropi** (crear orden) requieren confirmación humana explícita. El MVP es read-only.
- **Documentación en español;** código, nombres de variables y tests en inglés.
- **Commits convencionales:** `feat:`, `fix:`, `test:`, `docs:`, `chore:`.

## Stack del MVP

- Claude Code / Claude Desktop / Claude Project.
- Dropi MCP (`https://mcp.dropi.co/mcp`).
- Python 3.12 + `uv`.
- Pydantic v2, pytest, Jinja2, `argparse` (stdlib).
- JSON/CSV; sin base de datos.
- **Fuera:** LangGraph, FastAPI, SQLite/Postgres, Docker, app web propia.

## Comandos

```powershell
poseidon doctor
poseidon status
poseidon run -i
```

Si `poseidon.exe` está bloqueado por Application Control en este entorno, usar el módulo Python:

```powershell
uv run --project "C:\Users\hp\Desktop\Proyectos\poseidon-agent" python -m poseidon status
uv run --project "C:\Users\hp\Desktop\Proyectos\poseidon-agent" python -m poseidon run -i
```

## Definición de done del MVP

- [x] Claude Project/instrucciones con el método, fórmulas y guardrails.
- [ ] MCP de Dropi conectado y probado con cuenta real o simulación declarada.
- [x] Lista pedidos y calcula margen neto por pedido con desglose.
- [x] Responde preguntas en lenguaje natural citando los datos usados.
- [x] Alerta riesgo de devolución usando huella del comprador.
- [x] Clasifica pedidos en despachar/revisar/no despachar.
- [x] Genera dashboard HTML con PII enmascarada.
- [x] Muestra calendario fiscal VE y borrador de cierre mensual.
- [x] Motor Python con tests de dinero, impuestos y paridad.
- [ ] Video de 60 s grabado y revisado.
- [x] Cuestionario de 5 preguntas respondido.
- [x] Enlace/zip listo y probado desde otra carpeta (zip).
- [x] README con arquitectura, supuestos, limitaciones y declaración de simulación.
- [x] Disclaimer fiscal visible.

## Checklist de entrega oficial

- [ ] Video MP4/MOV, máximo 60 s, máximo 1080p, español, sin música con derechos.
- [ ] 5 respuestas de máximo 800 caracteres.
- [ ] Nombre y descripción de la solución.
- [ ] Tipo de solución: Artifact / flujo / código / prompt.
- [ ] Enlace público o archivos adjuntos.
- [ ] Declaración explícita de qué funciona y qué es simulado.
- [ ] Sin PII de compradores.
- [ ] Enviado antes del 14 de diciembre, 12:00 p.m. hora Colombia.
