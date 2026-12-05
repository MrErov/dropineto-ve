# Contexto de la Hackatón Dropi 2026

## Evento

- **Nombre:** Hackatón Dropi 2026
- **Live de lanzamiento:** viernes 4 de diciembre de 2026, 8:00 p.m. Venezuela.
- **Web:** https://dropi.co/ve
- **Registro / evento:** https://luma.com/se21yfdf
- **Live YouTube:** https://www.youtube.com/watch?v=yo_3anKx2Bk
- **Tema:** conectar agentes de IA al MCP oficial de Dropi.
- **Mercado inicial:** Venezuela.
- **Fechas de bootcamp/jurado:** se confirman en el live. La web muestra un countdown a `10 | 12 | 26`.

## Qué evalúa (por confirmar)

La página del evento menciona que en el live se explicará:

- Quién puede entrar.
- Qué se entrega.
- Cómo se evalúa.
- Incentivos.
- Fechas y bootcamp.
- Mentores.

**Pendiente:** capturar los criterios exactos durante el live y actualizar este documento.

## Formulario “Copiloto Hack-atón”

### Respuestas dadas

1. **Nombre de la solución:** `DropiNeto VE`
2. **Qué hace, para quién y cómo se usa:** ver pitch en `COMPACT.md`, sección 3.
3. **Tipo de solución:** `Python u otro código`
4. **Repo o zip:** pendiente. El repo se crea después de este bootstrap.

### Opciones del formulario y por qué elegimos Python

- Prompt o instrucciones → muy limitado para lógica fiscal y cálculo de margen.
- Artifact o página → sirve como UI, pero no es el core.
- Proyecto de Claude, GPT o Gem → válido si todo viviera en la plataforma; nuestro core es código.
- n8n, Make o Zapier → se queda corto para reglas fiscales y tests.
- **Python u otro código → elegido.** Permite MCP, motor determinista, tests, Docker y auditoría.
- Simulación o idea → resta si ya hay repo/prototipo.
- Otra forma → no aplica.

## Pitch para el formulario

> DropiNeto VE es un copiloto de rentabilidad para dropshippers venezolanos que venden con Dropi. Hoy el vendedor ve el precio de venta y el costo del producto, pero no sabe cuánto le queda realmente después de comisión, envío, devoluciones e impuestos. Mi copiloto se conecta al MCP oficial de Dropi, lee pedidos, envíos, catálogo y probabilidad de entrega, y cruza esa data con las reglas fiscales venezolanas (IVA, ISLR y municipales). En el día a día, el vendedor le pregunta en lenguaje natural: “¿cuánto gané ayer?”, “¿qué pedidos me conviene despachar?” o “¿qué tengo que declarar este mes?”. El agente le devuelve el margen neto por pedido, alertas de riesgo de devolución y un borrador de cierre fiscal para revisar con su contador. Es para dropshippers y contadores que hoy cuadran todo en Excel y WhatsApp. Se usa desde una interfaz web conversacional: conectas tu cuenta de Dropi una sola vez y hablas con el copiloto; no hay que aprender otro panel.

## Notas de posicionamiento

- No competir como “otro chatbot de pedidos”.
- El gancho es **margen neto real + fiscalidad VE + riesgo de devolución**.
- La demo debe mostrar un pedido que parece rentable y termina en pérdida.
- Cerrar con: “DropiNeto no te dice cuánto vendiste; te dice cuánto te quedó.”
