# DropiNeto VE

**El copiloto que te dice cuánto te queda neto de verdad.**

DropiNeto VE es un copiloto de rentabilidad para dropshippers venezolanos que venden con Dropi. Se conecta al MCP oficial de Dropi, cruza pedidos, envíos, catálogo y huella del comprador con comisiones, devoluciones y obligaciones fiscales de Venezuela, y responde en lenguaje natural.

## Estado

**Pre-código.** Este repositorio se está bootstrappeando con [Poseidon Agent](https://github.com/MrErov/poseidon-agent) y el protocolo [Keel Nav](https://github.com/MrErov/keel-nav) (SDD + TDD + ODD + drift control). La implementación arranca en la Fase 0/1a.

## Hackatón

- **Evento:** Hackatón Dropi 2026
- **Live de lanzamiento:** viernes 4 de diciembre de 2026, 8:00 p.m. Venezuela
- **MCP oficial:** `https://mcp.dropi.co/mcp`
- **Contexto completo:** [COMPACT.md](COMPACT.md)

## Cómo arrancar con Poseidon

```powershell
# 1. Copia .meta-skills/ del repo de Poseidon a la raíz de este proyecto
# 2. Configura el executor
poseidon config init
# 3. Verifica el entorno
poseidon doctor
# 4. Arranca el flujo interactivo
poseidon run -i
```

> **Nota para este entorno:** si `poseidon.exe` está bloqueado por Application Control, usa el módulo Python desde el repo de Poseidon:
>
> ```powershell
> uv run --project "C:\Users\hp\Desktop\Proyectos\poseidon-agent" python -m poseidon status
> uv run --project "C:\Users\hp\Desktop\Proyectos\poseidon-agent" python -m poseidon run -i
> ```
>
> Verificado: `python -m poseidon status` funciona y ve las 6 fases como `ready`.

## Documentos

- [COMPACT.md](COMPACT.md) — contexto completo, decisiones, alcance y plan.
- [AGENTS.md](AGENTS.md) — reglas para agentes que trabajen en este repo.
- [docs/context/hackathon.md](docs/context/hackathon.md) — contexto del evento y respuestas del formulario.
- [docs/context/dropi-mcp.md](docs/context/dropi-mcp.md) — notas de integración con el MCP de Dropi.

## Aviso

DropiNeto VE calcula estimaciones y borradores. No sustituye la revisión de un contador ni la declaración oficial ante el SENIAT.
