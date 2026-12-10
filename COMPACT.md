# COMPACT — DropiNeto VE

> Documento de contexto para abrir una sesión nueva en esta carpeta y construir el MVP con **Poseidon Agent**.
>
> **Última actualización:** 2026-12-10
> **Estado:** MVP implementado (motor, dashboard, CLI, 41 tests). MCP conectado y probado; video y cuestionario listos para la entrega.
> **Nombre del proyecto:** DropiNeto VE
> **Repo local:** `C:\Users\hp\Desktop\Proyectos\dropineto-ve`
> **Repo remoto:** `https://github.com/MrErov/dropineto-ve` (público).
> **Entrega oficial:** video de 60 s + cuestionario de 5 preguntas + solución (enlace o archivos).

---

## 0. Resumen ejecutivo

**DropiNeto VE** es un copiloto de rentabilidad para dropshippers venezolanos que venden con Dropi. Usa **Claude** conectado al **MCP oficial de Dropi** para leer pedidos, envíos, catálogo y huella del comprador, y responde en lenguaje natural:

- “¿Cuánto gané realmente ayer?”
- “¿Qué pedidos me conviene despachar?”
- “¿Qué tengo que declarar este mes?”

La ventaja competitiva es la combinación de **datos reales de Dropi + lógica fiscal venezolana + cálculo determinista de margen neto**. Un motor Python testeado valida cada número y genera el dashboard; Claude orquesta, conversa y explica. No es otro chatbot de pedidos.

**Pivote clave:** la hackatón exige Claude como única IA y el MCP de Dropi como única integración. La arquitectura original con FastAPI + LangGraph + cliente MCP propio queda fuera del MVP. El producto es **Claude-first**, con Python como capa de verificación y generación del Artifact.

---

## 1. Hackatón: reglas que mandan

### 1.1 Fechas

- **4 dic, 7:00 p.m. Colombia:** live de lanzamiento y apertura de inscripción.
- **9–12 dic:** bootcamp en vivo por YouTube (9, 10 y 11 a las 7:00 p.m.; 12 a las 12:00 p.m.).
- **14 dic, 12:00 p.m. Colombia:** cierre de entregas.
- **14 dic, 7:00 p.m. Colombia:** gala de premiación; los finalistas presentan en vivo.

### 1.2 Restricciones críticas

1. **La IA debe ser Claude.** Es la única IA integrada con el MCP de Dropi. No se puede usar otra IA.
2. **Solo se permite el MCP de Dropi.** No la API directa de Dropi ni otras APIs de datos.
3. **No hay base de datos de prueba.** Se trabaja con la cuenta real. No crear pedidos de prueba: un pedido creado por la IA es real y se despacha.
4. **Cada pedido creado por la IA requiere aprobación humana.**
5. **No mostrar PII de compradores:** nombres, teléfonos, direcciones, llaves ni credenciales.
6. **Declarar qué funciona y qué es simulado.** Las simulaciones bien explicadas pueden participar.
7. **Una entrega por perfil y por usuario.** Se puede trabajar en equipo, pero se sube una sola entrega.
8. **Los líderes del bootcamp no compiten.**

### 1.3 Entregables

1. **Video:** máximo 60 s, MP4/MOV, hasta 200 MB, máximo 1080p, horizontal o vertical, en español, sin música con derechos de autor.
2. **Cuestionario:** 5 preguntas, una por criterio, máximo 800 caracteres cada una. Debe explicar qué funciona hoy y qué es simulado.
3. **Solución:** nombre y descripción, tipo (prompt, Artifact, flujo, código o idea), enlace público o archivos adjuntos. Se puede actualizar hasta el cierre.

### 1.4 Evaluación

| Criterio | Peso |
| --- | --- |
| Impacto en pedidos realmente entregados | **35%** |
| Resuelve un problema operativo real | **20%** |
| Innovación y creatividad | **20%** |
| Uso efectivo de la IA y el MCP | **15%** |
| Viabilidad, claridad y demostración | **10%** |

**Lectura:** no se premia la complejidad técnica. Una idea simple que funcione puede ganar. La demo de 60 s y la claridad del caso son decisivas.

