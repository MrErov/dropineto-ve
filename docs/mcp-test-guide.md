# Guía de pruebas — Dropi MCP + DropiNeto

> Ejecutar en Claude Desktop con el MCP de Dropi ya conectado.
> Cuenta free: haz estas pruebas en una sola sesión para ahorrar mensajes.

---

## Prueba 1: Listar herramientas disponibles

**Prompt:**
```
¿Qué herramientas tienes disponibles del MCP de Dropi? Lista solo los nombres y una descripción corta de cada una.
```

**Qué verificar:**
- Aparecen las tools de pedidos, envíos, catálogo y huella.
- Anota los nombres exactos para usarlos después.

---

## Prueba 2: Listar órdenes (read-only)

**Prompt:**
```
Lista mis últimas 5 órdenes de Dropi. Solo muestra: ID, estado, fecha, total y moneda. No muestres nombres, teléfonos ni direcciones de compradores.
```

**Qué verificar:**
- Devuelve órdenes reales de tu cuenta.
- Los campos disponibles (¿tiene costo del producto? ¿comisión? ¿envío?).
- Si no hay órdenes, anótalo para usar el dataset simulado.

---

## Prueba 3: Detalle de una orden

**Prompt:**
```
Dame el detalle de la orden [ID_DE_LA_ORDEN]. Quiero ver: productos, cantidades, precios, costos, comisión, envío y estado. Enmascara cualquier dato personal del comprador.
```

**Qué verificar:**
- Qué campos monetarios están disponibles.
- Si incluye `unit_cost` (costo del producto) o solo `unit_price`.
- Si la comisión de Dropi aparece explícita o hay que calcularla.

---

## Prueba 4: Huella del comprador

**Prompt:**
```
Consulta la huella digital del comprador de la orden [ID_DE_LA_ORDEN]. Solo dime: clasificación, porcentaje de entregas efectivas y período evaluado. No repitas el teléfono ni el nombre.
```

**Qué verificar:**
- Devuelve `delivery_probability` o tasa de efectividad.
- Clasificación del comprador.
- Período de los últimos 12 meses.

---

## Prueba 5: Cotización de envío

**Prompt:**
```
Cotiza el envío de un paquete de 1kg desde [ciudad origen] hasta [ciudad destino] en Venezuela. Muéstrame las transportadoras disponibles con precio y tiempo estimado.
```

**Qué verificar:**
- Transportadoras disponibles para la ruta.
- Precios y tiempos estimados.
- Formato de la respuesta (para normalizar).

---

## Prueba 6: Buscar productos

**Prompt:**
```
Busca productos de la categoría [categoría] en el catálogo de Dropi. Muéstrame: nombre, precio de proveedor, precio sugerido y stock disponible.
```

**Qué verificar:**
- Campos `supplier_price` y `suggested_price`.
- Stock disponible.
- Categorías disponibles.

---

## Prueba 7: Flujo DropiNeto completo

**Prompt:**
```
Activa las instrucciones de DropiNeto VE. Quiero saber: ¿cuánto gané realmente con mis últimas 5 órdenes? Usa el MCP para leer los datos, normaliza los campos y calcula el margen neto por pedido con desglose.
```

**Qué verificar:**
- Claude sigue el flujo: MCP → normaliza → motor → respuesta.
- Muestra desglose por pedido.
- Clasifica en despachar/revisar/no despachar.
- No inventa datos.

---

## Registro de resultados

| Prueba | Fecha | Resultado | Notas |
|--------|-------|-----------|-------|
| 1. Tools | | ⬜ | |
| 2. Órdenes | | ⬜ | |
| 3. Detalle | | ⬜ | |
| 4. Huella | | ⬜ | |
| 5. Envío | | ⬜ | |
| 6. Productos | | ⬜ | |
| 7. DropiNeto | | ⬜ | |

> Copia las respuestas JSON (sin PII) en `tests/fixtures/mcp-responses/` para usarlas como fixtures del motor.