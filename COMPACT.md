# COMPACT — DropiNeto VE

> Documento de contexto para abrir una sesión nueva en esta carpeta y construir el MVP con **Poseidon Agent**.
>
> **Última actualización:** 2026-12-04
> **Estado:** pre-código. Solo contexto, decisiones y alcance. No hay implementación todavía.
> **Nombre del proyecto:** DropiNeto VE
> **Repo local:** `C:\Users\hp\AppData\Local\Temp\opencode\dropineto-ve`
> **Repo remoto:** pendiente de crear.

---

## 0. Resumen ejecutivo

**DropiNeto VE** es un copiloto de rentabilidad para dropshippers venezolanos que venden con Dropi. Se conecta al MCP oficial de Dropi, cruza pedidos, envíos, catálogo y huella del comprador con comisiones, devoluciones y obligaciones fiscales venezolanas, y responde en lenguaje natural:

- “¿Cuánto gané realmente ayer?”
- “¿Qué pedidos me conviene despachar?”
- “¿Qué tengo que declarar este mes?”

El objetivo de la hackatón es un **MVP demoable, auditable y con TDD**, construido con Poseidon Agent. La ventaja competitiva es la combinación de **datos reales de Dropi + lógica fiscal venezolana + cálculo determinista de margen neto**. No es otro chatbot de pedidos.

---

## 1. Contexto de la hackatón

- **Evento:** Hackatón Dropi 2026.
- **Live de lanzamiento:** viernes 4 de diciembre de 2026, 8:00 p.m. Venezuela.
- **Web:** https://dropi.co/ve
- **Evento:** https://luma.com/se21yfdf
- **MCP:** https://dropi.co/ve/mcp-claude
- **Servidor MCP:** `https://mcp.dropi.co/mcp`
- **OAuth:** `https://oauth.dropi.co`
- **Mercado inicial:** Venezuela (Dropi VE es un mercado nuevo).
- **Tema:** conectar agentes de IA al MCP oficial de Dropi para trabajar con pedidos, envíos, catálogo y huella del comprador.
- **Fechas del bootcamp/jurado:** se confirman en el live. La web muestra un countdown a `10 | 12 | 26`.
- **Herramienta de construcción:** Poseidon Agent (6 fases Keel Nav: contexto → spec → auditoría → TDD → vertical slice → drift control).

### 1.1 Formulario “Copiloto Hack-atón”

El formulario hace 4 preguntas. Respuestas dadas hasta ahora:

1. **Nombre:** `DropiNeto VE`
2. **Qué hace / para quién / cómo se usa:** ver pitch en la sección 3.
3. **Tipo de solución:** `Python u otro código`.
4. **Repo o zip:** pendiente. El repo aún no estaba creado al momento de este compact.

**Nota:** si el formulario ya no permite editar el nombre, la alternativa es `DropiPilot VE` con el descriptor “copiloto fiscal y de rentabilidad”. La decisión de producto, sin embargo, es **DropiNeto VE**.

---

## 2. Problema

El dropshipper venezolano que vende con Dropi suele ver:

- Precio de venta.
- Costo del producto.
- Comisión de Dropi.
- Costo de envío.
- Devoluciones.
- Impuestos y obligaciones fiscales.

Pero **no sabe cuánto le queda realmente neto por pedido**. Ese cálculo vive en Excel, WhatsApp, notas y supuestos. Además:

- La probabilidad de entrega del comprador no se usa para decidir si despachar.
- Las devoluciones se descubren tarde y se comen el margen.
- El cierre fiscal mensual se hace manual, con riesgo de errores y olvidos.
- El vendedor no tiene una vista consolidada de rentabilidad por producto, transportadora o período.

**Consecuencia:** se venden pedidos que parecen rentables y terminan en pérdida; se paga impuestos sin saber si el negocio realmente gana; se toman decisiones con datos incompletos.

---

## 3. Solución y pitch

### 3.1 Pitch corto