### 1.5 Premios

- **Primer lugar:** 2.700 USD.
- **Segundo lugar:** 1.400 USD.
- Sin categorías: dropshippers, proveedores y marcas propias compiten por los mismos premios.

### 1.6 Formulario “Copiloto Hack-atón”

1. **Nombre:** `DropiNeto VE`
2. **Qué hace / para quién / cómo se usa:** ver pitch en la sección 3.
3. **Tipo de solución:** `Python u otro código` (compatible con Claude + MCP + motor Python).
4. **Repo o zip:** repo público `https://github.com/MrErov/dropineto-ve`; respaldo `dropineto-ve.zip`.

> Si el formulario ya no permite editar el nombre, la alternativa es `DropiPilot VE`. La decisión de producto es **DropiNeto VE**.

---

## 2. Problema

El dropshipper venezolano que vende con Dropi ve precio de venta, costo del producto, comisión, envío, devoluciones e impuestos, pero **no sabe cuánto le queda realmente neto por pedido**. Ese cálculo vive en Excel, WhatsApp, notas y supuestos. Además:

- La probabilidad de entrega del comprador no se usa para decidir si despachar.
- Las devoluciones se descubren tarde y se comen el margen.
- El cierre fiscal mensual se hace manual, con riesgo de errores y olvidos.
- No hay una vista consolidada de rentabilidad por producto, transportadora o período.

**Consecuencia:** se venden pedidos que parecen rentables y terminan en pérdida; se paga impuestos sin saber si el negocio realmente gana; se decide con datos incompletos.

---

## 3. Solución y pitch

### 3.1 Pitch corto

> DropiNeto VE es un copiloto de rentabilidad para dropshippers venezolanos que venden con Dropi. Hoy el vendedor ve el precio de venta y el costo del producto, pero no sabe cuánto le queda realmente después de comisión, envío, devoluciones e impuestos. El copiloto usa Claude conectado al MCP oficial de Dropi para leer pedidos, envíos, catálogo y probabilidad de entrega, y cruza esa data con las reglas fiscales venezolanas (IVA, ISLR y municipales). El vendedor le pregunta en lenguaje natural: “¿cuánto gané ayer?”, “¿qué pedidos me conviene despachar?” o “¿qué tengo que declarar este mes?”. Claude devuelve el margen neto por pedido, alertas de riesgo de devolución y un borrador de cierre fiscal para revisar con el contador. Un motor Python determinista valida cada número y genera el dashboard, para que la respuesta sea auditable y no una alucinación. Es para dropshippers y contadores que hoy cuadran todo en Excel y WhatsApp. Se usa desde Claude Desktop: conectas tu cuenta de Dropi una vez y hablas con el copiloto; no hay que aprender otro panel.

### 3.2 One-liner

> **DropiNeto no te dice cuánto vendiste; te dice cuánto te quedó.**

### 3.3 Tagline

> **Tu ganancia real, sin Excel.**

### 3.4 Por qué el nombre

- “Neto” es el beneficio exacto: lo que queda después de comisión, envío, devoluciones e impuestos.
- Es corto, pronunciable y no aparece en una búsqueda rápida.
- “VE” marca la ventaja local; el producto puede escalar a LatAm quitando el sufijo.
- Evita nombres genéricos de hackatón (“DropiPilot”, “DropiAgent”, “DropiCopilot”).

### 3.5 Por qué este equipo

El autor del proyecto (MrErov / Eurick Ospino) ya construyó:

- **ContaFis Odoo:** cumplimiento fiscal, parafiscal y documental para Venezuela; calendario SENIAT 2026; 337 tests.
- **ContaFis Assistant:** asistente fiscal con RAG y LangGraph; 680 tests.
- **Poseidon Agent:** workflow de agentes con TDD estricto, gates deterministas y control de drift.
- **Keel Nav:** metodología SDD + TDD + ODD para ingeniería con IA.

Ese fondo es el foso: la lógica fiscal y la disciplina de tests no se improvisan en una hackatón.

### 3.6 Arquitectura

