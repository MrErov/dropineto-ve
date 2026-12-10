from decimal import Decimal

import pytest

from dropineto.domain.policy import (
    MIN_DELIVERY_PROBABILITY,
    MIN_MARGIN_PCT,
    classify_order,
)


def test_us007_thresholds_are_decimal_constants():
    """US-007 T-5: umbrales explícitos y tipados, sin floats."""
    assert MIN_MARGIN_PCT == Decimal("0.20")
    assert MIN_DELIVERY_PROBABILITY == Decimal("0.70")
    assert isinstance(MIN_MARGIN_PCT, Decimal)
    assert isinstance(MIN_DELIVERY_PROBABILITY, Decimal)


@pytest.mark.parametrize(
    ("net_margin", "margin_pct", "probability", "expected_decision", "expected_reasons"),
    [
        ("-0.01", "0.9999", "1.0000", "do_not_ship", ["negative_net_margin"]),
        ("-15.50", "-0.1550", "0.5000", "do_not_ship", ["negative_net_margin"]),
        ("0.00", "0.0000", "1.0000", "review", ["low_margin_pct"]),
        ("20.00", "0.2000", "0.7000", "ship", []),
        ("20.00", "0.1999", "0.7000", "review", ["low_margin_pct"]),
        ("20.00", "0.2000", "0.6999", "review", ["low_delivery_probability"]),
        (
            "5.00",
            "0.0500",
            "0.6000",
            "review",
            ["low_margin_pct", "low_delivery_probability"],
        ),
    ],
)
def test_us007_classify_order_is_deterministic(
    net_margin, margin_pct, probability, expected_decision, expected_reasons
):
    """US-007 T-5: fronteras, cero no negativo y orden estable de razones."""
    decision, reasons = classify_order(
        Decimal(net_margin), Decimal(margin_pct), Decimal(probability)
    )

    assert decision == expected_decision
    assert reasons == expected_reasons
