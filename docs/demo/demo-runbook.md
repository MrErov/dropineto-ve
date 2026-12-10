# Runbook del demo — Claude + MCP + motor

## 1. Requisitos

- [ ] VPN activa (Claude no está disponible en Venezuela desde esta red).
- [ ] Claude Code instalado y con sesión iniciada (`claude auth status` → `loggedIn: true`).
- [ ] Cuenta de Dropi con acceso al MCP oficial.
- [ ] Repo actualizado y dependencias instaladas (`uv sync --all-groups`).
- [ ] `uv run pytest -q` en verde.

## 2. Conectar el MCP

El repo incluye `.mcp.json` con:

```json
{
  "mcpServers": {
    "dropi": {
      "type": "http",
      "url": "https://mcp.dropi.co/mcp"
    }
  }
}
```

En Claude Code, dentro del repo:

```text
/mcp
```

Selecciona `dropi` y completa el OAuth en el navegador. Si el MCP no aparece:

```powershell
claude mcp add --transport http dropi https://mcp.dropi.co/mcp
claude mcp list
```

No uses la API directa de Dropi ni otro servidor MCP.

## 3. Verificar el motor sin Claude

```powershell
uv run dropineto demo
```

Debe escribir `artifacts/dashboard.html` y mostrar un resumen con:

- 4 pedidos.
- Ventas USD 420,00.
- Margen neto USD 124,70.
- Pérdida evitable estimada USD 2,45 (escenario, no ahorro garantizado).
- Un pedido en pérdida (`PED-1042`).

Abre el HTML y confirma que dice “Datos simulados” y “Sin PII”. Este es el plan B si el MCP falla durante la grabación.

## 4. Guion de la consulta real

Con el MCP autorizado, en Claude Code:

```text
Revisa los pedidos de ayer con DropiNeto VE. Consulta el MCP de Dropi en modo lectura,
normaliza los datos, ejecuta el motor determinista y dime qué pedidos conviene despachar,
cuáles revisar y cuáles no despachar. No muestres PII. Si usas supuestos, decláralos.
```

Claude debe:

1. Llamar herramientas de solo lectura del MCP.
2. Escribir `artifacts/scenario-<periodo>.json` sin PII.
3. Ejecutar `uv run dropineto margin --input ...`.
4. Explicar el desglose con los valores del motor.
5. Ejecutar `uv run dropineto dashboard ...`.
6. Decir dónde quedó el HTML.

## 5. Preguntas de respaldo para el video

- “¿Cuánto me quedó realmente de los pedidos de ayer?”
- “Este pedido parece rentable, ¿lo despacho?”
- “¿Qué pedidos debería revisar antes de despachar?”
- “¿Qué tengo que apartar para IVA, ISLR y municipal este mes?”

## 6. Plan B si el MCP falla

1. No simular una conexión en vivo.
2. Mostrar `artifacts/dashboard.html` ya generado con el dataset declarado como simulado.
3. Decir: “La demo usa un dataset simulado declarado; el flujo real consulta el MCP oficial de Dropi.”
4. Mostrar el comando `uv run dropineto margin --input ...` y el JSON de salida.

## 7. Checklist antes de grabar

- [ ] Cerrar pestañas con datos personales, tokens o correo.
- [ ] Verificar que el dashboard no tenga PII.
- [ ] Confirmar que el video diga “datos simulados” si aplica.
- [ ] Cronometrar: máximo 60 segundos.
- [ ] Exportar MP4/MOV ≤ 200 MB, ≤ 1080p, audio en español.
- [ ] Revisar frame por frame.
