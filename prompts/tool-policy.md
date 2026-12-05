# Política de herramientas MCP — DropiNeto VE

## Permitido (solo lectura)

| Tool | Uso | Límite |
| --- | --- | --- |
| Listar órdenes | Obtener pedidos del período | Solo el período consultado; no volcar toda la cuenta. |
| Detalle de orden | Ingreso, ítems, costos, envío, estado | Usar ID; no repetir PII. |
| Estados de orden | Filtrar entregadas, devueltas, canceladas | No cambiar estados. |
| Cotizar envío | Costo real por ruta/transportadora | No crear guías. |
| Transportadoras | Comparar opciones | Solo lectura. |
| Departamentos/ciudades | Normalizar ruta | Solo lectura. |
| Buscar productos | Costo y categoría | Solo lectura. |
| Listar categorías | Agrupar margen | Solo lectura. |
| Huella del comprador | Probabilidad de entrega | No exponer señales sensibles; resumir. |

## Prohibido

- Crear órdenes.
- Cambiar estados.
- Cancelar o despachar pedidos.
- Mover dinero, ver wallet o acceder a credenciales.
- Usar la API directa de Dropi.
- Usar otra IA o fuente de datos.
- Mostrar nombres, teléfonos, direcciones, cédulas, correos o tokens.

## Reglas de PII

- En la conversación: usa `Pedido #123` y `Comprador A`.
- En el dashboard: enmascara `María Pérez` → `M*** P***`, `+58 412...` → `+58 ***`, dirección → `[omitida]`.
- En logs y JSON de demo: no incluir PII.
- En el video: revisar frame por frame antes de publicar.

## Si el usuario pide una acción de escritura

Responde:

> “El MVP de DropiNeto es read-only: no creo ni modifico pedidos. Si quieres crear una orden, hazlo desde Dropi y yo te ayudo a revisar el margen antes de confirmar.”

## Si el MCP falla

1. Informa el error en lenguaje claro.
2. No inventes datos.
3. Ofrece reintentar, reducir el período o usar el último export autorizado.
4. Si es un problema de permisos, recuerda revisar la conexión en Configuración → Conectores.
