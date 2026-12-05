# Notas de integración — Dropi MCP

> Fuente: https://dropi.co/ve/mcp-claude (consultado 2026-12-04).
> Los nombres exactos de tools, schemas y permisos deben verificarse contra el servidor MCP.

## Datos del servidor

- **URL:** `https://mcp.dropi.co/mcp`
- **Auth:** OAuth en `https://oauth.dropi.co`
- **País:** se elige al iniciar sesión; una sesión abierta por cuenta.
- **Contraseña:** solo se ingresa en `oauth.dropi.co`. Ningún MCP/app debe pedirla en otro dominio.
- **Cobertura:** Argentina, Chile, Colombia, Costa Rica, Ecuador, Guatemala, México, Panamá, Perú, Paraguay, Venezuela.

## Herramientas publicadas

### Pedidos

- Crear orden.
- Listar órdenes.
- Detalle de orden.
- Estados de orden.

### Envíos

- Cotizar envío.
- Transportadoras.
- Departamentos y ciudades.

### Catálogo

- Buscar productos.
- Listar categorías.

### Huella del comprador

- Perfil de huella digital / probabilidad de entrega.

## Reglas de seguridad

- No pedir ni almacenar la contraseña de Dropi.
- Usar OAuth y guardar tokens cifrados/seguros.
- Permisos mínimos; empezar read-only.
- No crear órdenes sin confirmación humana explícita.
- No loggear tokens ni PII innecesaria.
- Respetar rate limits y timeouts.
- Manejar errores de auth/permisos con mensajes claros.

## Estrategia técnica

```text
UI/chat → Agent (LangGraph) → Tools → DropiGateway
                                      ├── McpDropiGateway (real)
                                      └── FixtureDropiGateway (demo/tests)
```

- `DropiGateway` es una interfaz estable del dominio.
- `McpDropiGateway` implementa la llamada real (MCP SDK o HTTP/SSE).
- `FixtureDropiGateway` permite demo y tests sin cuenta.
- Normalizar respuestas del MCP a modelos Pydantic del dominio.
- Guardar `raw_payload` para auditoría, con minimización de PII.
- Reintentos con backoff para errores transitorios.
- Timeouts explícitos y errores tipados.

## Preguntas a resolver en Fase 1a

1. ¿El MCP usa Streamable HTTP, SSE o stdio? ¿Qué SDK conviene?
2. ¿Cómo se completa el flujo OAuth desde una app web propia?
3. ¿Qué scopes/permisos expone?
4. ¿Qué campos exactos devuelve cada tool?
5. ¿Hay límites de rate?
6. ¿Se puede usar una cuenta demo/sandbox?
7. ¿Cómo se maneja la selección de país?
8. ¿Qué pasa si el token expira durante una conversación?

## Enlaces

- Página oficial: https://dropi.co/ve/mcp-claude
- Guía del MCP: https://dropi.co/ve/blog/mcp-de-dropi-guia-oficial
- Video tutorial: https://www.youtube.com/watch?v=RZohEzS9W5I
