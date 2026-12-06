# Entrega oficial — DropiNeto VE

## Datos de la solución

- **Nombre:** DropiNeto VE
- **Descripción corta:** Copiloto de rentabilidad que usa Claude + el MCP oficial de Dropi para decir cuánto queda neto por pedido y si conviene despacharlo.
- **Tipo:** Artifact / flujo con Claude + código Python determinista.
- **Repo público:** pendiente de publicar en `https://github.com/MrErov/dropineto-ve`.
- **Zip de respaldo:** `C:\Users\hp\Desktop\Proyectos\dropineto-ve.zip`.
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
- [ ] Login de Dropi completado y conector en estado “Conectado”.
- [ ] Conexión real al MCP probada con una cuenta Dropi.
- [ ] Flujo completo ejecutado desde Claude Code sobre datos del MCP.

### Video

- [ ] Guion de 60 s ajustado al dashboard final.
- [ ] Grabación ≤ 60 s, MP4/MOV, ≤ 1080p, ≤ 200 MB.
- [ ] Audio en español, sin música con derechos.
- [ ] Sin PII, tokens ni pestañas sensibles.
- [ ] Declaración de datos simulados (si aplica).
- [ ] Revisión frame por frame.

### Cuestionario

- [x] 5 respuestas redactadas (`docs/submission/questionnaire.md`).
- [x] Cada respuesta ≤ 800 caracteres.
- [x] Declaración de simulación marcada.
- [ ] Pegar respuestas en la plataforma oficial.
- [ ] Revisar el texto exacto de las preguntas en la plataforma.

### Entrega

- [ ] Repo público creado y con README.
- [x] Zip regenerado y probado desde otra carpeta.
- [ ] Enlace/zip adjunto en la plataforma.
- [ ] Enviado antes del lunes 14 de diciembre de 2026, 12:00 p.m. Colombia.

## Declaración de simulación

La demo pública usa **4 pedidos simulados** (`examples/demo-orders.json`), sin PII. Los valores de comisión, envío, riesgo e impuestos son supuestos declarados, no tarifas oficiales. El flujo real consulta el MCP oficial de Dropi en modo lectura.

## Frase de cierre

> **DropiNeto no te dice cuánto vendiste; te dice cuánto te quedó.**
