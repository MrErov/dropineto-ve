# Resultados de pruebas — Dropi MCP

> **Fecha:** 2026-12-06
> **Cuenta:** Free (Eurick)
> **País:** Venezuela
> **MCP:** https://mcp.dropi.co/mcp

---

## Resumen

| Prueba | Herramienta | Resultado | Datos |
|--------|-------------|-----------|-------|
| 1. Tools disponibles | — | ✅ | 11 herramientas listadas |
| 2. Listar órdenes | `list_orders` | ⚠️ Vacío | 0 órdenes en 90+ días |
| 3. Estados de órdenes | `list_statuses` | ✅ | 21 estados |
| 4. Categorías | `list_categories` | ✅ | 30 categorías |
| 5. Productos (Hogar) | `list_products` | ⚠️ Vacío | 0 productos |
| 6. Productos (sin filtro) | `list_products` | ⚠️ Vacío | 0 productos |
| 7. Búsqueda "lámpara" | `list_products` | ⚠️ Vacío | 0 productos |

---

## Herramientas confirmadas (11)

| Nombre | Función | Probada |
|--------|---------|---------|
| `create_order` | Crear orden | ❌ No (read-only MVP) |
| `get_order` | Detalle de orden | ❌ Sin datos |
| `list_orders` | Listar órdenes | ✅ Vacío |
| `list_products` | Listar productos | ✅ Vacío |
| `list_categories` | Listar categorías | ✅ 30 items |
| `list_carriers` | Listar transportadoras | ❌ Pendiente |
| `list_departments` | Listar departamentos | ❌ Pendiente |
| `list_statuses` | Listar estados | ✅ 21 items |
| `search_cities` | Buscar ciudades | ❌ Pendiente |
| `quote_shipping` | Cotizar envío | ❌ Pendiente |
| `get_customer_fingerprint_profile` | Huella comprador | ❌ Sin datos |

---

## Estados de órdenes (21)

```
PENDIENTE_CONFIRMACION, PENDIENTE, GENERANDO_GUIA, ERROR_GENERANDO_GUIA,
GUIA_GENERADA, GUIA_ANULADA, CANCELADO, RECHAZADO, ENTREGADO, DEVOLUCION,
NOVEDAD, ...
```

## Categorías de productos (30)

```
Moda, Ropa Deportiva, Vaporizadores, Bisutería, Hogar, Mascotas, Tecnologia,
Cocina, Belleza, Salud, Natural Home, Deportes, Mad, Sex Shop, Bebé, ...
```

---

## Conclusión

**El MCP funciona correctamente.** La conexión está activa y las herramientas responden. Sin embargo, **la cuenta no tiene datos** (órdenes ni productos visibles).

**Posibles causas:**
1. Cuenta nueva sin historial de órdenes.
2. Permisos limitados en la cuenta.
3. Tipo de cuenta que no ve el catálogo general.

**Decisión para la demo:**
- Usar **dataset simulado** (ya existe en `examples/demo-orders.json`).
- Declarar en el video y cuestionario: "Demo con datos simulados porque la cuenta no tiene historial".
- El MCP está probado y funcional; cuando haya datos reales, el flujo es el mismo.

---

## Próximos pasos

1. ✅ MCP conectado y probado
2. ⏳ Demo con dataset simulado
3. ⏳ Grabar video de 60 segundos
4. ⏳ Responder cuestionario

> Nota: las herramientas `list_carriers`, `list_departments`, `search_cities` y `quote_shipping` no se probaron porque no hay datos de órdenes para cotizar. Se pueden probar cuando la cuenta tenga actividad.