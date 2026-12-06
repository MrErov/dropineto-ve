# Guion del video — 60 segundos

## Objetivo

Que el jurado entienda en 60 segundos:

1. El problema: un pedido puede parecer rentable y perder dinero.
2. La solución: Claude + MCP de Dropi + motor determinista.
3. El impacto: decidir qué despachar para mejorar entregas y margen.
4. La prueba: dashboard con desglose y riesgo.

## Prerrequisitos

- [ ] Claude.ai con sesión iniciada (plan Pro/Max) o Claude Code.
- [ ] MCP de Dropi conectado y autorizado.
- [ ] Proyecto/instrucciones de DropiNeto cargadas (`prompts/system.md`).
- [ ] Cuenta VE con pedidos, o dataset simulado **declarado**.
- [ ] Dashboard generado con PII enmascarada.
- [ ] Guion ensayado y cronometrado.

## Shot list

| Tiempo | Plano | Narración / acción |
| --- | --- | --- |
| 0:00–0:05 | Pantalla del pedido o dashboard | “Este pedido parece rentable. Después de comisión, envío, devolución e IVA, pierde plata.” |
| 0:05–0:12 | Claude.ai, chat nuevo | “DropiNeto VE: Claude conectado al MCP oficial de Dropi. Le pregunto cuánto gané ayer.” |
| 0:12–0:22 | Claude consulta el MCP | Mostrar el tool call y la lista de pedidos. “Claude lee pedidos, envíos y huella del comprador.” |
| 0:22–0:35 | Respuesta con desglose | “Este pedido tiene margen bruto positivo, pero la probabilidad de entrega es 25%. La pérdida esperada por devolución lo deja en negativo.” |
| 0:35–0:45 | Tabla de decisión | “¿Qué pedidos me conviene despachar?” Mostrar despachar / revisar / no despachar. |
| 0:45–0:55 | Dashboard | “El motor determinista valida cada número y genera este dashboard. Sin PII.” |
| 0:55–1:00 | Cierre | “DropiNeto no te dice cuánto vendiste; te dice cuánto te quedó.” |

## Checklist de grabación

- [ ] Resolución máxima 1080p; horizontal o vertical.
- [ ] Audio en español, claro, sin música con derechos de autor.
- [ ] Duración real ≤ 60 s.
- [ ] Formato MP4 o MOV; tamaño ≤ 200 MB.
- [ ] Sin nombres, teléfonos, direcciones ni correos de compradores.
- [ ] Sin tokens, credenciales ni pestañas con datos sensibles.
- [ ] Si los datos son simulados, decirlo en el video y en el cuestionario.
- [ ] Revisar el video frame por frame antes de subirlo.

## Plan B

Si el MCP falla durante la grabación:

1. No simular una conexión en vivo.
2. Grabar la explicación con el dashboard y el desglose ya generado.
3. Decir: “La demo usa un export autorizado de la cuenta; el flujo completo se ejecutó antes de grabar.”
4. Si no hay cuenta real, decir: “Demo con datos simulados; el flujo real usa el MCP.”

## Cierre

> **DropiNeto no te dice cuánto vendiste; te dice cuánto te quedó.**