```text
Claude Desktop / Claude Project
  ├── Instrucciones DropiNeto (método, fórmulas, guardrails)
  ├── MCP oficial de Dropi (pedidos, envíos, catálogo, huella)
  └── Artifact / dashboard de margen y riesgo
        ▲
        │ valida números y genera HTML
  Motor Python determinista (Decimal + tests)
```

- **Claude** es el cerebro y la interfaz: consulta el MCP, razona, explica y crea el Artifact.
- **El motor Python** replica las fórmulas, valida los números y produce el dashboard de forma reproducible. Es la capa de confianza y auditoría.
- **Poseidon Agent** es el workflow interno de ingeniería (spec → auditoría → TDD → vertical slice), no la interfaz del producto.
- **LangGraph, FastAPI, SQLite/Postgres y Docker salen del MVP.** Añaden riesgo y no aportan al video de 60 s.

---

## 4. Usuario objetivo

### 4.1 Usuario primario

**Dropshipper venezolano que vende con Dropi**, con operación pequeña o mediana:

- Vende por Instagram, WhatsApp, Shopify o tienda propia.
- Usa Dropi para catálogo, logística y pagos contra entrega.
- No tiene contador interno o tiene uno externo.
- Hoy cuadra pedidos, envíos y márgenes en Excel/WhatsApp.
- Le interesa saber qué pedidos despachar y cuánto le queda realmente.

### 4.2 Usuario secundario

**Contador o asesor fiscal** que lleva la operación del dropshipper:

- Necesita un libro de ventas, costos y obligaciones ordenado.
- Revisa y firma el cierre; el copiloto solo prepara el borrador.
- Valora trazabilidad, supuestos visibles y exportación.

### 4.3 Jobs to be done

- “Cuando cierro el día, quiero saber cuánto gané de verdad, para no confundir facturación con utilidad.”
- “Antes de despachar, quiero saber si este pedido me conviene, para no perder plata con devoluciones.”
- “A fin de mes, quiero saber qué tengo que declarar y qué papeles preparar, para no atrasarme con el SENIAT.”
- “Quiero comparar transportadoras y productos por margen real, no solo por precio.”

---

## 5. Flujo de uso

1. **Conexión:** el vendedor abre Claude Desktop y conecta el MCP de Dropi vía OAuth en `oauth.dropi.co`. Nunca entrega su contraseña al copiloto.
2. **Contexto:** activa el proyecto/instrucciones **DropiNeto VE** en Claude.
3. **Pregunta:** el vendedor escribe o usa una sugerencia: “¿Cuánto gané ayer?”, “¿Qué pedidos me conviene despachar?”, “¿Qué tengo que declarar este mes?”.
4. **Tool calling:** Claude consulta pedidos, envíos, catálogo y huella del comprador a través del MCP. Solo lectura en el MVP.
5. **Cálculo:** el motor determinista calcula margen neto, pérdida esperada por devolución e impuestos estimados. Claude no inventa dinero; usa las fórmulas y el motor.
6. **Respuesta:** Claude muestra el desglose, cita los pedidos usados, marca supuestos y genera un Artifact con el dashboard.
7. **Cierre:** a fin de mes, genera un borrador de cierre fiscal (ventas, costos, IVA, ISLR, municipal) para que el contador lo revise.
8. **Exportación:** CSV/JSON/HTML del reporte y del borrador.

---

## 6. Diferenciadores

1. **Margen neto real, no facturación.** Descuenta comisión, envío, devolución esperada e impuestos.
2. **Huella del comprador integrada.** La probabilidad de entrega entra en la decisión de despacho y en la pérdida esperada.
3. **Fiscalidad venezolana.** IVA, ISLR, municipal, calendario SENIAT y borrador de cierre.
4. **Determinismo + IA.** Los números se calculan con código testeado; Claude explica y conversa.
5. **Auditoría.** Cada respuesta guarda inputs, supuestos, versión del motor y timestamp.
6. **Claude-native.** Se usa donde el jurado ya trabaja: Claude Desktop + MCP, sin otra app que aprender.
7. **Demo honesta.** Modo real o simulación declarada; nunca datos de compradores reales en el video.

---

## 7. Alcance del MVP

### 7.1 Dentro del MVP