> DropiNeto VE es un copiloto de rentabilidad para dropshippers venezolanos que venden con Dropi. Hoy el vendedor ve el precio de venta y el costo del producto, pero no sabe cuánto le queda realmente después de comisión, envío, devoluciones e impuestos. Mi copiloto se conecta al MCP oficial de Dropi, lee pedidos, envíos, catálogo y probabilidad de entrega, y cruza esa data con las reglas fiscales venezolanas (IVA, ISLR y municipales). En el día a día, el vendedor le pregunta en lenguaje natural: “¿cuánto gané ayer?”, “¿qué pedidos me conviene despachar?” o “¿qué tengo que declarar este mes?”. El agente le devuelve el margen neto por pedido, alertas de riesgo de devolución y un borrador de cierre fiscal para revisar con su contador. Es para dropshippers y contadores que hoy cuadran todo en Excel y WhatsApp. Se usa desde una interfaz web conversacional: conectas tu cuenta de Dropi una sola vez y hablas con el copiloto; no hay que aprender otro panel.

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

1. **Conexión:** el vendedor entra a la web, pulsa “Conectar Dropi” y autoriza el MCP vía OAuth en `oauth.dropi.co`. Nunca entrega su contraseña al copiloto.
2. **Sincronización:** el agente consulta pedidos, envíos, catálogo y huella del comprador. Para el MVP, solo lectura.
3. **Pregunta:** el vendedor escribe o usa una sugerencia: “¿Cuánto gané ayer?”, “¿Qué pedidos me conviene despachar?”, “¿Qué tengo que declarar este mes?”.
4. **Cálculo:** el motor determinista calcula margen neto, pérdida esperada por devolución e impuestos estimados. El LLM solo orquesta herramientas y explica.
5. **Respuesta:** el agente muestra el desglose, cita los pedidos usados y marca supuestos.
6. **Cierre:** a fin de mes, genera un borrador de cierre fiscal (ventas, costos, IVA, ISLR, municipal) para que el contador lo revise.
7. **Exportación:** CSV/PDF del reporte y del borrador.

---

## 6. Diferenciadores

1. **Margen neto real, no facturación.** Descuenta comisión, envío, devolución esperada e impuestos.
2. **Huella del comprador integrada.** La probabilidad de entrega entra en la decisión de despacho y en la pérdida esperada.
3. **Fiscalidad venezolana.** IVA, ISLR, municipal, calendario SENIAT y borrador de cierre.
4. **Determinismo + IA.** Los números se calculan con código testeado; el LLM explica y conversa.
5. **Auditoría.** Cada respuesta guarda inputs, supuestos, versión del motor y timestamp.
6. **Local-first / demo-friendly.** Adaptador de demo con fixtures para que el jurado vea el flujo aunque el MCP falle.

---

## 7. Alcance del MVP

### 7.1 Dentro del MVP

- **MCP read-only:** listar pedidos, detalle de pedido, cotizar envío, buscar productos, consultar huella del comprador.
- **Modelo de dominio:** pedidos, ítems, productos, envíos, riesgo del comprador, comisiones, impuestos.
- **Motor de margen:** cálculo determinista con `Decimal`, desglose por pedido y agregados.
- **Riesgo de devolución:** probabilidad de entrega + pérdida esperada; flag de “no despachar” o “revisar”.
- **Chat en lenguaje natural:** herramientas MCP + calculadora; respuestas con evidencia.
- **Calendario fiscal VE:** obligaciones configurables y alertas.
- **Borrador de cierre mensual:** ventas, costos, IVA, ISLR y municipal; exportable.
- **Modo demo:** fixtures locales para el jurado.
- **Tests:** unitarios de dinero/impuestos, integración del adaptador MCP, e2e del flujo de demo.
- **Docker Compose:** arranque reproducible.

### 7.2 Fuera del MVP

- Crear órdenes en Dropi (escritura) sin confirmación humana.
- Pagos, cobros o dispersión de dinero.
- Declaración automática ante el SENIAT.
- Integración completa con Odoo.
- WhatsApp productivo.
- Multi-país / multi-moneda completo (dejar la arquitectura preparada).
- Gestión de usuarios/equipos.
- Facturación fiscal certificada.

---

## 8. Requisitos funcionales

