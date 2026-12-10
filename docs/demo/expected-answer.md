# Respuesta esperada del demo (QA)

Estos son los valores que devuelve el motor para `examples/demo-orders.json`. Se usan para verificar que Claude no inventó números y para ensayar el video.

## Portafolio

| Concepto | Valor |
| --- | --- |
| Ventas | USD 420,00 |
| Margen neto | USD 124,70 |
| Pérdida evitable estimada | USD 2,45 |
| Margen ponderado | 29,7% |
| Pedidos | 4 |
| En riesgo | 2 (1 en pérdida, 1 por revisar) |
| Motor | 0.2.0 |

## Pedidos

| Pedido | Ingreso | Costos | Pérdida dev. | Impuestos | Margen neto | Margen | Entrega | Evitable* | Decisión |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| PED-1042 | 60,00 | 53,00 | 5,60 | 4,00 | **-2,60** | -4,3% | 30% | 0,80 | **No despachar** |
| PED-1043 | 90,00 | 49,00 | 0,50 | 3,00 | **37,50** | 41,7% | 90% | 0,25 | **Despachar** |
| PED-1044 | 120,00 | 77,00 | 3,00 | 4,00 | **36,00** | 30,0% | 50% | 0,60 | **Revisar** |
| PED-1045 | 150,00 | 90,00 | 1,20 | 5,00 | **53,80** | 35,9% | 85% | 0,80 | **Despachar** |

\* Escenario con +10 puntos de probabilidad de entrega y tope 95%. No es un ahorro garantizado ni cambia la decisión actual.

## Cierre fiscal (borrador)

| Obligación | Monto | Vence |
| --- | ---: | --- |
| IVA 16% incluido | USD 57,93 | 15/01/2027 |
| Municipal 0,5% | USD 2,10 | 10/01/2027 |
| ISLR 34% sobre margen | USD 42,40 | 31/03/2027 |
| **Total** | **USD 102,43** | — |

## Frase que debe decir Claude

> “PED-1042 parece rentable por ingresos, pero con 30% de probabilidad de entrega la pérdida esperada por devolución es USD 5,60 y el margen neto queda en USD -2,60. No conviene despacharlo. PED-1044 tiene margen positivo pero entrega media: revísalo. PED-1043 y PED-1045 cumplen margen y entrega: despáchalos. El escenario de pérdida evitable es una estimación, no un ahorro garantizado.”

## Verificación

```powershell
uv run dropineto margin --input examples/demo-orders.json
uv run dropineto demo
```
