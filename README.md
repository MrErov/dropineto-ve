# DropiNeto VE

**El copiloto que te dice cuánto te queda neto de verdad.**

DropiNeto VE es un copiloto de rentabilidad para dropshippers venezolanos que venden con Dropi. Usa **Claude** conectado al **MCP oficial de Dropi** para leer pedidos, envíos, catálogo y huella del comprador, cruza esos datos con comisiones, devoluciones y obligaciones fiscales de Venezuela, y responde en lenguaje natural.

> **Regla de la hackatón:** Claude es la única IA permitida y el MCP de Dropi es la única integración de datos. El motor Python de este repo es una capa de verificación determinista, no el cerebro del producto.

## Estado

**Fase 2 en curso.** El motor determinista de margen neto (US-001) ya está implementado y con 10 tests en verde. El repositorio se bootstrapea con [Poseidon Agent](https://github.com/MrErov/poseidon-agent) y el protocolo [Keel Nav](https://github.com/MrErov/keel-nav) (SDD + TDD + ODD + drift control). Próximo hito: integración Claude + MCP y dashboard HTML.

## Hackatón

- **Evento:** Hackatón Dropi 2026
- **Fechas:** 4 al 14 de diciembre de 2026, hora Colombia
- **Live de lanzamiento:** viernes 4 de diciembre de 2026, 7:00 p.m. Colombia
- **Cierre de entregas:** lunes 14 de diciembre de 2026, 12:00 p.m. Colombia
- **Gala:** lunes 14 de diciembre de 2026, 7:00 p.m. Colombia
- **MCP oficial:** `https://mcp.dropi.co/mcp`
- **Landing:** https://dropi.co/hackaton
- **Contexto completo:** [COMPACT.md](COMPACT.md)

### Qué se entrega

1. Video de máximo **60 segundos** (MP4/MOV, 1080p, español, sin música con derechos).
2. Cuestionario de **5 preguntas** (máximo 800 caracteres cada una).
3. Solución: nombre, descripción, tipo y **enlace público o archivos**.

### Cómo se evalúa

| Criterio | Peso |
| --- | --- |
| Impacto en pedidos realmente entregados | 35% |
| Resuelve un problema operativo real | 20% |
| Innovación y creatividad | 20% |
| Uso efectivo de la IA y el MCP | 15% |
| Viabilidad, claridad y demostración | 10% |

## Arquitectura

```text
Claude Desktop / Claude Project
  ├── Instrucciones DropiNeto
  ├── MCP oficial de Dropi
  └── Artifact / dashboard
        ▲
        │ valida y genera
  Motor Python determinista (Decimal + tests)
```

- **Claude** consulta el MCP, razona, explica y crea el Artifact.
- **El motor Python** calcula y valida margen, riesgo e impuestos; genera el HTML.
- **Poseidon** es el workflow interno de ingeniería, no la interfaz.

## Motor de margen (US-001)

```powershell
uv sync --all-groups
uv run pytest -q
```

- Spec auditada: [specs/US-001.spec.md](specs/US-001.spec.md) (0 hallazgos bloqueantes).
- Auditoría: [specs/US-001.audit.1.md](specs/US-001.audit.1.md).
- Implementación: `src/dropineto/domain/`.
- Regla: `Decimal` + `ROUND_HALF_UP`, sin FX implícito, sin I/O.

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

- [COMPACT.md](COMPACT.md) — contexto completo, decisiones, alcance, demo y plan.
- [AGENTS.md](AGENTS.md) — reglas para agentes que trabajen en este repo.
- [docs/context/hackathon.md](docs/context/hackathon.md) — reglas oficiales, fechas, evaluación y pitch.
- [docs/context/dropi-mcp.md](docs/context/dropi-mcp.md) — notas de integración con el MCP de Dropi.
- [docs/context/dropi-live-transcript.txt](docs/context/dropi-live-transcript.txt) — transcripción del live de lanzamiento.

## Aviso

DropiNeto VE calcula estimaciones y borradores. No sustituye la revisión de un contador ni la declaración oficial ante el SENIAT. No crea pedidos, no mueve dinero y no accede a la wallet de Dropi.
