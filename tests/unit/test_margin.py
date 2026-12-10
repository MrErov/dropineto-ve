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
    """T-1: AC-1 — expected_return_loss = (1-p) × return_handling_cost."""
    result = calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(),
        make_tax(),
    )

    assert result.expected_return_loss == Decimal("2.00")
    assert result.net_margin == Decimal("35.00")
    assert result.margin_pct == Decimal("0.3500")
    assert result.gross_revenue == Decimal("100.00")
    assert result.product_cost == Decimal("30.00")
    assert result.dropi_fee == Decimal("10.00")
    assert result.shipping_cost == Decimal("15.00")
    assert result.taxes == Decimal("8.00")


def test_ac2_full_delivery_has_no_return_loss():
    """T-2: AC-2 — probabilidad 1.00 → pérdida esperada cero."""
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
    """T-3: AC-3 — rechaza probabilidades fuera de [0, 1]."""
    with pytest.raises(ValidationError) as exc_info:
        make_risk(delivery_probability=probability)

    assert "delivery_probability" in str(exc_info.value)


def test_ac4_portfolio_aggregate():
    """T-4: AC-4 — agrega dos resultados y calcula margen ponderado."""
    first = calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(),
        make_tax(),
    )
    # first: net_margin=35.00, gross_revenue=100.00
    second = calculate_margin(
        make_order(order_id="ORD-002", gross_revenue=Decimal("50.00"), product_cost=Decimal("40.00")),
        make_fee(dropi_fee=Decimal("5.00")),
        make_shipping(amount=Decimal("10.00")),
        make_returns(handling_cost=Decimal("5.00")),
        make_risk(delivery_probability=Decimal("0.80")),
        make_tax(amount=Decimal("5.00")),
    )
    # second: expected_return_loss = (1-0.80)*5.00=1.00
    # net_margin = 50 - 40 - 5 - 10 - 1 - 5 = -11.00

    portfolio = calculate_portfolio([first, second])

    assert portfolio.total_revenue == Decimal("150.00")
    assert portfolio.total_net_margin == Decimal("24.00")  # 35 + (-11)
    assert portfolio.margin_pct == Decimal("0.1600")  # 24/150
    assert portfolio.order_count == 2
    assert portfolio.engine_version == "0.3.0"
    assert "order_count" in portfolio.assumptions


def test_ac4_empty_portfolio_returns_zeros():
    """T-4: AC-4 — lista vacía retorna ceros."""
    portfolio = calculate_portfolio([])

    assert portfolio.total_revenue == Decimal("0.00")
    assert portfolio.total_net_margin == Decimal("0.00")
    assert portfolio.margin_pct == Decimal("0.0000")
    assert portfolio.order_count == 0
    assert portfolio.engine_version == "0.3.0"


def test_ac5_decimal_quantization_and_audit_metadata():
    """T-5: AC-5 — verifica Decimal, ROUND_HALF_UP, margin_pct 0.0001, versión y supuestos."""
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

    assert result.margin_pct.as_tuple().exponent == -4
    assert result.engine_version == "0.3.0"
    assert result.assumptions["delivery_probability"] == Decimal("0.60")
    assert result.assumptions["tax_source"] == "manual"
    assert result.assumptions["return_handling_cost"] == Decimal("5.00")


def test_ac5_rounds_money_half_up():
    """T-5: AC-5 — redondeo monetario ROUND_HALF_UP."""
    result = calculate_margin(
        make_order(product_cost=Decimal("10.00")),
        make_fee(dropi_fee=Decimal("0.00")),
        make_shipping(amount=Decimal("10.01")),
        make_returns(handling_cost=Decimal("0.03")),
        make_risk(delivery_probability=Decimal("0.50")),
        make_tax(amount=Decimal("0.00")),
    )

    # expected_return_loss = (1-0.50) * 0.03 = 0.015 → ROUND_HALF_UP → 0.02
    assert result.expected_return_loss == Decimal("0.02")


def test_ac6_profitability_flag():
    """T-6: AC-6 — marca rentable/no rentable según el signo del margen."""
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
    """T-7: AC-7 — rechaza currency mismatch entre order y shipping."""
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


