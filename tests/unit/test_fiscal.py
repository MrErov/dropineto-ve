from datetime import date
from decimal import Decimal

import pytest
from pydantic import ValidationError

from dropineto.domain.fiscal import (
    ObligationTemplate,
    TaxProfile,
    build_close_draft,
    build_fiscal_calendar,
)
from dropineto.domain.models import PortfolioMargin


def make_portfolio(revenue="100.00", net="20.00") -> PortfolioMargin:
    return PortfolioMargin(
        total_revenue=Decimal(revenue),
        total_net_margin=Decimal(net),
        total_avoidable_return_loss=Decimal("0.00"),
        margin_pct=Decimal("0.2000"),
        order_count=2,
        engine_version="0.3.0",
        assumptions={"order_count": 2},
    )


def make_profile(**overrides) -> TaxProfile:
    data = {
        "country": "VE",
        "currency": "USD",
        "prices_include_iva": True,
        "iva_rate": Decimal("0.16"),
        "islr_rate": Decimal("0.34"),
        "municipal_rate": Decimal("0.005"),
        "iva_withholding_rate": Decimal("0.0"),
        "source": "config de prueba",
        "valid_from": date(2026, 12, 1),
        "obligations": [
            ObligationTemplate(kind="IVA", due_date=date(2027, 1, 15), source="calendario IVA"),
            ObligationTemplate(
                kind="Municipal", due_date=date(2027, 1, 10), source="calendario municipal"
            ),
            ObligationTemplate(kind="ISLR", due_date=date(2027, 3, 31), source="calendario ISLR"),
        ],
    }
    data.update(overrides)
    return TaxProfile(**data)


def test_iva_included_in_price_is_extracted_from_sales():
    draft = build_close_draft(make_portfolio(), make_profile(), "2026-12")

    assert draft.sales == Decimal("100.00")
    assert draft.iva_output == Decimal("13.79")
    assert draft.islr_estimate == Decimal("6.80")
    assert draft.municipal_estimate == Decimal("0.50")
    assert draft.total_obligations == Decimal("21.09")


def test_iva_added_to_price_when_not_included():
    draft = build_close_draft(
        make_portfolio(),
        make_profile(prices_include_iva=False),
        "2026-12",
    )

    assert draft.iva_output == Decimal("16.00")
    assert draft.total_obligations == Decimal("23.30")


def test_islr_does_not_go_negative_with_losses():
    draft = build_close_draft(make_portfolio(net="-50.00"), make_profile(), "2026-12")

    assert draft.islr_estimate == Decimal("0.00")
    assert draft.iva_output == Decimal("13.79")
    assert draft.total_obligations == Decimal("14.29")


def test_empty_portfolio_returns_zero_obligations():
    draft = build_close_draft(
        make_portfolio(revenue="0.00", net="0.00"),
        make_profile(),
        "2026-12",
    )

    assert draft.sales == Decimal("0.00")
    assert draft.total_obligations == Decimal("0.00")
    assert all(item.estimated_amount == Decimal("0.00") for item in draft.obligations)


def test_iva_withholding_is_reported_separately():
    draft = build_close_draft(
        make_portfolio(),
        make_profile(iva_withholding_rate=Decimal("0.75")),
        "2026-12",
    )

    assert draft.iva_withholding == Decimal("10.34")
    assert draft.total_obligations == Decimal("21.09")


def test_calendar_keeps_due_dates_and_sources():
    calendar = build_fiscal_calendar(make_portfolio(), make_profile(), "2026-12")

    assert [item.kind for item in calendar.obligations] == ["IVA", "Municipal", "ISLR"]
    assert calendar.obligations[0].due_date == date(2027, 1, 15)
    assert calendar.obligations[0].status == "borrador"
    assert calendar.obligations[0].source == "calendario IVA"


def test_rates_are_validated():
    with pytest.raises(ValidationError):
        make_profile(iva_rate=Decimal("1.20"))

    with pytest.raises(ValidationError):
        make_profile(municipal_rate=Decimal("-0.10"))
