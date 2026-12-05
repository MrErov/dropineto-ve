from decimal import Decimal

import pytest
from pydantic import ValidationError

from dropineto.domain.engine import calculate_margin, calculate_portfolio
from dropineto.domain.models import (
    BuyerRisk,
    FeeProfile,
    NormalizedOrder,
    ReturnPolicy,
    ShippingCost,
    TaxEstimate,
)


def make_order(**overrides):
    data = {
        "order_id": "ORD-001",
        "gross_revenue": Decimal("100.00"),
        "product_cost": Decimal("30.00"),
        "currency": "USD",
    }
    data.update(overrides)
    return NormalizedOrder(**data)


def make_fee(**overrides):
    data = {"dropi_fee": Decimal("10.00"), "currency": "USD"}
    data.update(overrides)
    return FeeProfile(**data)


def make_shipping(**overrides):
    data = {"amount": Decimal("15.00"), "currency": "USD", "carrier": "Servientrega"}
    data.update(overrides)
    return ShippingCost(**data)


def make_returns(**overrides):
    data = {"handling_cost": Decimal("5.00"), "currency": "USD"}
    data.update(overrides)
    return ReturnPolicy(**data)


def make_risk(**overrides):
    data = {"delivery_probability": Decimal("0.60"), "source": "dropi-mcp-buyer-footprint"}
    data.update(overrides)
    return BuyerRisk(**data)


def make_tax(**overrides):
    data = {"amount": Decimal("8.00"), "currency": "USD", "source": "manual"}
    data.update(overrides)
    return TaxEstimate(**data)


def test_ac1_base_order_margin():
    result = calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(),
        make_tax(),
    )

    assert result.expected_return_loss == Decimal("20.00")
    assert result.net_margin == Decimal("17.00")
    assert result.margin_pct == Decimal("0.1700")
    assert result.gross_revenue == Decimal("100.00")
    assert result.product_cost == Decimal("30.00")
    assert result.dropi_fee == Decimal("10.00")
    assert result.shipping_cost == Decimal("15.00")
    assert result.taxes == Decimal("8.00")


def test_ac2_full_delivery_has_no_return_loss():
    result = calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(delivery_probability=Decimal("1.00")),
        make_tax(),
    )

    assert result.expected_return_loss == Decimal("0.00")
    assert result.net_margin == Decimal("37.00")


@pytest.mark.parametrize("probability", [Decimal("1.20"), Decimal("-0.10")])
def test_ac3_delivery_probability_out_of_range(probability):
    with pytest.raises(ValidationError) as exc_info:
        make_risk(delivery_probability=probability)

    assert "delivery_probability" in str(exc_info.value)


def test_ac4_portfolio_aggregate():
    first = calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(),
        make_tax(),
    )
    second = calculate_margin(
        make_order(order_id="ORD-002", gross_revenue=Decimal("50.00")),
        make_fee(dropi_fee=Decimal("5.00")),
        make_shipping(amount=Decimal("15.00")),
        make_returns(handling_cost=Decimal("5.00")),
        make_risk(delivery_probability=Decimal("1.00")),
        make_tax(amount=Decimal("5.00")),
    )

    portfolio = calculate_portfolio([first, second])

    assert portfolio.total_revenue == Decimal("150.00")
    assert portfolio.total_net_margin == Decimal("12.00")
    assert portfolio.margin_pct == Decimal("0.0800")
    assert portfolio.order_count == 2


def test_ac4_empty_portfolio_returns_zeros():
    portfolio = calculate_portfolio([])

    assert portfolio.total_revenue == Decimal("0.00")
    assert portfolio.total_net_margin == Decimal("0.00")
    assert portfolio.margin_pct == Decimal("0.0000")
    assert portfolio.order_count == 0


def test_ac5_decimal_quantization_and_audit_metadata():
    result = calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(),
        make_tax(),
    )

    for field in (
        "gross_revenue",
        "product_cost",
        "dropi_fee",
        "shipping_cost",
        "expected_return_loss",
        "taxes",
        "net_margin",
    ):
        value = getattr(result, field)
        assert isinstance(value, Decimal)
        assert value.as_tuple().exponent == -2

    assert result.engine_version == "0.1.0"
    assert result.assumptions["delivery_probability"] == Decimal("0.60")
    assert result.assumptions["tax_source"] == "manual"
    assert result.assumptions["return_handling_cost"] == Decimal("5.00")
    assert result.assumptions["engine_version"] == "0.1.0"
    assert result.margin_pct.as_tuple().exponent == -4


def test_ac5_rounds_money_half_up():
    result = calculate_margin(
        make_order(product_cost=Decimal("10.00")),
        make_fee(dropi_fee=Decimal("0.00")),
        make_shipping(amount=Decimal("10.01")),
        make_returns(handling_cost=Decimal("0.00")),
        make_risk(delivery_probability=Decimal("0.50")),
        make_tax(amount=Decimal("0.00")),
    )

    assert result.expected_return_loss == Decimal("10.01")


def test_ac6_profitability_flag():
    zero_margin = calculate_margin(
        make_order(product_cost=Decimal("50.00")),
        make_fee(dropi_fee=Decimal("10.00")),
        make_shipping(amount=Decimal("20.00")),
        make_returns(handling_cost=Decimal("0.00")),
        make_risk(delivery_probability=Decimal("1.00")),
        make_tax(amount=Decimal("20.00")),
    )
    negative_margin = calculate_margin(
        make_order(product_cost=Decimal("80.00")),
        make_fee(dropi_fee=Decimal("10.00")),
        make_shipping(amount=Decimal("15.00")),
        make_returns(handling_cost=Decimal("5.00")),
        make_risk(delivery_probability=Decimal("0.50")),
        make_tax(amount=Decimal("8.00")),
    )

    assert zero_margin.net_margin == Decimal("0.00")
    assert zero_margin.is_profitable is True
    assert negative_margin.net_margin < 0
    assert negative_margin.is_profitable is False


def test_ac7_currency_mismatch_between_order_and_shipping():
    with pytest.raises(ValueError) as exc_info:
        calculate_margin(
            make_order(currency="VES"),
            make_fee(currency="VES"),
            make_shipping(currency="USD"),
            make_returns(currency="VES"),
            make_risk(),
            make_tax(currency="VES"),
        )

    message = str(exc_info.value)
    assert "currency_mismatch" in message
    assert "VES" in message
    assert "USD" in message