| ID | Requisito | Prioridad |
| --- | --- | --- |
| RF-01 | Conectar la cuenta de Dropi vía MCP/OAuth y desconectar. | Must |
| RF-02 | Listar y detallar pedidos por fecha/estado. | Must |
| RF-03 | Calcular margen neto por pedido y agregado. | Must |
| RF-04 | Conversar en lenguaje natural con tool calling y citar datos usados. | Must |
| RF-05 | Estimar riesgo de devolución con huella del comprador y pérdida esperada. | Must |
| RF-06 | Comparar cotizaciones de envío por ruta/transportadora. | Should |
| RF-07 | Mostrar calendario fiscal VE y obligaciones del período. | Must |
| RF-08 | Generar borrador de cierre mensual exportable. | Should |
| RF-09 | Guardar auditoría de cálculos (inputs, supuestos, versión, timestamp). | Must |
| RF-10 | Modo demo con fixtures cuando el MCP no esté disponible. | Must |
| RF-11 | Exportar reportes CSV/PDF. | Should |
| RF-12 | Guardrails: sin escritura sin confirmación, sin declarar automáticamente, disclaimer visible. | Must |
| RF-13 | Soporte de moneda y tipo de cambio explícitos (USD/VES). | Should |

---

## 9. Requisitos no funcionales

| ID | Requisito |
| --- | --- |
| RNF-01 | Dinero con `Decimal`; nunca `float`. Redondeo explícito y testeado. |
| RNF-02 | TDD: todo cálculo crítico tiene test antes de implementación. |
| RNF-03 | Pydantic v2 para contratos; tipos estrictos. |
| RNF-04 | FastAPI con OpenAPI y validación. |
| RNF-05 | Secretos solo en `.env`; tokens nunca en logs ni en el repo. |
| RNF-06 | Logs estructurados con request ID; trazabilidad de tool calls. |
| RNF-07 | Cálculo de 100 pedidos en < 2 s en local. |
| RNF-08 | Docker Compose para reproducibilidad. |
| RNF-09 | UI en español; formato de moneda/fecha VE. |
| RNF-10 | Minimización de PII; no loggear datos personales innecesarios. |
| RNF-11 | Fallback demo si el MCP falla o no hay cuenta. |
| RNF-12 | Disclaimer fiscal visible y en el README. |

---

## 10. Modelo de dominio propuesto

> Ajustar en Fase 1a. Los nombres son orientativos.

- **Order:** `id`, `status`, `created_at`, `customer`, `currency`, `subtotal`, `shipping_charged`, `total`, `payment_method`, `carrier`, `tracking`, `raw_payload`.
- **OrderItem:** `order_id`, `product_id`, `sku`, `name`, `qty`, `unit_cost`, `unit_price`.
- **Product:** `id`, `name`, `category`, `supplier_price`, `suggested_price`, `weight`, `dimensions`, `stock`.
- **ShipmentQuote:** `carrier`, `price`, `eta_days`, `origin`, `destination`, `confidence`.
- **BuyerRisk:** `buyer_id`, `delivery_probability`, `score`, `signals`, `source`, `fetched_at`.
- **Fee:** `type` (dropi, payment, other), `amount`, `rate`, `currency`.
- **TaxProfile:** `country`, `iva_rate`, `islr_rate`, `municipal_rate`, `withholdings`, `calendar`, `source`, `valid_from`.
- **MarginResult:** `order_id`, `revenue`, `product_cost`, `dropi_fee`, `shipping_cost`, `expected_return_loss`, `taxes`, `net_margin`, `margin_pct`, `confidence`, `assumptions`, `evidence`.
- **FiscalObligation:** `type`, `period`, `due_date`, `estimated_amount`, `status`, `source`.
- **AuditRecord:** `id`, `action`, `inputs_hash`, `outputs_hash`, `engine_version`, `created_at`.

---

## 11. Fórmulas del motor de margen

> Estas fórmulas son un punto de partida. Deben validarse con un contador y quedar parametrizadas. No constituyen asesoría fiscal.

```text
gross_revenue       = Σ(item.unit_price × item.qty) + shipping_charged
product_cost        = Σ(item.unit_cost × item.qty)
dropi_fee           = gross_revenue × dropi_fee_rate        # o monto fijo según contrato
shipping_cost       = quote.price
delivery_probability = buyer_risk.delivery_probability       # 0..1
expected_return_loss = (1 − delivery_probability) × (product_cost + shipping_cost + return_handling_cost)
taxes_estimate      = iva_estimate + islr_estimate + municipal_estimate
net_margin          = gross_revenue − product_cost − dropi_fee − shipping_cost − expected_return_loss − taxes_estimate
margin_pct          = net_margin / gross_revenue
```

