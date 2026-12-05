# Ejemplo — Cierre mensual

## Prompt para Claude

> ¿Qué tengo que declarar este mes? Prepara un borrador de cierre para mi contador, con ventas, costos, IVA, ISLR y municipal. Marca los supuestos y no lo presentes como una declaración oficial.

## Qué debe hacer Claude

1. Consultar el período (mes actual o el que indique el usuario).
2. Agrupar ventas, costos, comisión, envíos y devoluciones.
3. Calcular IVA, ISLR y municipal con las tasas configuradas.
4. Mostrar el calendario de obligaciones y fechas.
5. Generar un borrador para el contador, con supuestos y fuentes.
6. Aclarar que no es una declaración oficial.

## Formato esperado

```text
**Resultado:** Borrador de cierre de noviembre 2026. Ventas brutas USD 8.420; margen neto estimado USD 612 (7,3%).
**Obligaciones:**
| Obligación | Base | Tasa | Estimado | Vence |
|---|---:|---:|---:|---|
| IVA | 8.420 | 8% | 673,60 | 15/12/2026 |
| ISLR | 612 | estimado | 61,20 | 31/12/2026 |
| Municipal | 8.420 | 0,5% | 42,10 | 20/12/2026 |

**Supuestos:** IVA 8% trasladado; ISLR 10% estimado sobre margen; municipal 0,5%; no incluye retenciones.
**Para el contador:** revisar base de IVA, retenciones y municipalidad.
**Aviso:** esto es un borrador, no una declaración oficial.
```

## Consejo para la demo

En el video de 60 segundos, mostrar solo la tabla de obligaciones y el aviso. El detalle completo va en el README y en el Artifact.