- **Claude Project / instrucciones:** método DropiNeto, fórmulas, tono, guardrails y formato de respuesta.
- **MCP read-only:** listar pedidos, detalle, cotizar envío, buscar productos, consultar huella del comprador.
- **Modelo de dominio:** pedidos, ítems, productos, envíos, riesgo del comprador, comisiones, impuestos.
- **Motor de margen:** cálculo determinista con `Decimal`, desglose por pedido y agregados.
- **Riesgo de devolución:** probabilidad de entrega + pérdida esperada; flag de “despachar / revisar / no despachar”.
- **Artifact dashboard:** margen por pedido, ranking de productos, riesgo y resumen fiscal; PII enmascarada.
- **Calendario fiscal VE:** obligaciones configurables y alertas.
- **Borrador de cierre mensual:** ventas, costos, IVA, ISLR y municipal; exportable.
- **Modo simulación:** dataset de demo claramente etiquetado para el video y los tests.
- **Tests:** unitarios de dinero/impuestos, paridad entre Claude y el motor, e2e del flujo de demo.
- **Kit de entrega:** guion del video, cuestionario respondido, README y zip/repo.

### 7.2 Fuera del MVP

- Crear órdenes en Dropi (escritura) sin confirmación humana.
- Pagos, cobros o dispersión de dinero.
- Declaración automática ante el SENIAT.
- Integración con Odoo.
- WhatsApp productivo.
- Multi-país / multi-moneda completo (dejar la arquitectura preparada).
- Gestión de usuarios/equipos.
- Facturación fiscal certificada.
- App web propia, LangGraph, FastAPI, base de datos y Docker.

---

## 8. Requisitos funcionales

| ID | Requisito | Prioridad |
| --- | --- | --- |
| RF-01 | Instrucciones de Claude con el método, fórmulas y guardrails de DropiNeto. | Must |
| RF-02 | Conectar y revocar el MCP de Dropi vía OAuth en Claude Desktop. | Must |
| RF-03 | Listar y detallar pedidos por fecha/estado a través del MCP. | Must |
| RF-04 | Calcular margen neto por pedido y agregado, con desglose. | Must |
| RF-05 | Estimar riesgo de devolución con huella del comprador y pérdida esperada. | Must |
| RF-06 | Clasificar pedidos en “despachar / revisar / no despachar”. | Must |
| RF-07 | Mostrar calendario fiscal VE y obligaciones del período. | Must |
| RF-08 | Generar borrador de cierre mensual exportable. | Should |
| RF-09 | Generar Artifact dashboard con margen, riesgo y resumen fiscal; PII enmascarada. | Must |
| RF-10 | Motor Python determinista que valide los números y tenga paridad con Claude. | Must |
| RF-11 | Guardar auditoría de cálculos (inputs, supuestos, versión, timestamp). | Must |
| RF-12 | Modo simulación declarado, con dataset etiquetado. | Must |
| RF-13 | Exportar reportes CSV/JSON/HTML. | Should |
| RF-14 | Guardrails: sin escritura sin confirmación, sin wallet, sin contraseña, sin PII. | Must |
| RF-15 | Kit de entrega: video 60 s, cuestionario, README y enlace/zip. | Must |

---

## 9. Requisitos no funcionales

| ID | Requisito |
| --- | --- |
| RNF-01 | Dinero con `Decimal`; nunca `float`. Redondeo explícito y testeado. |
| RNF-02 | TDD: todo cálculo crítico tiene test antes de implementación. |
| RNF-03 | Pydantic v2 para contratos; tipos estrictos. |
| RNF-04 | Python 3.12 + `uv` para reproducibilidad. |
| RNF-05 | Claude Desktop como interfaz principal; sin app web propia. |
| RNF-06 | Solo MCP de Dropi; sin API directa ni otras fuentes de datos. |
| RNF-07 | Secretos solo en `.env`; tokens nunca en logs ni en el repo. |
| RNF-08 | Minimización de PII; datos enmascarados en demo y logs. |
| RNF-09 | UI/respuestas en español; formato de moneda/fecha VE. |
| RNF-10 | Respuesta de 100 pedidos en menos de 30 s (incluyendo tool calls). |
| RNF-11 | Reproducible con `uv run`; sin Docker para el MVP. |
| RNF-12 | Disclaimer fiscal visible y en el README. |

