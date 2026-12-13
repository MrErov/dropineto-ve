# Entrega oficial — DropiNeto VE

> Documento interno de trabajo. La entrega oficial se hace en la plataforma de la hackatón.

## Datos de la solución

- **Nombre:** DropiNeto VE
- **Descripción corta:** Copiloto de rentabilidad que usa Claude + el MCP oficial de Dropi para decir cuánto queda neto por pedido y si conviene despacharlo.
- **Tipo:** Python u otro código (motor determinista + Claude + MCP).
- **Repo público:** `https://github.com/MrErov/dropineto-ve` (verificado público).
- **Zip de respaldo:** generado y probado en carpeta limpia (no versionado).
- **Demo:** `artifacts/dashboard.html` + video de 60 s.

## Checklist

### Producto

- [x] Motor de margen neto con `Decimal`, tests y spec auditada.
- [x] Cálculo de pérdida esperada por devolución.
- [x] Clasificación despachar / revisar / no despachar.
- [x] Cierre fiscal referencial con IVA, ISLR y municipal configurables.
- [x] Dashboard HTML autocontenido, sin PII y sin red.
- [x] CLI `dropineto margin|dashboard|demo`.
- [x] Instrucciones de Claude y política MCP read-only.
- [x] `.mcp.json` con el MCP oficial de Dropi.
- [x] Conector personalizado creado en Claude.ai.
- [x] Login de Dropi completado y conector en estado “Conectado”.
- [x] Conexión real al MCP probada: 21 estados y 30 categorías (la cuenta no tiene pedidos).
- [ ] Flujo completo con pedidos reales: pendiente porque la cuenta no tiene historial; demo simulada declarada.

### Video

- [x] Guion de 60 s ajustado al dashboard final.
- [x] Grabación ≤ 60 s, MP4/MOV, ≤ 1080p, ≤ 200 MB (54 s, 1080p, 2,07 MB).
- [x] Audio en español, sin música con derechos.
- [x] Sin PII, tokens ni pestañas sensibles.
- [x] Declaración de datos simulados.
- [x] Revisión frame por frame.

### Cuestionario

- [x] 5 respuestas redactadas (`docs/submission/questionnaire.md`).
- [x] Cada respuesta ≤ 800 caracteres.
- [x] Declaración de simulación marcada.
- [x] Pegar respuestas en la plataforma oficial.
- [x] Revisar el texto exacto de las preguntas en la plataforma.

### Entrega

- [x] Repo público creado y con README.
- [x] Zip regenerado y probado desde otra carpeta.
- [ ] Video y enlace adjuntos en la plataforma.
- [ ] Enviado antes del lunes 14 de diciembre de 2026, 12:00 p.m. Colombia.

### Actualización post-rúbrica (12 dic 2026)

- [x] Respuesta #1 v2 redactada con partida vs. esperada y supuestos declarados (`questionnaire.md`).
- [x] Descripción v2 redactada, 1.978 caracteres (`description.md`).
- [x] README con la sección "Impacto en entregas".
- [ ] Pegar la respuesta #1 v2 en la plataforma.
- [ ] Pegar la descripción v2 en la plataforma.
- [ ] Confirmar la categoría **Dropshippers** y guardar la última versión antes del 14 dic, 12:00 m.

## Declaración de simulación

La demo pública usa **4 pedidos simulados** (`examples/demo-orders.json`), sin PII. Los valores de comisión, envío, riesgo e impuestos son supuestos declarados, no tarifas oficiales. El flujo real consulta el MCP oficial de Dropi en modo lectura.

## Frase de cierre

> **DropiNeto no te dice cuánto vendiste; te dice cuánto te quedó.**
