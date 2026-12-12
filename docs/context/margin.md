# Contexto del dominio: Margen neto en dropshipping con Dropi (Venezuela)

> Documento de referencia para el bounded context `margin`. Define vocabulario, reglas de negocio, supuestos fiscales y contratos de datos que el motor de margen debe respetar. No contiene código.

---

## 1. Vocabulario

| Término | Definición |
|---------|------------|
| **Ingreso bruto (gross_revenue)** | Suma de `unit_price × qty` de cada ítem + `shipping_charged` al cliente. Incluye IVA si el vendedor no lo discrimina. |
| **Costo de producto (product_cost)** | Suma de `unit_cost × qty` de cada ítem según catálogo Dropi. Costo ya incurrido (producto comprado al proveedor). |
| **Comisión Dropi (dropi_fee)** | Porcentaje o monto fijo que Dropi retiene por transacción. Configurable por contrato. |
| **Costo de envío (shipping_cost)** | Cotización real de la transportadora para el destino. Costo ya incurrido. |
| **Probabilidad de entrega (delivery_probability)** | Valor 0..1 provisto por la huella del comprador (MCP Dropi). 1 = entrega segura; 0 = devolución segura. |
| **Costo de manejo de devolución (return_handling_cost)** | Costo fijo estimado por procesar una devolución (recepción, inspección, reembolso, restock o pérdida). Es el costo ADICIONAL cuando falla la entrega. |
| **Pérdida esperada por devolución (expected_return_loss)** | `(1 - delivery_probability) × return_handling_cost`. Solo el costo adicional de manejar la devolución; los costos de producto y envío ya se restaron como costos ciertos. |
| **Pérdida evitable estimada (avoidable_return_loss)** | `(target - delivery_probability) × return_handling_cost`, donde `target = min(p + 0.10, 0.95)`. Es un escenario, no un ahorro garantizado; no altera el margen ni la decisión. |
| **Impuestos estimados (taxes_estimate)** | Suma de IVA, ISLR y retenciones municipales según perfil fiscal del vendedor. |
| **Margen neto (net_margin)** | `gross_revenue - product_cost - dropi_fee - shipping_cost - expected_return_loss - taxes_estimate`. |
| **Margen porcentual (margin_pct)** | `net_margin / gross_revenue`. Cuantizado a 0.0001. |
| **Rentable (is_profitable)** | `net_margin >= 0`. |
| **Decisión de despacho (decision)** | Clasificación determinista del motor: `ship` (despachar), `review` (revisar) o `do_not_ship` (no despachar). |
| **Razones de decisión (decision_reasons)** | Códigos que explican la clasificación: `negative_net_margin`, `low_margin_pct`, `low_delivery_probability`. |
| **CPA máximo (max_cpa)** | `net_margin` antes de publicidad: el costo de adquisición por pedido que deja el punto de equilibrio. Si el CPA real lo supera, el pedido pierde. |

### Fuera del alcance: publicidad

El motor no integra Meta Ads ni ninguna otra API de datos: en este proyecto **solo se integra el MCP de Dropi**. Por eso el margen se calcula **antes de publicidad** y el resultado se expone como **CPA máximo**; el vendedor compara ese número con el CPA real de su panel de anuncios. No es una estimación de ahorro ni una garantía.

---

## 2. Reglas de negocio

1. **Dinero es `Decimal`**, nunca `float`. Cuantización a 0.01 (dos decimales) en VES/USD.
2. **Moneda única por cálculo**. Si `currency` difiere entre inputs, error (`ValueError` con `currency_mismatch`). No hay conversión implícita.
3. **Probabilidad acotada**: `delivery_probability ∈ [0, 1]`. Fuera de rango → `pydantic.ValidationError`.
4. **Comisión Dropi**: monto ya calculado (`dropi_fee: Decimal`). El motor no calcula porcentajes.
5. **Impuestos**: estimaciones parametrizadas. El motor recibe `TaxEstimate { amount, source }`.
6. **Supuestos visibles**: todo resultado lleva `assumptions` con `delivery_probability`, `tax_source`, `return_handling_cost`, `delivery_improvement`, `delivery_probability_cap`, `min_margin_pct`, `min_delivery_probability` y `engine_version`.
7. **Versión del motor**: `engine_version` (semver string) en cada `MarginResult` y `PortfolioMargin`. Historial: `0.1.0` (US-001), `0.2.0` (US-006), `0.3.0` (US-007, cambio aditivo de contrato).
8. **Pérdida evitable separada**: se calcula como escenario con mejora fija de 10 puntos y tope 0.95; nunca se suma al margen neto ni cambia la clasificación de despacho.
9. **Política de despacho única**: vive en el dominio (`policy.py`), no en el prompt ni en el dashboard. El dashboard solo traduce `decision` a etiqueta y clase.
10. **Comparaciones de la política**: `margin_pct` se compara ya cuantizado a 0.0001; `delivery_probability` es el valor validado por `BuyerRisk` en [0, 1].

