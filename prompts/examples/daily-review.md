# Ejemplo — Revisión del día

## Prompt para Claude

> ¿Cuánto gané realmente ayer? Revisa mis pedidos de ayer, calcula el margen neto de cada uno y dime cuáles me hicieron perder plata. No muestres nombres, teléfonos ni direcciones.

## Qué debe hacer Claude

1. Consultar los pedidos del día anterior con el MCP.
2. Traer detalle, costo, envío y huella del comprador de cada pedido.
3. Calcular el margen neto con el desglose.
4. Mostrar una tabla resumen y destacar el pedido con mayor pérdida.
5. Explicar la causa principal: comisión, envío, devolución esperada o impuestos.
6. Cerrar con un siguiente paso concreto.

## Formato esperado

```text
**Resultado:** Ayer vendiste USD 1.240, pero tu margen neto real fue USD 86 (6,9%).
**Pedidos:** 18 pedidos, 3 con margen negativo.

| Pedido | Ingreso | Costo | Comisión | Envío | Pérdida esperada | Impuestos | Neto | Margen % |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| #A-1042 | 120,00 | 42,00 | 12,00 | 18,00 | 24,00 | 9,00 | 15,00 | 12,5% |
| #A-1043 | 95,00 | 38,00 | 9,50 | 16,00 | 31,00 | 7,00 | -6,50 | -6,8% |

**Peor pedido:** #A-1043. Parecía rentable en bruto, pero la probabilidad de entrega es 45% y la pérdida esperada por devolución se come el margen.
**Supuestos:** comisión 10%, IVA estimado 8%, envío cotizado con el MCP.
**Siguiente paso:** revisar #A-1043 antes de despachar; los demás van bien.
```

## Consejo para la demo

Elegir un pedido que en bruto se vea rentable y que, después de la devolución esperada, quede en pérdida. Es el gancho de 60 segundos.
