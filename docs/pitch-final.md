# Guion de la final en vivo — DropiNeto VE (5 minutos)

> Sesión pública: 14 de diciembre de 2026, 5:00 p. m., hora Colombia.
> Categoría: **Dropshippers**. Duración objetivo: 4 min 45 s, para dejar aire.
> Regla de oro: no decir nada que el motor no pueda reproducir.

## Antes de empezar (checklist técnico)

- [ ] Laptop cargada, clon del repo en `main`, `uv sync --all-groups` ya ejecutado.
- [ ] Terminal abierta en el repo, con dos pestañas listas.
- [ ] `artifacts/dashboard.html` generado y abierto en el navegador, a 125% de zoom.
- [ ] `docs/demo/expected-answer.md` abierto en otra pestaña (respaldo de cifras).
- [ ] Claude abierto con el conector `dropi-mcp` autenticado.
- [ ] Si el MCP falla en vivo, se usa el modo offline y se dice por qué.

## 0:00–0:40 · Quién soy y el problema

**Pantalla:** dashboard con PED-1042 resaltado.

> Soy [nombre], dropshipper en Venezuela. Vendo contra entrega con Dropi y calculaba el margen en Excel: restaba el costo del producto y la comisión, y creía que eso era la ganancia. No es cierto. Este pedido factura 60 dólares y parece rentable, pero después de comisión, envío, devolución esperada e impuestos **pierde 2 dólares con 60**. El error más caro no es elegir mal el producto: es despachar un pedido que no se va a entregar.

## 0:40–1:40 · La solución funcionando

**Pantalla:** dashboard completo, luego la tabla de pedidos.

> DropiNeto es un semáforo de despacho. Claude consulta los pedidos y la huella del comprador por el MCP oficial de Dropi; un motor Python determinista calcula el margen neto, la pérdida esperada por devolución y la decisión.
>
> Verde, despachar: PED-1043 deja 37,50 y PED-1045 deja 53,80. Amarillo, revisar: PED-1044 tiene buen margen pero solo 50% de entrega, así que se confirma antes de despachar. Rojo, no despachar: PED-1042, con margen negativo.
>
> La decisión no la improvisa la IA: la regla está en `policy.py` y es la misma para todos.

**Comando en vivo (opcional si el tiempo alcanza):**

```powershell
uv run dropineto margin --input examples/demo-orders.json
```

## 1:40–2:40 · Impacto en órdenes entregadas (el 35%)

**Pantalla:** tabla con el cálculo, o el README en "Impacto en entregas".

> ¿Cuánto mejora las entregas? Con 100 pedidos y la distribución de la demo —50% con entrega de 85% o más, 25% entre 50 y 69%, 25% por debajo de 50%—, despachar todo entrega **64 pedidos**.
>
> Con el semáforo, los de alto riesgo no se despachan: se les ofrece confirmar o pagar anticipado. Los medios se confirman antes de despachar. Con supuestos declarados —si confirman, la entrega sube de 50% a 70%; si pagan anticipado, de 30% a 70%— el esperado es **79 pedidos entregados: 15 puntos más**.
>
> Es una estimación con supuestos visibles, no una promesa. Lo que sí puedo mostrar hoy es la pérdida evitable por pedido: el motor la calcula aparte del margen, para no mezclar un escenario con la realidad.

## 2:40–3:40 · Cómo usa la IA y el MCP, y por qué no alucina

**Pantalla:** Claude con el MCP, y si falla, `docs/mcp-test-results.md`.

> El MCP está conectado y probado: devuelve 21 estados de orden y 30 categorías de productos. Claude consulta pedidos, envíos, catálogo y huella del comprador.
>
> La diferencia con un chatbot es que **Claude no calcula**: el motor usa `Decimal`, tiene 74 pruebas en verde y cada ejecución deja un registro JSONL con los insumos saneados, los supuestos, la versión del motor y un hash SHA-256. Cualquier cifra que diga en esta presentación se puede reproducir con un comando. Si la IA se equivoca, el motor no.

## 3:40–4:20 · Qué funciona y qué es simulado

> Funciona hoy: el motor, el semáforo, el dashboard HTML sin datos personales, el CLI y el borrador de cierre fiscal con IVA, ISLR y municipal.
>
> Es simulado: los 4 pedidos de la demo y la huella del comprador, porque mi cuenta de Dropi no tiene historial. No creé pedidos de prueba, porque un pedido creado por la IA es real y se despacha. El flujo es idéntico cuando la cuenta tenga actividad.
>
> Y es read-only: no crea pedidos, no mueve dinero y no toca la wallet. El costo fiscal es un borrador para revisar con mi contador, no una declaración oficial.

## 4:20–5:00 · Cierre

> La mayoría de las soluciones le dicen al vendedor qué vender. DropiNeto le dice **qué pedido no debe despachar y cuánto le queda de verdad**, con un número que se puede auditar.
>
> DropiNeto no te dice cuánto vendiste: te dice cuánto te quedó.

## Preguntas probables del jurado

**¿Los datos son reales?**
La conexión al MCP es real y está probada. Los pedidos de la demo son simulados y están declarados en el video, el cuestionario y el README. No inventé datos de compradores ni creé pedidos de prueba.

**¿De dónde sale el 79?**
De un cálculo con supuestos explícitos: 50×0.875 + 25×0.70 + 25×0.70 = 78.75. La partida es 63.75. Los supuestos son la mejora por confirmación y por pago anticipado; no son una medición. Si el jurado quiere otro supuesto, el cálculo se rehace en segundos.

**¿Qué tiene de nuevo frente a Dropi?**
Dropi muestra los datos del pedido; DropiNeto calcula el margen neto con devolución esperada e impuestos, y lo convierte en una decisión de despacho con razones explícitas y un registro auditable. La IA explica, no inventa.

**¿Por qué no crea pedidos ni pausa campañas?**
Porque un pedido creado por la IA es real. El MVP es read-only por diseño y la publicidad queda fuera de alcance: el margen se calcula antes de pauta, y ese margen es el CPA máximo.

**¿El mercado venezolano no es muy pequeño?**
El motor es agnóstico al país: la moneda y el perfil fiscal son parámetros. La demo es Venezuela porque es mi operación.

**¿Qué pasa si el MCP se cae?**
El motor no depende de la red: la demo corre offline con el dataset declarado, y el dashboard se regenera con un comando. Si el MCP falla, lo digo y muestro la prueba de conexión.

## Qué no decir

- No decir "reduce devoluciones" como si fuera medido: es una estimación.
- No decir "datos reales" de los pedidos: son simulados y declarados.
- No decir "declara impuestos": genera un borrador para el contador.
- No prometer ahorros en dólares que el motor no haya calculado.