### 2.1 Política de despacho (US-007)

```text
si net_margin < 0
    → do_not_ship, ["negative_net_margin"]
si net_margin >= 0 y (margin_pct < 0.20 o delivery_probability < 0.70)
    → review, razones en orden [low_margin_pct, low_delivery_probability]
si no
    → ship, []
```

- La decisión se calcula en `calculate_margin` y viaja en `MarginResult`.
- `assumptions["delivery_probability"]` conserva el valor validado de entrada.
- El dashboard no recalcula la regla: traduce `decision` a `Despachar` / `Revisar` / `No despachar`.

---

## 3. Perfil fiscal Venezuela (parametrizable)

| Impuesto | Tasa típica | Base | Nota |
|----------|-------------|------|------|
| IVA | 16% | Ingreso bruto (si no discriminado) | El vendedor puede o no trasladarlo. |
| ISLR | 0.5%–3% | Ingreso bruto | Estimación configurable. |
| Municipal | 0.5%–2% | Ingreso bruto | Varía por alcaldía. |

> **Disclaimer**: este documento no es asesoría fiscal. Las tasas son referenciales y deben validarse con contador.

---

## 4. Contratos de datos (Pydantic v2)

```python
from decimal import Decimal
from typing import Literal
from pydantic import BaseModel, Field

class NormalizedOrder(BaseModel):
    order_id: str
    gross_revenue: Decimal = Field(gt=0, decimal_places=2)
    product_cost: Decimal = Field(ge=0, decimal_places=2)
    currency: str = Field(pattern="^(VES|USD)$")

class FeeProfile(BaseModel):
    dropi_fee: Decimal = Field(ge=0, decimal_places=2)
    currency: str = Field(pattern="^(VES|USD)$")

class ShippingCost(BaseModel):
    amount: Decimal = Field(ge=0, decimal_places=2)
    currency: str = Field(pattern="^(VES|USD)$")
    carrier: str

class ReturnPolicy(BaseModel):
    handling_cost: Decimal = Field(ge=0, decimal_places=2)
    currency: str = Field(pattern="^(VES|USD)$")

class BuyerRisk(BaseModel):
    delivery_probability: Decimal = Field(ge=0, le=1, decimal_places=4)
    source: str = Field(default="dropi-mcp-buyer-footprint")

class TaxEstimate(BaseModel):
    amount: Decimal = Field(ge=0, decimal_places=2)
    currency: str = Field(pattern="^(VES|USD)$")
    source: str

class MarginResult(BaseModel):
    order_id: str
    gross_revenue: Decimal
    product_cost: Decimal
    dropi_fee: Decimal
    shipping_cost: Decimal
    expected_return_loss: Decimal
    taxes: Decimal
    net_margin: Decimal
    margin_pct: Decimal = Field(decimal_places=4)
    improved_delivery_probability: Decimal = Field(decimal_places=4)
    avoidable_return_loss: Decimal = Field(decimal_places=2)
    is_profitable: bool
    decision: Literal["ship", "review", "do_not_ship"]
    decision_reasons: list[str]
    engine_version: str
    assumptions: dict

class PortfolioMargin(BaseModel):
    total_revenue: Decimal
    total_net_margin: Decimal
    total_avoidable_return_loss: Decimal = Field(decimal_places=2)
    margin_pct: Decimal = Field(decimal_places=4)
    order_count: int
    engine_version: str
    assumptions: dict
```

---

## 5. Supuestos por defecto (configurables)

```json
{
  "dropi_fee_rate": 0.10,
  "return_handling_cost": 5.00,
  "iva_rate": 0.16,
  "islr_rate": 0.01,
  "municipal_rate": 0.01,
  "currency": "VES"
}
```

---

## 6. Fuentes de datos

| Dato | Fuente |
|------|--------|
| Pedidos, ítems, precios | MCP Dropi: `list_orders`, `get_order` |
| Envíos (cotización) | MCP Dropi: `quote_shipping` |
| Catálogo (costos) | MCP Dropi: `list_products` |
| Huella comprador | MCP Dropi: `get_customer_fingerprint_profile` |
| Tasas fiscales | Configuración del usuario |

---

## 7. Referencias

- COMPACT.md §11 (Fórmulas del motor de margen)
- COMPACT.md §10 (Modelo de dominio)
- docs/context/hackathon.md
- docs/context/dropi-mcp.md