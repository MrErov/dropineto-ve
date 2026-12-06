"""Cierre fiscal referencial para Venezuela.

El motor no declara impuestos: calcula un borrador con parámetros
configurables, fuente y fecha de vigencia. Cada cifra es una estimación que el
contador debe revisar antes de presentar cualquier declaración.
"""

from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from dropineto.domain.models import PortfolioMargin

_MONEY = Decimal("0.01")
_ZERO = Decimal(0)


class _Model(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")


class ObligationTemplate(_Model):
    kind: Literal["IVA", "ISLR", "Municipal"]
    due_date: date
    source: str = Field(min_length=1)


class TaxProfile(_Model):
    country: str = "VE"
    currency: str = Field(min_length=3, max_length=3)
    prices_include_iva: bool = True
    iva_rate: Decimal = Field(ge=0, le=1)
    islr_rate: Decimal = Field(ge=0, le=1)
    municipal_rate: Decimal = Field(ge=0, le=1)
    iva_withholding_rate: Decimal = Field(ge=0, le=1)
    source: str = Field(min_length=1)
    valid_from: date
    obligations: list[ObligationTemplate] = Field(min_length=1)


class FiscalConfig(_Model):
    period: str = Field(pattern=r"^\d{4}-\d{2}$")
    profile: TaxProfile


class FiscalObligation(_Model):
    kind: str
    period: str
    due_date: date
    estimated_amount: Decimal
    status: str = "borrador"
    source: str


class FiscalCalendar(_Model):
    period: str
    obligations: list[FiscalObligation]


class CloseDraft(_Model):
    period: str
    currency: str
    sales: Decimal
    net_margin: Decimal
    iva_output: Decimal
    iva_withholding: Decimal
    islr_estimate: Decimal
    municipal_estimate: Decimal
    total_obligations: Decimal
    obligations: list[FiscalObligation]
    assumptions: list[str]
    disclaimer: str


def _money(value: Decimal) -> Decimal:
    return value.quantize(_MONEY, rounding=ROUND_HALF_UP)


def _rate_label(rate: Decimal) -> str:
    return f"{rate * 100:.2f}".rstrip("0").rstrip(".") + "%"


def _iva_output(sales: Decimal, profile: TaxProfile) -> Decimal:
    if sales == _ZERO:
        return _money(_ZERO)
    if profile.prices_include_iva:
        return _money(sales - sales / (Decimal(1) + profile.iva_rate))
    return _money(sales * profile.iva_rate)


def build_fiscal_calendar(
    portfolio: PortfolioMargin,
    profile: TaxProfile,
    period: str,
) -> FiscalCalendar:
    """Construye obligaciones referenciales con montos estimados."""
    sales = _money(portfolio.total_revenue)
    net_margin = _money(portfolio.total_net_margin)
    iva_output = _iva_output(sales, profile)
    islr_estimate = _money(max(net_margin, _ZERO) * profile.islr_rate)
    municipal_estimate = _money(sales * profile.municipal_rate)

    amounts = {
        "IVA": iva_output,
        "ISLR": islr_estimate,
        "Municipal": municipal_estimate,
    }
    obligations = [
        FiscalObligation(
            kind=template.kind,
            period=period,
            due_date=template.due_date,
            estimated_amount=amounts[template.kind],
            source=template.source,
        )
        for template in profile.obligations
    ]
    return FiscalCalendar(period=period, obligations=obligations)


def build_close_draft(
    portfolio: PortfolioMargin,
    profile: TaxProfile,
    period: str,
) -> CloseDraft:
    """Borrador de cierre mensual; nunca presenta ni paga impuestos."""
    calendar = build_fiscal_calendar(portfolio, profile, period)
    sales = _money(portfolio.total_revenue)
    net_margin = _money(portfolio.total_net_margin)
    iva_output = _iva_output(sales, profile)
    iva_withholding = _money(iva_output * profile.iva_withholding_rate)
    islr_estimate = _money(max(net_margin, _ZERO) * profile.islr_rate)
    municipal_estimate = _money(sales * profile.municipal_rate)
    total = _money(sum((item.estimated_amount for item in calendar.obligations), _ZERO))

    iva_mode = "incluido en el precio" if profile.prices_include_iva else "agregado al precio"
    assumptions = [
        f"IVA {_rate_label(profile.iva_rate)} {iva_mode}.",
        f"ISLR estimado {_rate_label(profile.islr_rate)} sobre margen neto positivo.",
        f"Municipal estimado {_rate_label(profile.municipal_rate)} sobre ventas.",
        f"Retención de IVA asumida: {_rate_label(profile.iva_withholding_rate)}.",
        f"Fuente de parámetros: {profile.source}",
        f"Vigente desde: {profile.valid_from.isoformat()}.",
    ]

    return CloseDraft(
        period=period,
        currency=profile.currency,
        sales=sales,
        net_margin=net_margin,
        iva_output=iva_output,
        iva_withholding=iva_withholding,
        islr_estimate=islr_estimate,
        municipal_estimate=municipal_estimate,
        total_obligations=total,
        obligations=calendar.obligations,
        assumptions=assumptions,
        disclaimer=(
            "Borrador referencial para revisión contable. No es una declaración, "
            "no sustituye al SENIAT ni a la alcaldía, y las tasas deben confirmarse "
            "con un contador antes de presentar."
        ),
    )