def test_ac7_currency_mismatch_between_fee_and_tax():
    """T-8: AC-7 — rechaza currency mismatch entre fee y tax."""
    with pytest.raises(ValueError) as exc_info:
        calculate_margin(
            make_order(currency="USD"),
            make_fee(currency="USD"),
            make_shipping(currency="USD"),
            make_returns(currency="USD"),
            make_risk(),
            make_tax(currency="VES"),
        )

    message = str(exc_info.value)
    assert "currency_mismatch" in message
    assert "VES" in message
    assert "USD" in message


def test_portfolio_decimal_types_and_telemetry():
    """T-9: AC-5 — valida PortfolioMargin: tipos Decimal, engine_version, assumptions."""
    first = calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(),
        make_tax(),
    )
    portfolio = calculate_portfolio([first])

    assert isinstance(portfolio.total_revenue, Decimal)
    assert isinstance(portfolio.total_net_margin, Decimal)
    assert isinstance(portfolio.margin_pct, Decimal)
    assert portfolio.total_revenue.as_tuple().exponent == -2
    assert portfolio.margin_pct.as_tuple().exponent == -4
    assert portfolio.engine_version == "0.3.0"
    assert portfolio.assumptions["order_count"] == 1


def test_input_validation_negative_costs():
    """T-10: §3 — valida inputs: gross_revenue > 0, costos >= 0."""
    with pytest.raises(ValidationError):
        make_order(gross_revenue=Decimal("0.00"))

    with pytest.raises(ValidationError):
        make_order(gross_revenue=Decimal("-10.00"))

    with pytest.raises(ValidationError):
        make_order(product_cost=Decimal("-1.00"))

    with pytest.raises(ValidationError):
        make_fee(dropi_fee=Decimal("-1.00"))

    with pytest.raises(ValidationError):
        make_shipping(amount=Decimal("-1.00"))

    with pytest.raises(ValidationError):
        make_returns(handling_cost=Decimal("-1.00"))

    with pytest.raises(ValidationError):
        make_tax(amount=Decimal("-1.00"))


def calculate_base_margin(**risk_overrides):
    return calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(**risk_overrides),
        make_tax(),
    )


def test_us006_ac1_avoidable_loss_does_not_change_net_margin():
    """US-006 T-1: +10 puntos reduce la pérdida esperada sin alterar el neto."""
    result = calculate_base_margin(delivery_probability=Decimal("0.60"))

    assert result.improved_delivery_probability == Decimal("0.7000")
    assert result.avoidable_return_loss == Decimal("0.50")
    assert result.expected_return_loss == Decimal("2.00")
    assert result.net_margin == Decimal("35.00")


def test_us006_ac2_improvement_is_capped_at_095():
    """US-006 T-2: el objetivo no supera el tope de 0.95."""
    result = calculate_base_margin(delivery_probability=Decimal("0.90"))

    assert result.improved_delivery_probability == Decimal("0.9500")
    assert result.avoidable_return_loss == Decimal("0.25")


@pytest.mark.parametrize("probability", ["0.95", "0.98", "1.00"])
def test_us006_ac3_target_never_decreases_or_goes_negative(probability):
    """US-006 T-3: en el tope o sobre él no se inventa una mejora."""
    current = Decimal(probability)
    result = calculate_base_margin(delivery_probability=current)

    assert result.improved_delivery_probability == current
    assert result.avoidable_return_loss == Decimal("0.00")


def test_us006_ac4_zero_handling_cost_has_zero_avoidable_loss():
    """US-006 T-4: sin costo de manejo no hay pérdida evitable."""
    result = calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(handling_cost=Decimal("0.00")),
        make_risk(delivery_probability=Decimal("0.40")),
        make_tax(),
    )

    assert result.improved_delivery_probability == Decimal("0.5000")
    assert result.avoidable_return_loss == Decimal("0.00")


def test_us006_ac5_portfolio_aggregates_avoidable_loss():
    """US-006 T-5: la cartera suma el escenario y retorna cero si está vacía."""
    first = calculate_base_margin(delivery_probability=Decimal("0.60"))
    second = calculate_base_margin(delivery_probability=Decimal("0.90"))

    portfolio = calculate_portfolio([first, second])
    empty = calculate_portfolio([])

    assert first.avoidable_return_loss == Decimal("0.50")
    assert second.avoidable_return_loss == Decimal("0.25")
    assert portfolio.total_avoidable_return_loss == Decimal("0.75")
    assert empty.total_avoidable_return_loss == Decimal("0.00")