Notas:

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

### 12.2 Herramientas publicadas

- **Pedidos:** crear orden, listar órdenes, detalle de orden, estados de orden.
- **Envíos:** cotizar envío, transportadoras, departamentos y ciudades.
- **Catálogo:** buscar productos, listar categorías.
- **Huella del comprador:** perfil de huella digital.

> Los nombres exactos, schemas y permisos deben descubrirse contra el servidor MCP. No hardcodear nombres de tools sin verificar.

### 12.3 Estrategia de integración

- Empezar **read-only**: listar órdenes, detalle, cotizar envío, buscar productos, huella.
- Aislar el cliente MCP detrás de una interfaz (`DropiGateway`) con dos implementaciones:
  - `McpDropiGateway` (real).
  - `FixtureDropiGateway` (demo/tests).
- Manejar rate limits, timeouts, reintentos con backoff y errores tipados.
- Guardar `raw_payload` para auditoría, pero minimizar PII.
- Escritura (crear orden) solo con confirmación humana explícita y fuera del MVP inicial.

---

## 13. Stack propuesto

> Validar en Fase 1a; no es una imposición.

- **Python 3.12** (Poseidon requiere 3.10+).
- **uv** para entorno y dependencias.
- **FastAPI + Uvicorn** para la API y la UI.
- **Pydantic v2 + pydantic-settings** para contratos y configuración.
- **SQLModel o SQLAlchemy 2 + Alembic**; SQLite para el MVP, PostgreSQL en Docker.
- **LangGraph + LangChain** para el agente y el tool calling.
- **MCP Python SDK** o cliente HTTP/SSE para el servidor de Dropi.
- **Jinja2 + HTMX + SSE** para una UI conversacional simple; alternativa: React si el tiempo alcanza.
- **pytest + pytest-asyncio + respx + freezegun** para tests.
- **Ruff** para lint/format; **mypy** opcional.
- **Docker + docker-compose** para demo reproducible.

### 13.1 Estructura propuesta

