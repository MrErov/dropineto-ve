# Respuesta esperada del demo (QA)

Estos son los valores que devuelve el motor para `examples/demo-orders.json`. Se usan para verificar que Claude no inventó números y para ensayar el video.

## Portafolio

| Concepto | Valor |
| --- | --- |
| Ventas | USD 420,00 |
| Margen neto | USD 71,00 |
| Margen ponderado | 16,9% |
| Pedidos | 4 |
| En riesgo | 1 |

## Pedidos

| Pedido | Ingreso | Costos | Pérdida dev. | Impuestos | Margen neto | Margen | Entrega | Decisión |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| PED-1042 | 120,00 | 77,00 | 53,25 | 4,00 | **-14,25** | -11,9% | 25% | **No despachar** |
| PED-1043 | 90,00 | 49,00 | 4,50 | 3,00 | **33,50** | 37,2% | 90% | **Despachar** |
| PED-1044 | 60,00 | 38,00 | 10,80 | 2,00 | **9,20** | 15,3% | 70% | **Revisar** |
| PED-1045 | 150,00 | 90,00 | 12,45 | 5,00 | **42,55** | 28,4% | 85% | **Despachar** |

## Cierre fiscal (borrador)

| Obligación | Monto | Vence |
| --- | ---: | --- |
| IVA 16% incluido | USD 57,93 | 15/01/2027 |
| Municipal 0,5% | USD 2,10 | 10/01/2027 |
| ISLR 34% sobre margen | USD 24,14 | 31/03/2027 |
| **Total** | **USD 84,17** | — |

## Frase que debe decir Claude

> “PED-1042 parece rentable por ingresos, pero con 25% de probabilidad de entrega la pérdida esperada por devolución es USD 53,25 y el margen neto queda en USD -14,25. No conviene despacharlo. PED-1044 tiene margen positivo pero fino: revísalo. PED-1043 y PED-1045 cumplen margen y entrega: despáchalos.”

## Verificación

```powershell
uv run dropineto margin --input examples/demo-orders.json
uv run dropineto demo
```
