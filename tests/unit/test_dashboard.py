from decimal import Decimal

import pytest
from pydantic import ValidationError

from dropineto.application.dashboard import build_order_views, render_dashboard
from dropineto.application.scenario import Scenario, evaluate_scenario
from dropineto.domain.fiscal import ObligationTemplate, TaxProfile, build_close_draft


def make_scenario(order_id="PED-1001", **overrides) -> Scenario:
    order_data = {
        "order": {
            "order_id": order_id,
            "gross_revenue": overrides.get("revenue", "120.00"),
            "product_cost": overrides.get("cost", "45.00"),
            "currency": "USD",
        },
        "fee": {"dropi_fee": overrides.get("fee", "12.00"), "currency": "USD"},
        "shipping": {
            "amount": overrides.get("shipping", "20.00"),
            "currency": "USD",
            "carrier": "Servientrega",
        },
        "returns": {"handling_cost": overrides.get("handling", "6.00"), "currency": "USD"},
        "risk": {
            "delivery_probability": overrides.get("probability", "0.25"),
            "source": "dropi-mcp-buyer-footprint",
        },
        "tax": {
            "amount": overrides.get("tax", "4.00"),
            "currency": "USD",
            "source": "provisión ISLR/municipal",
        },
    }
    return Scenario.model_validate(
        {
            "name": "Escenario de prueba",
            "period": "2026-12",
            "currency": "USD",
            "simulated": True,
            "orders": [order_data],
        }
    )


def make_profile() -> TaxProfile:
    return TaxProfile(
        currency="USD",
        iva_rate=Decimal("0.16"),
        islr_rate=Decimal("0.34"),
        municipal_rate=Decimal("0.005"),
        iva_withholding_rate=Decimal("0.0"),
        source="config de prueba",
        valid_from="2026-12-01",
        obligations=[
            ObligationTemplate(kind="IVA", due_date="2027-01-15", source="calendario IVA"),
            ObligationTemplate(
                kind="Municipal", due_date="2027-01-10", source="calendario municipal"
            ),
            ObligationTemplate(kind="ISLR", due_date="2027-03-31", source="calendario ISLR"),
        ],
    )


def render_one(scenario: Scenario) -> str:
    evaluation = evaluate_scenario(scenario)
    close = build_close_draft(evaluation.portfolio, make_profile(), scenario.period)
    return render_dashboard(
        evaluation.portfolio,
        close,
        evaluation.results,
        scenario_name=scenario.name,
        period=scenario.period,
        simulated=scenario.simulated,
    )


def test_dashboard_contains_core_sections_and_disclaimer():
    html = render_one(make_scenario())

    assert "DropiNeto VE" in html
    assert "Datos simulados" in html
    assert "Sin PII" in html
    assert "Pedidos del período" in html
    assert "Cierre fiscal" in html
    assert "No es una declaración" in html
    assert "PED-1001" in html


def test_loss_order_is_not_shipped_and_good_order_is_shipped():
    # Pérdida: costo muy alto → margen negativo
    loss = evaluate_scenario(make_scenario(revenue="50.00", cost="60.00", probability="0.25"))
    good = evaluate_scenario(
        make_scenario(order_id="PED-1002", probability="0.90", revenue="90.00", cost="25.00")
    )

    assert build_order_views(loss.results)[0].decision == "No despachar"
    assert build_order_views(good.results)[0].decision == "Despachar"


def test_marginal_order_is_reviewed():
    # Marginal: margen positivo pero baja probabilidad de entrega
    evaluation = evaluate_scenario(make_scenario(probability="0.50"))
    view = build_order_views(evaluation.results)[0]

    assert view.net_margin >= 0
    assert view.decision == "Revisar"


def test_order_id_is_html_escaped():
    html = render_one(make_scenario(order_id="<script>alert(1)</script>"))

    assert "<script>alert(1)</script>" not in html
    assert "&lt;script&gt;alert(1)&lt;/script&gt;" in html


def test_dashboard_is_offline_and_has_no_external_assets():
    html = render_one(make_scenario())

    assert "http://" not in html
    assert "https://" not in html
    assert "<script" not in html.lower()


def test_scenario_rejects_pii_fields():
    data = make_scenario().model_dump(mode="json")
    data["orders"][0]["buyer_name"] = "Ana Pérez"

    with pytest.raises(ValidationError):
        Scenario.model_validate(data)


def test_dashboard_does_not_render_pii_values():
    html = render_one(make_scenario())

    assert "Ana Pérez" not in html
    assert "0414" not in html
    assert "@example.com" not in html


def test_us006_order_view_exposes_avoidable_loss_scenario():
    evaluation = evaluate_scenario(make_scenario(probability="0.25", handling="6.00"))

    view = build_order_views(evaluation.results)[0]

    assert view.improved_delivery_probability == Decimal("0.3500")
    assert view.avoidable_return_loss == Decimal("0.60")
    assert evaluation.portfolio.total_avoidable_return_loss == Decimal("0.60")


def test_us006_dashboard_explains_avoidable_loss_is_not_guaranteed():
    html = render_one(make_scenario(probability="0.25", handling="6.00"))

    assert "Pérdida evitable estimada" in html
    assert "$ 0,60" in html
    assert "+10 puntos" in html
    assert "tope 95%" in html
    assert "no es un ahorro garantizado" in html


@pytest.mark.parametrize(
    ("code", "label", "css_class"),
    [
        ("ship", "Despachar", "ok"),
        ("review", "Revisar", "warn"),
        ("do_not_ship", "No despachar", "danger"),
    ],
)
def test_us007_order_view_translates_engine_decision(code, label, css_class):
    """US-007 T-8: el dashboard traduce el código del motor, no recalcula umbrales."""
    evaluation = evaluate_scenario(
        make_scenario(probability="0.90", revenue="90.00", cost="25.00")
    )
    result = evaluation.results[0].model_copy(
        update={"decision": code, "decision_reasons": []}
    )

    view = build_order_views([result])[0]

    assert view.decision == label
    assert view.decision_class == css_class


def test_us007_dashboard_footer_shows_policy_and_engine_version():
    """US-007 T-9: pie con umbrales del motor y versión 0.3.0; montos intactos."""
    html = render_one(make_scenario(probability="0.60"))

    assert "motor determinista v0.3.0" in html
    assert "20,0%" in html
    assert "70,0%" in html
    assert "<strong>$ 36,60</strong>" in html
    assert "Revisar" in html