---

## 10. Modelo de dominio propuesto

> Ajustar en Fase 1a. Los nombres son orientativos.

- **Order:** `id`, `status`, `created_at`, `customer_masked`, `currency`, `subtotal`, `shipping_charged`, `total`, `payment_method`, `carrier`, `tracking`, `raw_payload`.
- **OrderItem:** `order_id`, `product_id`, `sku`, `name`, `qty`, `unit_cost`, `unit_price`.
- **Product:** `id`, `name`, `category`, `supplier_price`, `suggested_price`, `weight`, `dimensions`, `stock`.
- **ShipmentQuote:** `carrier`, `price`, `eta_days`, `origin`, `destination`, `confidence`.
- **BuyerRisk:** `buyer_id_masked`, `delivery_probability`, `score`, `signals`, `source`, `fetched_at`.
- **Fee:** `type` (dropi, payment, other), `amount`, `rate`, `currency`.
- **TaxProfile:** `country`, `iva_rate`, `islr_rate`, `municipal_rate`, `withholdings`, `calendar`, `source`, `valid_from`.
- **MarginResult:** `order_id`, `revenue`, `product_cost`, `dropi_fee`, `shipping_cost`, `expected_return_loss`, `taxes`, `net_margin`, `margin_pct`, `improved_delivery_probability`, `avoidable_return_loss`, `is_profitable`, `decision`, `decision_reasons`, `engine_version`, `assumptions`, `evidence`.
- **FiscalObligation:** `type`, `period`, `due_date`, `estimated_amount`, `status`, `source`.
- **AuditRecord:** `id`, `action`, `inputs_hash`, `outputs_hash`, `engine_version`, `created_at`.

---

## 11. Fórmulas del motor de margen

> Punto de partida. Deben validarse con un contador y quedar parametrizadas. No constituyen asesoría fiscal.

```text
gross_revenue        = Σ(item.unit_price × item.qty) + shipping_charged
product_cost         = Σ(item.unit_cost × item.qty)
dropi_fee            = gross_revenue × dropi_fee_rate        # o monto fijo según contrato
shipping_cost        = quote.price
delivery_probability = buyer_risk.delivery_probability       # 0..1
expected_return_loss = (1 − delivery_probability) × return_handling_cost
avoidable_target     = delivery_probability if delivery_probability ≥ 0.95 else min(delivery_probability + 0.10, 0.95)
avoidable_return_loss = (avoidable_target − delivery_probability) × return_handling_cost
taxes_estimate       = iva_estimate + islr_estimate + municipal_estimate
net_margin           = gross_revenue − product_cost − dropi_fee − shipping_cost − expected_return_loss − taxes_estimate
margin_pct           = net_margin / gross_revenue

# Política determinista (US-007)
if net_margin < 0:                                      decision = do_not_ship
elif margin_pct < 0.20 or delivery_probability < 0.70:  decision = review
else:                                                   decision = ship
```

Notas:

- `expected_return_loss` solo cuenta el costo adicional de manejar la devolución; producto y envío ya se restaron como costos ciertos (sin doble conteo).
- `avoidable_return_loss` es un escenario separado: no se suma al margen ni cambia la decisión de despacho.
- `decision` y `decision_reasons` los calcula `domain/policy.py`; ni Claude ni el dashboard recalculan los umbrales.
- El IVA suele trasladarse al cliente; si el vendedor no lo discrimina, sí afecta su margen. Modelar ambos escenarios.
- El ISLR es progresivo y depende de la renta anual; para el MVP usar una estimación configurable y marcarla como tal.
- Los municipales varían por alcaldía; parametrizar.
- Las devoluciones pueden recuperar parte del producto; modelar `recovery_rate`.
- Guardar `assumptions` y `engine_version` en cada resultado.

---

## 12. Integración con el MCP de Dropi

### 12.1 Datos oficiales

