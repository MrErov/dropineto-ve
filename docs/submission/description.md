# Descripción de la solución — DropiNeto VE

> Texto para el campo **Descripción** de la plataforma (máximo 2.500 caracteres).
> Versión 2 (12 dic 2026): abre con el impacto en entregas, no con el margen, para
> alinearse con el criterio del 35% de la rúbrica oficial.
>
> Longitud: 1.978 caracteres.

DropiNeto VE es un copiloto de despacho para dropshippers venezolanos: usa Claude y el MCP oficial de Dropi para decidir qué pedidos despachar, cuáles revisar y cuáles no despachar, con el margen neto real y el riesgo de devolución de cada pedido.

El problema: el vendedor calcula márgenes en Excel y WhatsApp, sin comisión, envío, devolución esperada ni impuestos. Un pedido que parece rentable puede perder dinero, y el error más caro es despachar un pedido que no se va a entregar. En la demo, PED-1042 factura USD 60 y su margen neto es -USD 2,60; sin el análisis, se despacha y se subsidia la pérdida.

Cómo funciona: Claude consulta pedidos, envíos, catálogo y huella del comprador por el MCP; un motor Python determinista calcula el margen con Decimal, la pérdida esperada por devolución y la clasificación. El semáforo es: despachar, revisar o no despachar. El dashboard muestra el desglose por pedido, el escenario de pérdida evitable y un borrador de cierre fiscal (IVA, ISLR y municipal) para revisar con el contador.

Impacto en entregas: con 100 pedidos y la distribución de la demo (50% entrega ≥85%, 25% entre 50-69%, 25% <50%), despachar todo entrega ~64. Con el semáforo, los de alto riesgo se retienen hasta confirmar o pagar anticipado; los medios se confirman antes de despachar. Con supuestos declarados (confirmación 50%→70%, prepago 30%→70%), el esperado es ~79 entregados: +15 pp. Es una estimación, no una promesa.

Qué funciona hoy: motor 0.3.0 con 74 pruebas, MCP conectado y probado (21 estados y 30 categorías), dashboard HTML sin PII, CLI y registro de auditoría con hashes SHA-256. Qué es simulado: los 4 pedidos de la demo y la huella del comprador, porque la cuenta no tiene historial; el flujo real es idéntico cuando haya pedidos.

Por qué es distinto: Claude conversa y explica, pero no inventa cifras; cada número sale del motor y se puede reproducir. DropiNeto no te dice cuánto vendiste: te dice cuánto te quedó y si conviene despacharlo.
