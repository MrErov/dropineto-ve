# DropiNeto VE

![Tests](https://img.shields.io/badge/tests-74%20passed-brightgreen?style=flat-square)
![Python](https://img.shields.io/badge/python-3.12-blue?style=flat-square)

**El semáforo que decide qué pedidos despachar y cuánto te queda neto de verdad.**

DropiNeto VE es un copiloto de rentabilidad para dropshippers venezolanos que venden con Dropi. Claude lee pedidos, envíos, catálogo y huella del comprador desde el **MCP oficial de Dropi**; un motor determinista cruza comisión, envío, devolución esperada e impuestos, y devuelve una decisión simple: **despachar, revisar o no despachar**. Cada cifra se explica en lenguaje natural y se puede reproducir.

> **Regla de la hackatón:** Claude es la única IA permitida y el MCP de Dropi es la única integración de datos. El motor Python de este repo es una capa de verificación determinista, no el cerebro del producto.

## Estado

**MVP funcional.**

- Motor de margen neto (US-001), pérdida evitable (US-006) y clasificación determinista de despacho (US-007).
- Cierre fiscal referencial y dashboard HTML autocontenido.
- **74 tests en verde**; MCP de Dropi conectado y probado (21 estados, 30 categorías).
- Demo con dataset simulado declarado: la cuenta no tiene historial de órdenes.
- Repo público: [MrErov/dropineto-ve](https://github.com/MrErov/dropineto-ve).

### La demo en 30 segundos

| Pedido | Margen neto | Entrega estimada | Decisión |
|--------|------------:|-----------------:|----------|
| PED-1043 | $37,50 | 90% | ✅ Despachar |
| PED-1045 | $53,80 | 85% | ✅ Despachar |
| PED-1044 | $36,00 | 50% | ⚠️ Revisar |
| PED-1042 | -$2,60 | 30% | ❌ No despachar |

De 4 pedidos, el semáforo despacha 2, deja 1 en revisión y bloquea 1. La regla es simple: se despacha solo con margen neto positivo, margen ≥20% y entrega estimada ≥70%; si el margen es positivo pero no alcanza los umbrales, se revisa; si el margen es negativo, no se despacha. El pedido trampa factura $60 y pierde $2,60 después de comisión, envío, devolución esperada e impuestos. El dashboard muestra el desglose completo y un escenario de pérdida evitable separado del margen actual.

[![Vista del dashboard de DropiNeto VE](docs/demo/dashboard-preview.png)](docs/demo/dashboard-demo.html)

**Probarlo:**

```powershell
uv sync --all-groups
uv run dropineto demo
```

### Impacto en entregas

La rúbrica de la hackatón pesa 35% el impacto en órdenes efectivamente entregadas. Con 100 pedidos y la distribución de la demo (50% con entrega ≥85%, 25% entre 50-69%, 25% <50%), despachar todo entrega ~64. Con el semáforo, los de alto riesgo no se despachan: se les ofrece confirmar o pagar anticipado; los medios se confirman antes de despachar. Con supuestos declarados (confirmación 50%→70%, prepago 30%→70%), el esperado es ~79 entregados: +15 pp. Es una estimación, no una promesa; el cálculo usa la distribución de la demo, no una medición.

### Qué es real y qué es simulado

| Elemento | Estado |
|----------|--------|
| Conexión con el MCP oficial de Dropi | ✅ Real y probada (21 estados, 30 categorías; la cuenta no tiene pedidos) |
| Motor de margen y pérdida evitable | ✅ Real, determinista, con 74 pruebas |
| Dashboard HTML y cierre fiscal | ✅ Real, offline y con parámetros configurables |
| Pedidos de la demo | ⚠️ Simulados y declarados en pantalla |
| Huella del comprador | ⚠️ Simulada (la cuenta no tiene historial) |
| Escenario de pérdida evitable | ⚠️ Estimación con +10 puntos y tope 95%; no es un ahorro garantizado |

### Por qué no es otro panel de stock

- No muestra inventario ni ventas: responde **cuánto te queda neto** después de comisión, envío, devolución esperada e impuestos.
- No deja el número en manos de la IA: Claude explica; el motor determinista calcula con `Decimal`, versión y supuestos visibles.
- No promete milagros: el escenario de pérdida evitable está separado del margen actual y marcado como estimación.
- Es read-only: no crea pedidos, no mueve dinero y no toca la wallet.
- No muestra PII: el contrato de entrada rechaza nombres, teléfonos y direcciones; el dashboard solo usa IDs y métricas.
- Funciona desde Claude, donde el vendedor ya trabaja, y genera un HTML sin CDN ni JavaScript.

### Fuera de alcance

- **Selección de producto y país:** DropiNeto decide sobre los pedidos que ya tienes; no elige qué vender ni en qué mercado.
- **Publicidad y CPA:** el motor calcula el margen antes de pauta. Ese margen neto es tu **CPA máximo**: si el costo de adquisición por pedido lo supera, la operación pierde. No se integra Meta Ads porque la hackatón limita la integración al MCP de Dropi.
- **Escritura en la cuenta:** el MVP es read-only; no crea pedidos, no cambia estados y no toca la wallet.

## Video de entrega

El video final (`artifacts/dropineto-demo-60s-final.mp4`) dura 54 s, está en 1920×1080, con voz en español y subtítulos. Se adjunta en la plataforma de la hackatón y no se versiona en el repo para mantenerlo liviano. El guion y la guía de grabación están en [docs/video-script.md](docs/video-script.md) y [docs/grabar-video.md](docs/grabar-video.md).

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

## Motor de margen (US-001 + US-006 + US-007 + US-008)

```powershell
uv sync --all-groups
uv run pytest -q
```

- Specs auditadas: [US-001](specs/US-001.spec.md), [US-006](specs/US-006.spec.md), [US-007](specs/US-007.spec.md) y [US-008](specs/US-008.spec.md), sin hallazgos bloqueantes.
- Auditorías: [US-001](specs/US-001.audit.4.md), [US-006](specs/US-006.audit.1.md), [US-007](specs/US-007.audit.2.md) y [US-008](specs/US-008.audit.9.md).
- Implementación: `src/dropineto/domain/`.
- Regla: `Decimal` + `ROUND_HALF_UP`, sin FX implícito, sin I/O.
- Pérdida esperada: `(1 − p_entrega) × costo_manejo_devolución`.
- Pérdida evitable (escenario): `(objetivo − p_entrega) × costo_manejo`, con `objetivo = min(p + 0.10, 0.95)`. No altera el margen ni la decisión; es una estimación, no un ahorro garantizado.
- Decisión de despacho: `ship` / `review` / `do_not_ship` con razones (`negative_net_margin`, `low_margin_pct`, `low_delivery_probability`) calculadas por `domain/policy.py`; Claude y el dashboard solo consumen el resultado.

## Dashboard y demo

```powershell
# Genera el dashboard con el dataset simulado declarado
uv run dropineto demo

# Calcula un escenario desde JSON
uv run dropineto margin --input examples/demo-orders.json

# Genera el HTML con parámetros fiscales configurables
uv run dropineto dashboard --input examples/demo-orders.json --fiscal config/fiscal-ve-2026.json --output artifacts/dashboard.html
```

El dashboard es un HTML autocontenido, sin CDN ni JavaScript, con PII enmascarada (el contrato de entrada rechaza campos de comprador), margen por pedido, decisión de despacho, escenario de pérdida evitable separado y borrador fiscal. El runbook del demo con Claude + MCP está en [docs/demo/demo-runbook.md](docs/demo/demo-runbook.md).

## Auditoría reproducible (US-008)

Cada ejecución exitosa de `margin`, `dashboard` o `demo` agrega una línea JSONL a `artifacts/audit.jsonl` (o al path indicado con `--audit`):

```powershell
uv run dropineto margin --input examples/demo-orders.json --audit artifacts/audit.jsonl
```

El registro guarda inputs saneados (sin nombres, notas, transportista ni fuentes), outputs, supuestos, versión del motor, timestamp UTC y hashes SHA-256. Es append-only y no sustituye al motor; los hashes detectan edición accidental, no son firma digital. `verify_audit_record` recalcula los hashes y detecta mutaciones de inputs, outputs y supuestos.

## Documentos

- [COMPACT.md](COMPACT.md) — contexto completo, decisiones, alcance, demo y plan.
- [AGENTS.md](AGENTS.md) — reglas para agentes que trabajen en este repo.
- [docs/context/hackathon.md](docs/context/hackathon.md) — reglas oficiales, fechas, evaluación y pitch.
- [docs/context/dropi-mcp.md](docs/context/dropi-mcp.md) — notas de integración con el MCP de Dropi.
- [docs/demo/demo-runbook.md](docs/demo/demo-runbook.md) — pasos para conectar Claude, ejecutar el flujo y grabar.
- [docs/demo/claude-connector-setup.md](docs/demo/claude-connector-setup.md) — conexión del conector personalizado Dropi MCP en Claude.ai.

## Créditos

- Bootstrap y workflow de ingeniería: [Poseidon Agent](https://github.com/MrErov/poseidon-agent) y [Keel Nav](https://github.com/MrErov/keel-nav).
- Diseño del dashboard: [Impeccable](https://github.com/pbakaus/impeccable).

## Aviso

DropiNeto VE calcula estimaciones y borradores. No sustituye la revisión de un contador ni la declaración oficial ante el SENIAT. No crea pedidos, no mueve dinero y no accede a la wallet de Dropi.