- **URL:** `https://mcp.dropi.co/mcp`
- **Auth:** OAuth en `https://oauth.dropi.co`; el usuario elige el país de su cuenta.
- **Una sesión abierta por cuenta.**
- **Nunca** pedir ni almacenar la contraseña de Dropi fuera del flujo OAuth.
- **Solo Claude** está integrado con el MCP; no usar otra IA.

### 12.2 Herramientas publicadas

- **Pedidos:** crear orden, listar órdenes, detalle de orden, estados de orden.
- **Envíos:** cotizar envío, transportadoras, departamentos y ciudades.
- **Catálogo:** buscar productos, listar categorías.
- **Huella del comprador:** perfil de huella digital.

> Los nombres exactos, schemas y permisos deben descubrirse contra el servidor MCP. No hardcodear nombres de tools sin verificar.

### 12.3 Estrategia de integración

- Empezar **read-only**: listar órdenes, detalle, cotizar envío, buscar productos, huella.
- El MCP se conecta directamente a Claude Desktop; no construimos un cliente MCP propio.
- El motor Python recibe los datos normalizados (JSON exportado o fixture) y calcula.
- Para tests y video: dataset de simulación etiquetado, con la misma forma que el MCP.
- Manejar rate limits/errores con mensajes claros; no reintentar a ciegas.
- Escritura (crear orden) solo con confirmación humana explícita y fuera del MVP.

---

## 13. Stack propuesto

> Validar en Fase 1a; no es una imposición.

- **Claude Desktop / Claude Project** como interfaz y orquestador.
  - Alternativa si no está instalado: **Claude Code + MCP** (`claude mcp add --transport http dropi-mcp https://mcp.dropi.co/mcp`). La demo sería terminal + dashboard HTML.
- **Dropi MCP** como única fuente de datos.
- **Python 3.12** + **uv**.
- **Pydantic v2** para contratos.
- **pytest** para TDD.
- **Jinja2** para la plantilla HTML del Artifact.
- **Typer + Rich** para el CLI de verificación y exportación.
- **JSON/CSV** como formato de intercambio; sin base de datos en el MVP.
- **Ruff** para lint/format; **mypy** opcional.
- **GitHub** para el repo; **zip** como respaldo de entrega.

### 13.1 Estructura propuesta

```text
dropineto-ve/
├── AGENTS.md
├── COMPACT.md
├── README.md
├── docs/
│   └── context/
│       ├── dropi-mcp.md
│       ├── hackathon.md
│       └── dropi-live-transcript.txt
├── specs/                  # Artefactos de Poseidon
├── src/
│   └── dropineto/
│       ├── domain/         # Modelos, dinero, margen, impuestos
│       ├── engine/         # Cálculos deterministas
│       ├── render/         # Plantilla HTML del Artifact
│       ├── audit/          # Registro de supuestos y versión
│       └── cli.py
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
├── prompts/
│   ├── system.md           # Instrucciones para Claude
│   └── examples/           # Preguntas y respuestas esperadas
├── artifacts/
│   └── dashboard.html.j2
├── scripts/                # Demo, export, video prep
├── .env.example
├── .gitignore
├── pyproject.toml
└── README.md
```

---

## 14. Plan con Poseidon Agent

### 14.1 Preparación

```powershell
# En la raíz del proyecto
# 1. Copiar .meta-skills/ desde el repo de Poseidon (ya copiado en este bootstrap)
# 2. Configurar executor
poseidon config init
# 3. Verificar
poseidon doctor
poseidon status
```

> **Nota del entorno:** `poseidon.exe` está bloqueado por Application Control en esta máquina. Usar el módulo Python desde el repo de Poseidon:
>
> ```powershell
> uv run --project "C:\Users\hp\Desktop\Proyectos\poseidon-agent" python -m poseidon status
> uv run --project "C:\Users\hp\Desktop\Proyectos\poseidon-agent" python -m poseidon run -i
> ```
>
> Verificado: `python -m poseidon status` muestra las 6 fases como `ready`.
>
> **Bloqueo conocido (2026-12-04):** `--executor opencode` se cuelga y el modelo NIM por defecto (`kimi-k2-instruct`) devuelve HTTP 410. Si vuelve a pasar, escribir la spec a mano con `templates/spec.template.md` y auditar con un subagente ciego usando `.meta-skills/02-egm-goldfish-audit.md`. No saltarse la auditoría.

