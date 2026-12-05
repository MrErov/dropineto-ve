# Notas de integración — Dropi MCP

> Fuente: https://dropi.co/ve/mcp-claude y live de lanzamiento del 2026-12-04.
> Los nombres exactos de tools, schemas y permisos deben verificarse contra el servidor MCP.

## Reglas de la hackatón

- **Claude es la única IA permitida.** Es la única integrada con el MCP de Dropi.
- **Solo se permite el MCP de Dropi.** No la API directa de Dropi ni otras APIs de datos.
- **No hay base de datos de prueba.** Se trabaja con la cuenta real.
- **No crear pedidos de prueba.** Un pedido creado por la IA es real y se despacha; requiere aprobación humana.
- **No mostrar PII de compradores** en la demo, los logs ni el repo.

## Datos del servidor

- **URL:** `https://mcp.dropi.co/mcp`
- **Auth:** OAuth en `https://oauth.dropi.co`
- **País:** se elige al iniciar sesión; una sesión abierta por cuenta.
- **Contraseña:** solo se ingresa en `oauth.dropi.co`. Ningún MCP/app debe pedirla en otro dominio.
- **Cobertura:** Argentina, Chile, Colombia, Costa Rica, Ecuador, Guatemala, México, Panamá, Perú, Paraguay, Venezuela.
- **Costo:** gratis. Dropi nunca cobra por usar el MCP.

## Cómo conectar

### Claude Desktop (recomendado para la demo)

1. Abre **Configuración → Conectores**.
2. Elige **Agregar conector personalizado**.
3. Nombre: `dropi-mcp`. URL: `https://mcp.dropi.co/mcp`. Deja la autenticación por defecto.
4. Pulsa **Conectar**, elige el país de tu cuenta y confirma el dominio `oauth.dropi.co`.
5. Ingresa correo y contraseña de Dropi (y 2FA si aplica).
6. Revisa los permisos y autoriza. Luego abre un chat nuevo y pregunta.

### Claude Code (alternativa técnica)

```powershell
claude mcp add --transport http dropi-mcp https://mcp.dropi.co/mcp
claude mcp list
```

Dentro de Claude Code, usa `/mcp` para completar el OAuth. La ventaja es que el flujo queda versionado y es reproducible; la desventaja es que la demo es de terminal, no de Artifact.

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

> En el live se confirmó que el MCP permite crear y consultar órdenes, consultar estados, cotizar envíos, ver categorías más vendidas y revisar la confiabilidad de un comprador. No permite ver la wallet, mover dinero ni cambiar la contraseña.

## Reglas de seguridad

- No pedir ni almacenar la contraseña de Dropi.
- Usar OAuth y guardar tokens de forma segura (los gestiona Claude Desktop).
- Permisos mínimos; empezar read-only.
- No crear órdenes sin confirmación humana explícita.
- No loggear tokens ni PII innecesaria.
- Respetar rate limits y timeouts.
- Manejar errores de auth/permisos con mensajes claros.
- La conexión se puede revocar desde Dropi en cualquier momento.

## Estrategia técnica

```text
Claude Desktop / Claude Project
  ├── Instrucciones DropiNeto
  ├── MCP Dropi (real, OAuth)
  └── Artifact / dashboard
        ▲
        │ JSON normalizado / HTML
  Motor Python determinista
  ├── dataset real exportado
  └── dataset de simulación etiquetado (tests y video)
```

- **Claude Desktop** es el cliente MCP; no construimos un cliente MCP propio.
- **El motor Python** recibe datos normalizados y calcula margen, riesgo e impuestos.
- **Dataset de simulación:** misma forma que el MCP, claramente etiquetado. Se usa para tests y, si no hay cuenta real, para el video (declarándolo).
- Normalizar respuestas del MCP a modelos Pydantic del dominio.
- Guardar `raw_payload` para auditoría, con minimización de PII.
- Reintentos con backoff solo para errores transitorios; no reintentar errores de permisos.
- Timeouts explícitos y errores tipados.

## Preguntas a resolver en Fase 1a

1. ¿Qué tools exactas expone el servidor y qué schemas devuelve?
2. ¿Cómo se ve el flujo OAuth en Claude Desktop para una cuenta VE?
3. ¿Qué scopes/permisos expone?
4. ¿Hay límites de rate?
5. ¿Se puede usar una cuenta demo/sandbox? (La hackatón dice que no hay base de datos de prueba).
6. ¿Cómo se maneja la selección de país?
7. ¿Qué pasa si el token expira durante una conversación?
8. ¿Cómo se exporta la data del MCP a JSON para el motor Python sin incluir PII?

## Enlaces

- Página oficial: https://dropi.co/ve/mcp-claude
- Guía del MCP: https://dropi.co/ve/blog/mcp-de-dropi-guia-oficial
- Video tutorial: https://www.youtube.com/watch?v=RZohEzS9W5I
