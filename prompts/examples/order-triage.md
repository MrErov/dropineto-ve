# Ejemplo — Triaje de pedidos

## Prompt para Claude

> ¿Qué pedidos me conviene despachar hoy? Revisa los pedidos pendientes, calcula margen neto y riesgo de devolución, y clasifícalos en despachar, revisar o no despachar. Sin datos personales.

## Qué debe hacer Claude

1. Listar pedidos pendientes de despacho.
2. Calcular margen neto y probabilidad de entrega.
3. Leer `decision` y `decision_reasons` del motor y traducirlos a la etiqueta de despacho.
4. Mostrar solo los pedidos relevantes: los de mayor margen y los de mayor riesgo.
5. Explicar la razón de cada decisión en una línea.

## Formato esperado

```text
**Resultado:** 12 pedidos pendientes. 8 se pueden despachar, 3 necesitan revisión y 1 no debería despacharse.

| Pedido | Neto | Margen % | Entrega | Decisión | Razón |
|---|---:|---:|---:|---|---|
| #A-1051 | 22,00 | 18,3% | 92% | DESPACHAR | Margen y riesgo aceptables. |
| #A-1052 | 4,00 | 4,2% | 88% | REVISAR | Margen muy fino. |
| #A-1053 | 11,00 | 11,6% | 45% | REVISAR | Riesgo alto de devolución. |
| #A-1054 | -3,50 | -3,9% | 70% | NO DESPACHAR | Pierde dinero. |

**Supuestos:** comisión 10%, IVA estimado 8%, envío cotizado con el MCP.
**Siguiente paso:** despachar los 8 verdes; revisar los 3 amarillos; cancelar o renegociar el rojo.
```

## Consejo para la demo

Mostrar un pedido con 40–45% de probabilidad de entrega y margen bruto positivo. Es el caso que justifica el uso de la huella del comprador.