```text
dropineto-ve/
├── AGENTS.md
├── COMPACT.md
├── README.md
├── docs/
│   └── context/
│       ├── dropi-mcp.md
│       └── hackathon.md
├── specs/                  # Artefactos de Poseidon
├── src/
│   └── dropineto/
│       ├── api/            # FastAPI routes
│       ├── agent/          # LangGraph, prompts, tools
│       ├── domain/         # Modelos, dinero, margen, impuestos
│       ├── integrations/
│       │   ├── dropi_mcp/  # Cliente, auth, schemas
│       │   └── llm/        # Proveedor LLM
│       ├── persistence/    # Repositorios, DB
│       ├── web/            # Templates/static
│       └── config.py
├── tests/
│   ├── unit/
│   ├── integration/
│   └── e2e/
├── scripts/                # Seed demo, probe MCP
├── .env.example
├── .gitignore
├── pyproject.toml
└── docker-compose.yml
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

### 14.2 Fases

1. **Fase 0 — Context Bootstrap:** usar `COMPACT.md`, `docs/context/hackathon.md`, `docs/context/dropi-mcp.md`.
2. **Fase 1a — Spec Writer:** generar `specs/US-001.spec.md` para el MVP read-only.
3. **Fase 1b — Goldfish Audit:** auditar la spec sin historial; corregir hasta `audited`/`approved`.
4. **Fase 2 — TDD:** ciclos rojo-verde-refactor; no borrar tests.
5. **Fase 3 — ODD Vertical Slice:** flujo completo: conectar → pedidos → margen → riesgo → respuesta.
6. **Fase 4 — Drift Control:** revisar desviaciones y cerrar.

### 14.3 Reglas

- La Fase 2 no arranca hasta que la spec esté `audited` o `approved`.
- Cada fase deja artefacto en `specs/`.
- No se acepta “done” sin evidencia de tests.
- El LLM no calcula dinero; el motor determinista sí.
- Documentar supuestos fiscales; no inventar reglas.

---

## 15. Guion de demo (3 minutos)

1. **Abrir:** “Este es DropiNeto VE. Conecto mi cuenta de Dropi una vez.”
2. **Preguntar:** “¿Cuánto gané realmente ayer?”
3. **Mostrar:** pedido que en bruto parece rentable, pero después de comisión + envío + 40% de probabilidad de devolución + IVA queda en pérdida.
4. **Preguntar:** “¿Qué pedidos me conviene despachar?”
5. **Mostrar:** flags de riesgo y pérdida esperada; recomendación de revisar/no despachar.
6. **Preguntar:** “¿Qué tengo que declarar este mes?”
7. **Mostrar:** calendario fiscal y borrador de cierre para el contador.
8. **Cerrar:** “DropiNeto no te dice cuánto vendiste; te dice cuánto te quedó.”

**Consejo:** tener el modo demo con fixtures listo. No depender del MCP en vivo para la demo principal.

---

## 16. Riesgos y mitigaciones

| Riesgo | Mitigación |
| --- | --- |
| El MCP falla o no hay cuenta VE el día de la demo. | `FixtureDropiGateway` + modo demo; probar el MCP antes. |
| OAuth complejo / poco tiempo. | Timebox; fallback a fixtures; no almacenar passwords. |
| Reglas fiscales incompletas o mal interpretadas. | Parametrizar, documentar supuestos, validar con contador, disclaimer. |
| Scope creep. | MVP read-only; crear orden y Odoo fuera. |
| LLM no determinista. | Cálculos en código; LLM solo orquesta/explica; tests de math. |
| Mezcla de monedas. | `currency` + `fx_rate` explícitos; tests. |
| PII / seguridad. | Minimizar datos, no loggear tokens, OAuth, permisos mínimos. |
| Tiempo de hackatón. | Vertical slice primero; UI simple; demo script ensayado. |

---

## 17. Preguntas abiertas

1. ¿Qué proveedor/modelo LLM usaremos? (OpenCode provider, Claude, OpenAI, DeepSeek…)
2. ¿Tenemos una cuenta Dropi VE real para probar el MCP?
3. ¿La entrega final es repo + video + demo en vivo? Confirmar en el live.
4. ¿Qué reglas fiscales exactas entran al MVP y con qué fuente? Validar con contador.
5. ¿UI con HTMX o React? ¿O Streamlit para velocidad?
6. ¿Deploy local Docker o URL pública?
7. ¿Incluimos creación de orden o solo lectura?
8. ¿Nombre final: DropiNeto VE o DropiPilot VE? (Decisión: DropiNeto VE.)

---

## 18. Enlaces

- Dropi VE: https://dropi.co/ve
- Dropi MCP: https://dropi.co/ve/mcp-claude
- Hackatón (Luma): https://luma.com/se21yfdf
- Live YouTube: https://www.youtube.com/watch?v=yo_3anKx2Bk
- GitHub del autor: https://github.com/MrErov
- Poseidon Agent: https://github.com/MrErov/poseidon-agent
- Keel Nav: https://github.com/MrErov/keel-nav
- ContaFis Odoo: https://github.com/MrErov/contafis-odoo
- ContaFis Assistant: https://github.com/MrErov/contafis-assistant

---

## 19. Prompt de arranque para la nueva sesión

Copiar y pegar en la sesión nueva abierta en esta carpeta:

```text
Estoy en la carpeta dropineto-ve. Lee COMPACT.md, AGENTS.md y docs/context/*.md.
Luego arranca Poseidon Agent en modo interactivo (`poseidon run -i`) y ejecuta la Fase 0 (context bootstrap).
Después propón la spec US-001 para el MVP read-only de DropiNeto VE, sin escribir código hasta que la spec esté auditada.
Usa TDD estricto, no borres tests y documenta los supuestos fiscales.
```

---

## 20. Definición de done del MVP

- [ ] Se conecta al MCP de Dropi (o usa el adaptador demo si no hay cuenta).
- [ ] Lista pedidos y calcula margen neto por pedido con desglose.
- [ ] Responde preguntas en lenguaje natural citando los datos usados.
- [ ] Alerta riesgo de devolución usando huella del comprador.
- [ ] Muestra calendario fiscal VE y borrador de cierre mensual.
- [ ] Todo cálculo crítico tiene tests.
- [ ] Demo reproducible con `docker compose up` o `uv run`.
- [ ] README con arquitectura, supuestos y limitaciones.
- [ ] Disclaimer fiscal visible.
