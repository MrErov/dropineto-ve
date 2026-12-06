# Conexión de Claude con el MCP de Dropi

## Estado verificado (2026-12-06)

- Claude.ai carga con VPN (Miami) y la sesión existente es **Plan Free**.
- El Plan Free permite **conectores personalizados**.
- El conector `Dropi MCP` ya está creado en Claude con la URL `https://mcp.dropi.co/mcp`.
- Claude detectó OAuth automáticamente (DCR) y redirige a `https://mcp.dropi.co/login/authorize`.
- Falta completar el login de Dropi con la cuenta real del usuario.

## Pasos

1. Activa la VPN (ExpressVPN → `usa-miami`). Sin VPN, Claude.ai redirige a “Aplicación no disponible en tu región”.
2. En Claude.ai: **Plugins → Agregar → Agregar conector personalizado**.
3. URL: `https://mcp.dropi.co/mcp`. Nombre: `Dropi MCP`.
4. Método de inicio de sesión: **OAuth** (detectado). Cliente OAuth: **Registro automático (DCR)**.
5. Pulsa **Agregar** y luego **Conectar**.
6. En `mcp.dropi.co`, selecciona **Venezuela**, acepta el aviso de seguridad e inicia sesión con la cuenta real de Dropi.
7. Autoriza el acceso. Claude vuelve a `claude.ai` con el conector en estado conectado.
8. Crea un **Proyecto** en Claude y pega las instrucciones de `prompts/system.md` y `prompts/tool-policy.md`.
9. Adjunta o pega `examples/demo-orders.json` si vas a probar sin consultar la cuenta.

## Verificación dentro de Claude

```text
Usa el conector Dropi MCP en modo lectura. Lista los pedidos de ayer y dime cuántos hay.
No muestres PII. Si el conector falla, dime el error exacto.
```

Si responde con pedidos, el MCP está operativo. Si pide “Conectar”, el OAuth quedó incompleto.

## Notas

- No uses la API directa de Dropi ni otro MCP.
- No crees órdenes; el flujo es read-only.
- Si el Plan Free limita el uso del conector, la alternativa es Claude Code con plan pago o API key; el repo ya incluye `.mcp.json`.
- El motor Python se ejecuta localmente; Claude solo le pasa el JSON normalizado y lee el resultado.
