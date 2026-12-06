"""Carga y evaluación de escenarios de pedidos.

Un escenario es la frontera entre los datos que Claude obtiene del MCP y el
motor determinista. El JSON no admite campos extra: cualquier PII se rechaza
en la validación antes de llegar al cálculo o al dashboard.
"""

from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field

from dropineto.domain.engine import calculate_margin, calculate_portfolio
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


class _Model(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class OrderScenario(_Model):
    order: NormalizedOrder
    fee: FeeProfile
    shipping: ShippingCost
    returns: ReturnPolicy
    risk: BuyerRisk
    tax: TaxEstimate


class Scenario(_Model):
    name: str = Field(min_length=1)
    period: str = Field(pattern=r"^\d{4}-\d{2}$")
    currency: str = Field(min_length=3, max_length=3)
    simulated: bool
    notes: str = ""
    orders: list[OrderScenario] = Field(min_length=1)


class ScenarioEvaluation(_Model):
    scenario: Scenario
    results: list[MarginResult]
    portfolio: PortfolioMargin


def load_scenario(path: str | Path) -> Scenario:
    return Scenario.model_validate_json(Path(path).read_text(encoding="utf-8"))


def evaluate_scenario(scenario: Scenario) -> ScenarioEvaluation:
    results = [
        calculate_margin(
            item.order,
            item.fee,
            item.shipping,
            item.returns,
            item.risk,
            item.tax,
        )
        for item in scenario.orders
    ]
    portfolio = calculate_portfolio(results)
    return ScenarioEvaluation(scenario=scenario, results=results, portfolio=portfolio)