### 14.2 Fases

1. **Fase 0 — Context Bootstrap:** usar `COMPACT.md`, `docs/context/hackathon.md`, `docs/context/dropi-mcp.md`.
2. **Fase 1a — Spec Writer:** generar `specs/US-001.spec.md` para el copiloto Claude-first + motor de verificación.
3. **Fase 1b — Goldfish Audit:** auditar la spec sin historial; corregir hasta `audited`/`approved`.
4. **Fase 2 — TDD:** ciclos rojo-verde-refactor; no borrar tests.
5. **Fase 3 — ODD Vertical Slice:** flujo completo: pregunta → MCP → datos → margen → riesgo → Artifact.
6. **Fase 4 — Drift Control:** revisar desviaciones y cerrar.

### 14.3 Reglas

- La Fase 2 no arranca hasta que la spec esté `audited` o `approved`.
- Cada fase deja artefacto en `specs/`.
- No se acepta “done” sin evidencia de tests.
- Claude no calcula dinero “a ojo”; el motor determinista valida.
- Documentar supuestos fiscales; no inventar reglas.
- El objetivo final es la **entrega oficial**, no un producto completo: video + cuestionario + solución.

---

## 15. Guion de demo (60 segundos)

| Segundo | Plano | Qué se dice / muestra |
| --- | --- | --- |
| 0–5 | Hook | “Este pedido parece rentable. Después de comisión, envío, devolución e IVA, pierde plata.” |
| 5–15 | Conexión | “DropiNeto VE: Claude conectado al MCP oficial de Dropi. Le pregunto cuánto gané ayer.” |
| 15–30 | Pregunta | Claude consulta pedidos y muestra el margen neto con desglose. |
| 30–42 | Pedido trampa | Un pedido con 40% de probabilidad de devolución; el margen bruto es positivo, el neto es negativo. |
| 42–50 | Decisión | “¿Qué pedidos me conviene despachar?” Claude marca despachar/revisar/no despachar. |
| 50–57 | Artifact | Dashboard con margen, riesgo y calendario fiscal; PII enmascarada. |
| 57–60 | Cierre | “DropiNeto no te dice cuánto vendiste; te dice cuánto te quedó.” |

**Consejo:** grabar el video temprano. No depender de una demo en vivo para la entrega. Si se usan datos simulados, decirlo en el video y en el cuestionario.

---

## 16. Cuestionario (borrador)

> 5 preguntas, máximo 800 caracteres cada una. Ajustar con evidencia real antes de enviar.

1. **Impacto en pedidos entregados (35%):** DropiNeto detecta pedidos que parecen rentables pero pierden dinero al descontar comisión, envío, devolución esperada e impuestos. Al priorizar pedidos con mayor probabilidad de entrega y margen neto positivo, el vendedor enfoca su operación en los pedidos que sí se van a entregar y deja de subsidiar devoluciones.
2. **Problema operativo real (20%):** El dropshipper venezolano calcula márgenes en Excel y WhatsApp, sin incluir devoluciones ni obligaciones fiscales. El copiloto le da una respuesta auditable en lenguaje natural y un borrador de cierre para su contador, sin otro panel.
3. **Innovación (20%):** Combina el MCP de Dropi con un motor determinista de margen y reglas fiscales venezolanas. Claude conversa; el motor valida. Esa separación evita alucinaciones financieras y hace la respuesta reproducible.
4. **Uso de IA y MCP (15%):** Claude consulta pedidos, envíos, catálogo y huella del comprador a través del MCP oficial. El motor Python cruza esos datos con comisiones, riesgo y taxes. La demo muestra el tool calling y el desglose, no solo un chat.
5. **Viabilidad y claridad (10%):** MVP read-only, sin escritura ni pagos. Repo con tests, instrucciones de Claude, plantilla de Artifact y video de 60 s. [Declarar aquí si la demo usa datos reales o simulados.]

---

## 17. Riesgos y mitigaciones

