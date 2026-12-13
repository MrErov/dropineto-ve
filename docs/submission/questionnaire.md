# Cuestionario de entrega — DropiNeto VE

> 5 preguntas, una por criterio. Máximo 800 caracteres por respuesta.
> Copiar el texto exacto de cada sección en la plataforma de Dropi.
>
> **Versión 2 (12 dic 2026):** la respuesta #1 se reescribió para el criterio del 35%
> con partida vs. esperada y supuestos declarados. La descripción para la plataforma
> está en [`description.md`](description.md).

## 1. Impacto en pedidos realmente entregados (35%)

Partida: con 100 pedidos y la distribución de la demo (50% entrega ≥85%, 25% entre 50-69%, 25% <50%), despachar todo entrega ~64. Con DropiNeto, los de alto riesgo no se despachan: se les ofrece confirmar o pagar anticipado; los medios se confirman antes de despachar. Supuestos declarados: si confirman, la entrega sube de 50% a 70%; si pagan anticipado, de 30% a 70%. Esperado: 50×0.875 + 25×0.70 + 25×0.70 ≈ 79 entregados, +15 pp. Es una estimación, no una promesa. El motor calcula el margen y la pérdida evitable de cada pedido.

**Qué funciona:** motor de margen neto, clasificación despachar/revisar/no despachar, dashboard con desglose por pedido.
**Qué es simulado:** los datos de pedidos y la huella del comprador (la cuenta de Dropi no tiene historial).

## 2. Problema operativo real (20%)

El dropshipper venezolano calcula márgenes en Excel y WhatsApp, sin incluir devoluciones ni obligaciones fiscales. No sabe cuánto le queda realmente después de comisión, envío, pérdida esperada por devolución e impuestos. DropiNeto le da una respuesta auditable en lenguaje natural y un borrador de cierre para su contador, sin otro panel que aprender. Se usa desde Claude Desktop, donde el vendedor ya trabaja.

**Qué funciona:** cálculo determinista con Decimal, desglose por pedido, dashboard HTML, CLI.
**Qué es simulado:** los pedidos y la huella del comprador; la conexión con el MCP es real y está probada (devuelve 21 estados y 30 categorías).

## 3. Innovación y creatividad (20%)

La idea es simple: un semáforo que decide si un pedido se despacha, se revisa o no se despacha, cruzando margen neto real, devoluciones, impuestos y probabilidad de entrega. Claude conversa y explica; un motor determinista calcula cada cifra con Decimal y 74 pruebas, sin alucinaciones financieras. La huella del comprador entra en la decisión y en la pérdida esperada. El dashboard muestra el pedido trampa y un escenario de pérdida evitable separado del margen actual.

**Qué funciona:** motor determinista, suite de pruebas, dashboard con semáforo de despacho.
**Qué es simulado:** la huella del comprador (dataset de demo).

## 4. Uso efectivo de la IA y el MCP (15%)

Claude consulta pedidos, envíos, catálogo y huella del comprador a través del MCP oficial de Dropi. El motor Python cruza esos datos con comisiones, riesgo e impuestos. La demo muestra el tool calling real del MCP (list_orders, list_statuses, list_categories, list_products) y el desglose del margen, no solo un chat. El MCP está conectado y probado: devuelve 21 estados de órdenes y 30 categorías de productos.

**Qué funciona:** MCP conectado, herramientas verificadas, motor determinista.
**Qué es simulado:** los datos de pedidos (cuenta sin historial).

## 5. Viabilidad, claridad y demostración (10%)

MVP read-only, sin escritura ni pagos. Repo con 74 pruebas en verde, instrucciones de Claude, plantilla de dashboard y video de 60 s. El motor Python se reproduce con `uv run`; el dashboard HTML funciona offline, sin assets externos. Cada ejecución deja un registro JSONL append-only con inputs saneados, supuestos, versión de motor y hashes SHA-256 verificables: cualquier cifra se puede reproducir y auditar.

**Qué funciona:** motor, auditoría verificable, tests, dashboard, CLI, documentación.
**Qué es simulado:** datos de pedidos y huella del comprador.

**Declaración de simulación:** La demo usa un dataset simulado porque la cuenta de Dropi no tiene historial de órdenes. El MCP está conectado y probado (devuelve estados y categorías reales). Cuando la cuenta tenga actividad, el flujo es idéntico con datos reales.

## Declaración de simulación

- [ ] La demo usa datos reales de una cuenta Dropi VE.
- [x] La demo usa datos simulados y se declara en el video y aquí.
- [ ] La demo mezcla datos reales con un caso simulado para ilustrar una devolución.

> Dataset: 4 pedidos simulados (`examples/demo-orders.json`), sin PII. El flujo real consulta el MCP oficial de Dropi.

## Checklist final

- [x] Cada respuesta ≤ 800 caracteres (410–529).
- [x] Sin PII.
- [x] Sin afirmar que la solución declara impuestos oficialmente.
- [x] Tipo de solución: Python u otro código.
- [x] Enlace público o archivos adjuntos.
- [x] Video ≤ 60 s (54 s), MP4, 1080p, 2,07 MB.
