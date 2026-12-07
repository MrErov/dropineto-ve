"""Motor determinista de margen neto por pedido.

Funciones puras: sin I/O, sin persistencia y sin llamadas al MCP. El motor no
inventa comisiones, envíos ni tasas; solo calcula con los supuestos recibidos.
"""

from collections.abc import Sequence
from decimal import ROUND_HALF_UP, Decimal

from dropineto.domain.models import (
    BuyerRisk,
    FeeProfile,
    MarginResult,
    NormalizedOrder,
    PortfolioMargin,
    ReturnPolicy,
    ShippingCost,
    TaxEstimate,
)

ENGINE_VERSION = "0.1.0"

_MONEY = Decimal("0.01")
_PERCENTAGE = Decimal("0.0001")
_ONE = Decimal(1)
_ZERO = Decimal(0)


def _money(value: Decimal) -> Decimal:
    return value.quantize(_MONEY, rounding=ROUND_HALF_UP)


def _percentage(value: Decimal) -> Decimal:
    return value.quantize(_PERCENTAGE, rounding=ROUND_HALF_UP)


def _assert_single_currency(*currencies: str) -> None:
    distinct = sorted(set(currencies))
    if len(distinct) > 1:
        raise ValueError(
            "currency_mismatch: todos los inputs monetarios deben compartir moneda; "
            f"recibidas {distinct}"
        )


def calculate_margin(
    order: NormalizedOrder,
    fee: FeeProfile,
    shipping: ShippingCost,
    returns: ReturnPolicy,
    risk: BuyerRisk,
    tax: TaxEstimate,
) -> MarginResult:
    """Calcula el margen neto y su desglose auditable para un pedido."""
    _assert_single_currency(
        order.currency,
        fee.currency,
        shipping.currency,
        returns.currency,
        tax.currency,
    )

    gross_revenue = _money(order.gross_revenue)
    product_cost = _money(order.product_cost)
    dropi_fee = _money(fee.dropi_fee)
    shipping_cost = _money(shipping.amount)
    return_handling_cost = _money(returns.handling_cost)

    expected_return_loss = _money(
        (_ONE - risk.delivery_probability) * return_handling_cost
    )
    taxes = _money(tax.amount)
    net_margin = _money(
        gross_revenue - product_cost - dropi_fee - shipping_cost - expected_return_loss - taxes
    )
    margin_pct = _percentage(net_margin / gross_revenue) if gross_revenue else _percentage(_ZERO)

    return MarginResult(
        order_id=order.order_id,
        gross_revenue=gross_revenue,
        product_cost=product_cost,
        dropi_fee=dropi_fee,
        shipping_cost=shipping_cost,
        expected_return_loss=expected_return_loss,
        taxes=taxes,
        net_margin=net_margin,
        margin_pct=margin_pct,
        is_profitable=net_margin >= _ZERO,
        engine_version=ENGINE_VERSION,
        assumptions={
            "delivery_probability": risk.delivery_probability,
            "tax_source": tax.source,
            "return_handling_cost": return_handling_cost,
            "engine_version": ENGINE_VERSION,
        },
    )


def calculate_portfolio(results: Sequence[MarginResult]) -> PortfolioMargin:
    """Agrega resultados; una lista vacía retorna ceros y `order_count` 0."""
    total_revenue = _money(sum((result.gross_revenue for result in results), _ZERO))
    total_net_margin = _money(sum((result.net_margin for result in results), _ZERO))
    margin_pct = (
        _percentage(total_net_margin / total_revenue) if total_revenue else _percentage(_ZERO)
    )

    return PortfolioMargin(
        total_revenue=total_revenue,
        total_net_margin=total_net_margin,
        margin_pct=margin_pct,
        order_count=len(results),
        engine_version=ENGINE_VERSION,
        assumptions={
            "order_count": len(results),
        },
    )
