"""Dashboard HTML autocontenido, sin PII y sin dependencias de red."""

from datetime import date, datetime
from decimal import ROUND_HALF_UP, Decimal
from importlib.resources import files
from pathlib import Path

from jinja2 import Environment, select_autoescape
from pydantic import BaseModel, ConfigDict

from dropineto.domain.engine import ENGINE_VERSION
from dropineto.domain.fiscal import CloseDraft
from dropineto.domain.models import MarginResult, PortfolioMargin

_MONEY = Decimal("0.01")
_ZERO = Decimal(0)
_MIN_MARGIN_PCT = Decimal("0.20")
_MIN_DELIVERY_PROBABILITY = Decimal("0.70")


class OrderView(BaseModel):
    model_config = ConfigDict(frozen=True)

    order_id: str
    gross_revenue: Decimal
    operating_costs: Decimal
    expected_return_loss: Decimal
    taxes: Decimal
    net_margin: Decimal
    margin_pct: Decimal
    delivery_probability: Decimal
    improved_delivery_probability: Decimal
    avoidable_return_loss: Decimal
    decision: str
    decision_class: str


def _money(value: Decimal) -> Decimal:
    return value.quantize(_MONEY, rounding=ROUND_HALF_UP)


def decide_order(result: MarginResult, delivery_probability: Decimal) -> tuple[str, str]:
    """Política de demo, explícita y ajustable; no es una recomendación legal."""
    if result.net_margin < _ZERO:
        return "No despachar", "danger"
    if result.margin_pct < _MIN_MARGIN_PCT or delivery_probability < _MIN_DELIVERY_PROBABILITY:
        return "Revisar", "warn"
    return "Despachar", "ok"


def build_order_views(results: list[MarginResult]) -> list[OrderView]:
    views = []
    for result in results:
        probability = Decimal(str(result.assumptions["delivery_probability"]))
        decision, decision_class = decide_order(result, probability)
        operating_costs = _money(result.product_cost + result.dropi_fee + result.shipping_cost)
        views.append(
            OrderView(
                order_id=result.order_id,
                gross_revenue=result.gross_revenue,
                operating_costs=operating_costs,
                expected_return_loss=result.expected_return_loss,
                taxes=result.taxes,
                net_margin=result.net_margin,
                margin_pct=result.margin_pct,
                delivery_probability=probability,
                improved_delivery_probability=result.improved_delivery_probability,
                avoidable_return_loss=result.avoidable_return_loss,
                decision=decision,
                decision_class=decision_class,
            )
        )
    return views


def _format_money(value: object) -> str:
    formatted = f"{Decimal(str(value)):,.2f}"
    return formatted.translate(str.maketrans({",": ".", ".": ","}))


def _format_pct(value: object) -> str:
    return f"{Decimal(str(value)) * 100:.1f}%".replace(".", ",")


def _format_date(value: object) -> str:
    if isinstance(value, datetime):
        return value.strftime("%d/%m/%Y %H:%M")
    if isinstance(value, date):
        return value.strftime("%d/%m/%Y")
    return str(value)


def _environment() -> Environment:
    env = Environment(autoescape=select_autoescape(["html", "xml"]))
    env.filters["money"] = _format_money
    env.filters["pct"] = _format_pct
    env.filters["date_es"] = _format_date
    return env


def _template_source() -> str:
    return files("dropineto").joinpath("templates/dashboard.html.j2").read_text(encoding="utf-8")


def render_dashboard(
    portfolio: PortfolioMargin,
    fiscal: CloseDraft,
    results: list[MarginResult],
    *,
    scenario_name: str,
    period: str,
    simulated: bool,
    generated_at: datetime | None = None,
) -> str:
    """Renderiza el dashboard; todo dato se escapa con autoescape de Jinja."""
    orders = build_order_views(results)
    counts = {"Despachar": 0, "Revisar": 0, "No despachar": 0}
    for order in orders:
        counts[order.decision] += 1

    template = _environment().from_string(_template_source())
    return template.render(
        portfolio=portfolio,
        fiscal=fiscal,
        orders=orders,
        scenario_name=scenario_name,
        period=period,
        simulated=simulated,
        generated_at=generated_at or datetime.now(),
        engine_version=ENGINE_VERSION,
        counts=counts,
        risk_count=sum(
            1 for order in orders if order.delivery_probability < _MIN_DELIVERY_PROBABILITY
        ),
        min_margin_pct=_MIN_MARGIN_PCT,
        min_delivery_probability=_MIN_DELIVERY_PROBABILITY,
    )


def write_dashboard(html: str, path: str | Path) -> Path:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(html, encoding="utf-8")
    return destination