def test_us006_ac6_quantization_version_and_assumptions():
    """US-006 T-6: tipos, redondeo, versión y política auditable."""
    result = calculate_margin(
        make_order(),
        make_fee(),
        make_shipping(),
        make_returns(handling_cost=Decimal("0.05")),
        make_risk(delivery_probability=Decimal("0.60")),
        make_tax(),
    )
    portfolio = calculate_portfolio([result])

    assert result.improved_delivery_probability.as_tuple().exponent == -4
    assert result.avoidable_return_loss == Decimal("0.01")  # 0.005 → ROUND_HALF_UP
    assert result.avoidable_return_loss.as_tuple().exponent == -2
    assert portfolio.total_avoidable_return_loss.as_tuple().exponent == -2
    assert result.engine_version == "0.3.0"
    assert portfolio.engine_version == "0.3.0"
    for assumptions in (result.assumptions, portfolio.assumptions):
        assert assumptions["delivery_improvement"] == Decimal("0.10")
        assert assumptions["delivery_probability_cap"] == Decimal("0.95")


def test_us007_ac1_negative_margin_is_do_not_ship():
    """US-007 T-1: pedido en pérdida → do_not_ship con razón negativa."""
    result = calculate_margin(
        make_order(product_cost=Decimal("80.00")),
        make_fee(dropi_fee=Decimal("10.00")),
        make_shipping(amount=Decimal("15.00")),
        make_returns(handling_cost=Decimal("5.00")),
        make_risk(delivery_probability=Decimal("0.50")),
        make_tax(amount=Decimal("8.00")),
    )

    assert result.net_margin == Decimal("-15.50")
    assert result.decision == "do_not_ship"
    assert result.decision_reasons == ["negative_net_margin"]
    assert result.is_profitable is False


def test_us007_ac2_profitable_with_low_delivery_is_review():
    """US-007 T-2: margen sano pero entrega 0.60 → review por entrega."""
    result = calculate_base_margin(delivery_probability=Decimal("0.60"))

    assert result.net_margin == Decimal("35.00")
    assert result.margin_pct == Decimal("0.3500")
    assert result.decision == "review"
    assert result.decision_reasons == ["low_delivery_probability"]


def test_us007_ac3_profitable_with_thin_margin_is_review():
    """US-007 T-3: margen 6.50% → review por margen."""
    result = calculate_margin(
        make_order(product_cost=Decimal("60.00")),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(delivery_probability=Decimal("0.90")),
        make_tax(),
    )

    assert result.net_margin == Decimal("6.50")
    assert result.margin_pct == Decimal("0.0650")
    assert result.decision == "review"
    assert result.decision_reasons == ["low_margin_pct"]


def test_us007_ac4_both_risks_are_reported_in_stable_order():
    """US-007 T-4: margen y entrega bajos → ambas razones en orden estable."""
    result = calculate_margin(
        make_order(product_cost=Decimal("60.00")),
        make_fee(),
        make_shipping(),
        make_returns(),
        make_risk(delivery_probability=Decimal("0.60")),
        make_tax(),
    )

    assert result.net_margin == Decimal("5.00")
    assert result.margin_pct == Decimal("0.0500")
    assert result.decision == "review"
    assert result.decision_reasons == ["low_margin_pct", "low_delivery_probability"]


def test_us007_ac6_decision_contract_and_assumptions():
    """US-007 T-6: campos nuevos, umbrales auditables y versión 0.3.0."""
    result = calculate_base_margin(delivery_probability=Decimal("0.60"))
    portfolio = calculate_portfolio([result])

    assert result.decision == "review"
    assert result.decision_reasons == ["low_delivery_probability"]
    assert result.engine_version == "0.3.0"
    assert portfolio.engine_version == "0.3.0"
    assert result.assumptions["delivery_probability"] == Decimal("0.60")
    for assumptions in (result.assumptions, portfolio.assumptions):
        assert assumptions["min_margin_pct"] == Decimal("0.20")
        assert assumptions["min_delivery_probability"] == Decimal("0.70")
