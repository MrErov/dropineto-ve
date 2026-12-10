"""Política determinista de despacho (US-007).

Vive en el dominio para que el prompt de Claude, el CLI y el dashboard
consuman la misma decisión. Funciones puras: sin I/O ni persistencia.
"""

from decimal import Decimal
from typing import Literal

MIN_MARGIN_PCT = Decimal("0.20")
MIN_DELIVERY_PROBABILITY = Decimal("0.70")

Decision = Literal["ship", "review", "do_not_ship"]
DecisionReason = Literal[
    "negative_net_margin",
    "low_margin_pct",
    "low_delivery_probability",
]

_ZERO = Decimal(0)


def classify_order(
    net_margin: Decimal,
    margin_pct: Decimal,
    delivery_probability: Decimal,
) -> tuple[Decision, list[DecisionReason]]:
    """Clasifica un pedido ya cuantizado; no recalcula montos ni valida rangos."""
    if net_margin < _ZERO:
        return "do_not_ship", ["negative_net_margin"]

    reasons: list[DecisionReason] = []
    if margin_pct < MIN_MARGIN_PCT:
        reasons.append("low_margin_pct")
    if delivery_probability < MIN_DELIVERY_PROBABILITY:
        reasons.append("low_delivery_probability")

    if reasons:
        return "review", reasons
    return "ship", []
