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


def read_audit_records(path: Path) -> list[dict]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def test_margin_command_prints_and_writes_json(tmp_path, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload())
    output_path = tmp_path / "margin.json"

    code = main(
        [
            "margin",
            "--input",
            str(scenario_path),
            "--output",
            str(output_path),
            "--audit",
            str(tmp_path / "audit.jsonl"),
        ]
    )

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


def test_margin_command_appends_audit_record(tmp_path, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload())
    audit_path = tmp_path / "audit.jsonl"

    code = main(
        [
            "margin",
            "--input",
            str(scenario_path),
            "--audit",
            str(audit_path),
        ]
    )

    assert code == 0
    output = json.loads(capsys.readouterr().out)
    assert "audit" not in output
    assert "audit_id" not in output

    records = read_audit_records(audit_path)
    assert len(records) == 1
    assert records[0]["action"] == "margin"
    assert records[0]["simulated"] is True
    assert records[0]["order_count"] == 1
    assert records[0]["inputs"]["orders"][0]["order_id"] == "PED-2001"
    assert records[0]["outputs"]["orders"][0]["decision"] == "review"


def test_margin_without_audit_uses_default_path(tmp_path, monkeypatch, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload())
    monkeypatch.chdir(tmp_path)

    code = main(["margin", "--input", str(scenario_path)])

    assert code == 0
    capsys.readouterr()
    default_audit = tmp_path / "artifacts" / "audit.jsonl"
    assert default_audit.exists()
    assert len(read_audit_records(default_audit)) == 1


def test_invalid_scenario_returns_clean_error_and_writes_no_audit(tmp_path, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload(probability="1.20"))
    audit_path = tmp_path / "audit.jsonl"

    code = main(
        [
            "margin",
            "--input",
            str(scenario_path),
            "--audit",
            str(audit_path),
        ]
    )

    assert code == 2
    assert "delivery_probability" in capsys.readouterr().err
    assert not audit_path.exists()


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
            "--audit",
            str(tmp_path / "audit.jsonl"),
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


def test_dashboard_command_appends_audit_record(tmp_path, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload())
    fiscal_path = write_json(tmp_path / "fiscal.json", fiscal_payload())
    audit_path = tmp_path / "audit.jsonl"

    code = main(
        [
            "dashboard",
            "--input",
            str(scenario_path),
            "--fiscal",
            str(fiscal_path),
            "--output",
            str(tmp_path / "dashboard.html"),
            "--audit",
            str(audit_path),
        ]
    )

    assert code == 0
    capsys.readouterr()
    records = read_audit_records(audit_path)
    assert len(records) == 1
    assert records[0]["action"] == "dashboard"
    assert records[0]["simulated"] is True
    assert records[0]["order_count"] == 1


def test_demo_command_appends_audit_record(tmp_path, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload())
    fiscal_path = write_json(tmp_path / "fiscal.json", fiscal_payload())
    audit_path = tmp_path / "audit.jsonl"

    code = main(
        [
            "demo",
            "--input",
            str(scenario_path),
            "--fiscal",
            str(fiscal_path),
            "--output",
            str(tmp_path / "demo.html"),
            "--audit",
            str(audit_path),
        ]
    )

    assert code == 0
    capsys.readouterr()
    records = read_audit_records(audit_path)
    assert len(records) == 1
    assert records[0]["action"] == "demo"
    assert records[0]["simulated"] is True


def test_dashboard_html_is_unchanged_by_audit(tmp_path, monkeypatch, capsys):
    scenario_path = write_json(tmp_path / "scenario.json", scenario_payload())
    fiscal_path = write_json(tmp_path / "fiscal.json", fiscal_payload())
    without_audit = tmp_path / "without.html"
    with_audit = tmp_path / "with.html"
    monkeypatch.chdir(tmp_path)

    assert (
        main(
            [
                "dashboard",
                "--input",
                str(scenario_path),
                "--fiscal",
                str(fiscal_path),
                "--output",
                str(without_audit),
            ]
        )
        == 0
    )
    assert (
        main(
            [
                "dashboard",
                "--input",
                str(scenario_path),
                "--fiscal",
                str(fiscal_path),
                "--output",
                str(with_audit),
                "--audit",
                str(tmp_path / "audit.jsonl"),
            ]
        )
        == 0
    )
    capsys.readouterr()

    def comparable(path: Path) -> str:
        return "\n".join(
            line
            for line in path.read_text(encoding="utf-8").splitlines()
            if "generado" not in line
        )

    assert comparable(without_audit) == comparable(with_audit)
    html = with_audit.read_text(encoding="utf-8")
    assert "audit_id" not in html
    assert "inputs_hash" not in html
    assert "outputs_hash" not in html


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
            "--audit",
            str(tmp_path / "audit.jsonl"),
        ]
    )

    assert code == 2
    assert "no coincide" in capsys.readouterr().err
