"""Modelos de dominio del motor de margen neto.

Todos los montos son `Decimal`; el motor nunca convierte monedas de forma
implícita. Las fuentes (`source`) viajan con cada supuesto para que el
resultado sea auditable.
"""

from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from dropineto.domain.policy import Decision, DecisionReason


class _Model(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class NormalizedOrder(_Model):
    order_id: str = Field(min_length=1)
    gross_revenue: Decimal = Field(gt=0)
    product_cost: Decimal = Field(ge=0)
    currency: str = Field(min_length=3, max_length=3)


class FeeProfile(_Model):
    dropi_fee: Decimal = Field(ge=0)
    currency: str = Field(min_length=3, max_length=3)


class ShippingCost(_Model):
    amount: Decimal = Field(ge=0)
    currency: str = Field(min_length=3, max_length=3)
    carrier: str = Field(min_length=1)


class ReturnPolicy(_Model):
    handling_cost: Decimal = Field(ge=0)
    currency: str = Field(min_length=3, max_length=3)


class BuyerRisk(_Model):
    delivery_probability: Decimal = Field(ge=0, le=1)
    source: str = Field(min_length=1)


class TaxEstimate(_Model):
    amount: Decimal = Field(ge=0)
    currency: str = Field(min_length=3, max_length=3)
    source: str = Field(min_length=1)


class MarginResult(_Model):
    order_id: str
    gross_revenue: Decimal
    product_cost: Decimal
    dropi_fee: Decimal
    shipping_cost: Decimal
    expected_return_loss: Decimal
    taxes: Decimal
    net_margin: Decimal
    margin_pct: Decimal
    improved_delivery_probability: Decimal
    avoidable_return_loss: Decimal
    is_profitable: bool
    decision: Decision
    decision_reasons: list[DecisionReason]
    engine_version: str
    assumptions: dict


class PortfolioMargin(_Model):
    total_revenue: Decimal
    total_net_margin: Decimal
    total_avoidable_return_loss: Decimal
    margin_pct: Decimal
    order_count: int = Field(ge=0)
    engine_version: str
    assumptions: dict