| Riesgo | Mitigación |
| --- | --- |
| La hackatón exige Claude y MCP; la arquitectura original no aplica. | Pivote a Claude-first + motor Python de verificación. |
| No hay cuenta Dropi con pedidos suficientes. | Modo simulación declarado; buscar cuenta real para el video. |
| El MCP falla o cambia schemas. | Probar temprano; congelar JSON de ejemplo; no hardcodear tools. |
| Reglas fiscales incompletas o mal interpretadas. | Parametrizar, documentar supuestos, validar con contador, disclaimer. |
| PII en el video. | Enmascarar nombres, teléfonos y direcciones; revisar frame por frame. |
| Scope creep. | MVP read-only; sin web app, LangGraph, FastAPI ni Docker. |
| Claude “inventa” números. | Motor determinista obligatorio; tests de paridad; mostrar desglose. |
| Video de 60 s mal ensayado. | Guion cerrado, grabación temprana, subtítulos en español. |
| Entrega incompleta. | Checklist: video + 5 respuestas + enlace/zip + declaración de simulación. |
| Tiempo de hackatón. | Vertical slice primero; demo script ensayado; repo mínimo. |

---

## 18. Preguntas abiertas

1. ¿Tenemos una cuenta Dropi real con pedidos para el video? ¿De qué país?
2. ¿Claude Desktop está instalado y con plan que permita MCP? ¿Pro/Team?
3. ¿El repo será público? ¿Creamos `https://github.com/MrErov/dropineto-ve` ahora?
4. ¿Entrega con enlace al repo, zip, o ambos?
5. ¿Qué reglas fiscales exactas entran al MVP y con qué fuente? Validar con contador.
6. ¿La demo usará datos reales o simulación declarada?
7. ¿Grabamos voz en off o solo pantalla + texto?
8. ¿Mantenemos “VE” en el nombre o dejamos la puerta abierta a LatAm?

---

## 19. Enlaces

- Dropi VE: https://dropi.co/ve
- Hackatón: https://dropi.co/hackaton
- Dropi MCP: https://dropi.co/ve/mcp-claude
- Hackatón (Luma): https://luma.com/se21yfdf
- Live YouTube: https://www.youtube.com/watch?v=yo_3anKx2Bk
- GitHub del autor: https://github.com/MrErov
- Poseidon Agent: https://github.com/MrErov/poseidon-agent
- Keel Nav: https://github.com/MrErov/keel-nav
- ContaFis Odoo: https://github.com/MrErov/contafis-odoo
- ContaFis Assistant: https://github.com/MrErov/contafis-assistant

---

## 20. Prompt de arranque para la nueva sesión

Copiar y pegar en la sesión nueva abierta en esta carpeta:

```text
Estoy en la carpeta dropineto-ve. Lee COMPACT.md, AGENTS.md y docs/context/*.md.
Luego arranca Poseidon Agent en modo interactivo (`poseidon run -i`) y ejecuta la Fase 0 (context bootstrap).
Después propón la spec US-001 para el MVP Claude-first de DropiNeto VE: Claude Desktop + MCP de Dropi + motor Python determinista que valida los números y genera el Artifact.
No escribas código hasta que la spec esté auditada.
Usa TDD estricto, no borres tests y documenta los supuestos fiscales.
```

---

## 21. Definición de done del MVP

- [ ] Claude Project/instrucciones con el método, fórmulas y guardrails.
- [ ] MCP de Dropi conectado y probado con una cuenta real o simulación declarada.
- [ ] Lista pedidos y calcula margen neto por pedido con desglose.
- [ ] Responde preguntas en lenguaje natural citando los datos usados.
- [ ] Alerta riesgo de devolución usando huella del comprador.
- [ ] Clasifica pedidos en despachar/revisar/no despachar.
- [ ] Genera Artifact dashboard con PII enmascarada.
- [ ] Muestra calendario fiscal VE y borrador de cierre mensual.
- [ ] Motor Python con tests de dinero, impuestos y paridad.
- [ ] Video de 60 s grabado y revisado.
- [ ] Cuestionario de 5 preguntas respondido.
- [ ] Enlace/zip listo y probado desde otro equipo.
- [ ] README con arquitectura, supuestos, limitaciones y declaración de simulación.
- [ ] Disclaimer fiscal visible.
