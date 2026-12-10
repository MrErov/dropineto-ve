"""CLI de DropiNeto VE.

Claude usa estos comandos después de leer los datos con el MCP de Dropi:
primero valida el margen, luego genera el dashboard sin PII.
"""

import argparse
import json
import sys
from pathlib import Path

from pydantic import ValidationError

from dropineto.application.audit import append_audit_record, build_audit_record
from dropineto.application.config import load_fiscal_config
from dropineto.application.dashboard import render_dashboard, write_dashboard
from dropineto.application.scenario import evaluate_scenario, load_scenario
from dropineto.domain.fiscal import build_close_draft

DEFAULT_SCENARIO = Path("examples/demo-orders.json")
DEFAULT_FISCAL = Path("config/fiscal-ve-2026.json")
DEFAULT_OUTPUT = Path("artifacts/dashboard.html")
DEFAULT_AUDIT = Path("artifacts/audit.jsonl")


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dropineto",
        description="Motor determinista de rentabilidad para pedidos Dropi.",
    )
    subparsers = parser.add_subparsers(dest="command", required=True)

    margin = subparsers.add_parser("margin", help="Calcula margen por pedido y portafolio.")
    margin.add_argument("--input", required=True, type=Path, help="JSON del escenario.")
    margin.add_argument("--output", type=Path, help="Archivo JSON de salida (opcional).")
    margin.add_argument(
        "--audit", type=Path, default=DEFAULT_AUDIT, help="JSONL de auditoría."
    )

    dashboard = subparsers.add_parser("dashboard", help="Genera el dashboard HTML sin PII.")
    dashboard.add_argument("--input", required=True, type=Path, help="JSON del escenario.")
    dashboard.add_argument("--fiscal", type=Path, default=DEFAULT_FISCAL, help="JSON fiscal.")
    dashboard.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="HTML de salida.")
    dashboard.add_argument(
        "--audit", type=Path, default=DEFAULT_AUDIT, help="JSONL de auditoría."
    )

    demo = subparsers.add_parser("demo", help="Genera el dashboard con el dataset simulado.")
    demo.add_argument("--input", type=Path, default=DEFAULT_SCENARIO)
    demo.add_argument("--fiscal", type=Path, default=DEFAULT_FISCAL)
    demo.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    demo.add_argument("--audit", type=Path, default=DEFAULT_AUDIT)

    return parser


def _payload(evaluation) -> dict:
    return {
        "scenario": {
            "name": evaluation.scenario.name,
            "period": evaluation.scenario.period,
            "currency": evaluation.scenario.currency,
            "simulated": evaluation.scenario.simulated,
            "notes": evaluation.scenario.notes,
        },
        "portfolio": evaluation.portfolio.model_dump(mode="json"),
        "orders": [result.model_dump(mode="json") for result in evaluation.results],
    }


def _write_json(payload: dict, output: Path) -> None:
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def _run_margin(args: argparse.Namespace) -> int:
    evaluation = evaluate_scenario(load_scenario(args.input))
    payload = _payload(evaluation)
    if args.output:
        _write_json(payload, args.output)
    append_audit_record(build_audit_record(evaluation, "margin"), args.audit)
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


def _run_dashboard(args: argparse.Namespace) -> int:
    scenario = load_scenario(args.input)
    fiscal = load_fiscal_config(args.fiscal)
    if fiscal.period != scenario.period:
        raise ValueError(
            f"El período fiscal {fiscal.period} no coincide con el del escenario {scenario.period}."
        )
    if fiscal.profile.currency != scenario.currency:
        raise ValueError(
            "La moneda fiscal no coincide con la del escenario: "
            f"{fiscal.profile.currency} vs {scenario.currency}."
        )

    evaluation = evaluate_scenario(scenario)
    close = build_close_draft(evaluation.portfolio, fiscal.profile, fiscal.period)
    html = render_dashboard(
        evaluation.portfolio,
        close,
        evaluation.results,
        scenario_name=scenario.name,
        period=scenario.period,
        simulated=scenario.simulated,
    )
    destination = write_dashboard(html, args.output)
    action = "demo" if args.command == "demo" else "dashboard"
    append_audit_record(build_audit_record(evaluation, action), args.audit)
    summary = {
        "dashboard": str(destination),
        "period": scenario.period,
        "simulated": scenario.simulated,
        "orders": len(evaluation.results),
        "portfolio": evaluation.portfolio.model_dump(mode="json"),
        "fiscal_total": str(close.total_obligations),
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = _build_parser()
    args = parser.parse_args(argv)
    try:
        if args.command == "margin":
            return _run_margin(args)
        if args.command == "dashboard":
            return _run_dashboard(args)
        if args.command == "demo":
            return _run_dashboard(args)
    except (ValidationError, ValueError, OSError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 2
    parser.error(f"comando desconocido: {args.command}")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
