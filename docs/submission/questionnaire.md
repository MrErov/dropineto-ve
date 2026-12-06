# Cuestionario de entrega — borrador

> 5 preguntas, una por criterio. Máximo 800 caracteres por respuesta.
> Ajustar al texto exacto de la plataforma antes de enviar.

## 1. Impacto en pedidos realmente entregados (35%)

DropiNeto detecta pedidos que parecen rentables pero pierden dinero al descontar comisión, envío, devolución esperada e impuestos. Al cruzar la huella del comprador con el margen neto, el vendedor prioriza pedidos con alta probabilidad de entrega y margen positivo, y deja de subsidiar devoluciones. En la demo, un pedido con 25% de probabilidad de entrega pasa de margen bruto positivo a pérdida neta; la recomendación es no despacharlo. Eso mejora la efectividad de las órdenes realmente entregadas.

## 2. Problema operativo real (20%)

El dropshipper venezolano calcula márgenes en Excel y WhatsApp, sin incluir devoluciones ni obligaciones fiscales. Ve facturación, no utilidad. DropiNeto le da una respuesta auditable en lenguaje natural y un borrador de cierre para su contador, sin otro panel. El motor determinista valida cada número para que la respuesta no sea una alucinación.

## 3. Innovación y creatividad (20%)

Combina el MCP oficial de Dropi con un motor determinista de margen y reglas fiscales venezolanas. Claude conversa y consulta; el motor valida y genera el dashboard. Esa separación evita alucinaciones financieras y hace la respuesta reproducible. El foco no es la complejidad técnica: es convertir una pregunta diaria en una decisión de despacho con impacto en entregas.

## 4. Uso efectivo de la IA y el MCP (15%)

Claude consulta pedidos, envíos, catálogo y huella del comprador a través del MCP oficial. Luego cruza esos datos con comisión, riesgo e impuestos usando el motor Python. La demo muestra el tool calling, el desglose y la decisión, no solo un chat. Todo es read-only: no crea órdenes, no mueve dinero y no accede a la wallet.

## 5. Viabilidad, claridad y demostración (10%)

MVP read-only, sin escritura ni pagos. Repo con instrucciones de Claude, motor Python con 28 tests, cierre fiscal configurable, dashboard HTML y video de 60 s. La demo usa datos simulados declarados para proteger PII; el flujo real consulta el MCP oficial de Dropi. Se puede replicar conectando el MCP en Claude y ejecutando el motor. Limitación: las tasas fiscales son estimaciones configurables y requieren revisión del contador.

## Declaración de simulación

> Completar antes de enviar:

- [ ] La demo usa datos reales de una cuenta Dropi VE.
- [x] La demo usa datos simulados y se declara en el video y aquí.
- [ ] La demo mezcla datos reales con un caso simulado para ilustrar una devolución.

> Dataset: 4 pedidos simulados (`examples/demo-orders.json`), sin PII. El flujo real consulta el MCP oficial de Dropi.

## Checklist final

- [ ] Cada respuesta ≤ 800 caracteres.
- [ ] Sin PII.
- [ ] Sin afirmar que la solución declara impuestos oficialmente.
- [ ] Tipo de solución: Artifact / flujo / código / prompt.
- [ ] Enlace público o archivos adjuntos.
- [ ] Video ≤ 60 s, MP4/MOV, ≤ 200 MB.
