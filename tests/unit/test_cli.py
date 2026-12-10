import json
from pathlib import Path

from dropineto.cli import main


def scenario_payload(probability="0.60") -> dict:
    return {
        "name": "Escenario CLI",
        "period": "2026-12",
        "currency": "USD",
        "simulated": True,
        "orders": [
            {
                "order": {
                    "order_id": "PED-2001",
                    "gross_revenue": "100.00",
                    "product_cost": "30.00",
                    "currency": "USD",
                },
                "fee": {"dropi_fee": "10.00", "currency": "USD"},
                "shipping": {"amount": "15.00", "currency": "USD", "carrier": "Servientrega"},
                "returns": {"handling_cost": "5.00", "currency": "USD"},
                "risk": {
                    "delivery_probability": probability,
                    "source": "dropi-mcp-buyer-footprint",
                },
                "tax": {"amount": "8.00", "currency": "USD", "source": "manual"},
            }
        ],
    }


def fiscal_payload(period="2026-12") -> dict:
    return {
        "period": period,
        "profile": {
            "country": "VE",
            "currency": "USD",
            "prices_include_iva": True,
            "iva_rate": "0.16",
            "islr_rate": "0.34",
            "municipal_rate": "0.005",
            "iva_withholding_rate": "0.0",
            "source": "config de prueba",
            "valid_from": "2026-12-01",
            "obligations": [
                {"kind": "IVA", "due_date": "2027-01-15", "source": "calendario IVA"},
                {
                    "kind": "Municipal",
                    "due_date": "2027-01-10",
                    "source": "calendario municipal",
                },
                {"kind": "ISLR", "due_date": "2027-03-31", "source": "calendario ISLR"},
            ],
        },
    }


def write_json(path: Path, payload: dict) -> Path:
    path.write_text(json.dumps(payload), encoding="utf-8")
    return path


def test_margin_command_prints_and_writes_json(tmp_path, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload())
    output_path = tmp_path / "margin.json"

    code = main(["margin", "--input", str(scenario_path), "--output", str(output_path)])

    assert code == 0
    output = json.loads(capsys.readouterr().out)
    assert output["portfolio"]["total_revenue"] == "100.00"
    assert output["portfolio"]["total_net_margin"] == "35.00"
    assert output["orders"][0]["margin_pct"] == "0.3500"
    assert output["orders"][0]["decision"] == "review"
    assert output["orders"][0]["decision_reasons"] == ["low_delivery_probability"]
    assert output["portfolio"]["engine_version"] == "0.3.0"
    assert output["portfolio"]["assumptions"]["min_margin_pct"] == "0.20"
    assert output["portfolio"]["assumptions"]["min_delivery_probability"] == "0.70"
    assert json.loads(output_path.read_text(encoding="utf-8")) == output


def test_dashboard_command_writes_html(tmp_path, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload())
    fiscal_path = write_json(tmp_path / "fiscal.json", fiscal_payload())
    output_path = tmp_path / "dashboard.html"

    code = main(
        [
            "dashboard",
            "--input",
            str(scenario_path),
            "--fiscal",
            str(fiscal_path),
            "--output",
            str(output_path),
        ]
    )

    assert code == 0
    summary = json.loads(capsys.readouterr().out)
    assert summary["orders"] == 1
    assert summary["simulated"] is True
    assert summary["fiscal_total"] == "26.19"
    html = output_path.read_text(encoding="utf-8")
    assert "PED-2001" in html
    assert "Datos simulados" in html


def test_dashboard_rejects_period_mismatch(tmp_path, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload())
    fiscal_path = write_json(tmp_path / "fiscal.json", fiscal_payload(period="2026-11"))

    code = main(
        [
            "dashboard",
            "--input",
            str(scenario_path),
            "--fiscal",
            str(fiscal_path),
            "--output",
            str(tmp_path / "dashboard.html"),
        ]
    )

    assert code == 2
    assert "no coincide" in capsys.readouterr().err


def test_invalid_scenario_returns_clean_error(tmp_path, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload(probability="1.20"))

    code = main(["margin", "--input", str(scenario_path)])

    assert code == 2
    assert "delivery_probability" in capsys.readouterr().err
