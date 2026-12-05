# Reglas del proyecto DropiNeto VE

## Antes de tocar código

1. Lee `COMPACT.md` completo.
2. Lee `docs/context/hackathon.md` y `docs/context/dropi-mcp.md`.
3. Usa **Poseidon Agent / Keel Nav**. No improvises un flujo paralelo.
4. La Fase 2 (TDD) solo arranca cuando la spec esté `audited` o `approved`.

## Principios

- **TDD estricto:** test primero, luego implementación. No borres ni debilites tests para pasar el build.
- **Dinero con `Decimal`, nunca `float`.** Moneda explícita y tipo de cambio explícito.
- **El LLM orquesta y explica; los cálculos de margen e impuestos son deterministas y testeables.**
- **No inventes reglas fiscales.** Toda regla debe estar documentada, parametrizada y con supuestos visibles.
- **No escribas credenciales ni tokens en el repo.** Usa `.env` (ignorado).
- **Operaciones de escritura en Dropi** (crear orden) requieren confirmación humana explícita. El MVP es read-only.
- **Documentación en español;** código, nombres de variables y tests en inglés.
- **Commits convencionales:** `feat:`, `fix:`, `test:`, `docs:`, `chore:`.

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

- Se conecta al MCP de Dropi (o usa el adaptador demo si no hay cuenta).
- Lista pedidos y calcula margen neto por pedido con desglose.
- Responde preguntas en lenguaje natural citando los datos usados.
- Alerta riesgo de devolución usando huella del comprador.
- Muestra calendario fiscal VE y borrador de cierre mensual.
- Todo cálculo crítico tiene tests.
- Demo reproducible con `docker compose up` o `uv run`.
