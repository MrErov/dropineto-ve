"""Registro de auditoría reproducible de cálculos.

Cada ejecución exitosa deja una línea JSONL con inputs saneados, outputs,
supuestos, versión del motor, timestamp UTC y hashes SHA-256. El registro es
evidencia de integridad, no una firma digital.
"""

from __future__ import annotations

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from typing import Literal

from pydantic import BaseModel
from pydantic_core import PydanticSerializationError

from dropineto.application.scenario import ScenarioEvaluation

AuditAction = Literal["margin", "dashboard", "demo"]
type JsonSerializable = dict | list | str | int | bool | None

_ENGINE_VERSION_MISMATCH = "engine_version_mismatch"
_ORDER_COUNT_MISMATCH = "order_count_mismatch"
_ENGINE_VERSION_EMPTY = "engine_version_must_not_be_empty"
_NAIVE_CREATED_AT = "created_at_must_be_timezone_aware"


class AuditRecord(BaseModel):
    audit_id: str
    action: AuditAction
    created_at: datetime
    engine_version: str
    period: str
    simulated: bool
    order_count: int
    inputs: dict
    inputs_hash: str
    outputs: dict
    outputs_hash: str
    assumptions: dict


def canonical_sha256(payload: JsonSerializable) -> str:
    """Hash SHA-256 del JSON canónico (claves ordenadas, sin espacios)."""
    try:
        serialized = json.dumps(
            payload,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        )
    except ValueError as error:
        raise TypeError(str(error)) from error
    return hashlib.sha256(serialized.encode("utf-8")).hexdigest()


def _project_inputs(evaluation: ScenarioEvaluation) -> dict:
    scenario = evaluation.scenario
    orders = []
    for item in scenario.orders:
        order = item.order.model_dump(mode="json")
        fee = item.fee.model_dump(mode="json")
        shipping = item.shipping.model_dump(mode="json")
        returns = item.returns.model_dump(mode="json")
        risk = item.risk.model_dump(mode="json")
        tax = item.tax.model_dump(mode="json")
        orders.append(
            {
                "order_id": order["order_id"],
                "order": {
                    "order_id": order["order_id"],
                    "gross_revenue": order["gross_revenue"],
                    "product_cost": order["product_cost"],
                    "currency": order["currency"],
                },
                "fee": {
                    "dropi_fee": fee["dropi_fee"],
                    "currency": fee["currency"],
                },
                "shipping": {
                    "amount": shipping["amount"],
                    "currency": shipping["currency"],
                },
                "returns": {
                    "handling_cost": returns["handling_cost"],
                    "currency": returns["currency"],
                },
                "risk": {"delivery_probability": risk["delivery_probability"]},
                "tax": {
                    "amount": tax["amount"],
                    "currency": tax["currency"],
                },
            }
        )
    return {
        "period": scenario.period,
        "currency": scenario.currency,
        "simulated": scenario.simulated,
        "orders": orders,
    }


def _project_outputs(evaluation: ScenarioEvaluation) -> dict:
    orders = [
        result.model_dump(mode="json", exclude={"assumptions"})
        for result in evaluation.results
    ]
    try:
        portfolio = evaluation.portfolio.model_dump(mode="json")
    except PydanticSerializationError as error:
        raise TypeError("assumptions_must_be_json_safe") from error
    return {"portfolio": portfolio, "orders": orders}


def build_audit_record(
    evaluation: ScenarioEvaluation,
    action: AuditAction,
    created_at: datetime | None = None,
) -> AuditRecord:
    if created_at is None:
        created_at = datetime.now(UTC)
    if created_at.tzinfo is None or created_at.utcoffset() is None:
        raise ValueError(_NAIVE_CREATED_AT)
    created_at = created_at.astimezone(UTC)

    engine_version = evaluation.portfolio.engine_version
    if not engine_version:
        raise ValueError(_ENGINE_VERSION_EMPTY)
    for result in evaluation.results:
        if result.engine_version != engine_version:
            raise ValueError(_ENGINE_VERSION_MISMATCH)
    if len(evaluation.results) != evaluation.portfolio.order_count:
        raise ValueError(_ORDER_COUNT_MISMATCH)

    inputs = _project_inputs(evaluation)
    outputs = _project_outputs(evaluation)
    inputs_hash = canonical_sha256(inputs)
    outputs_hash = canonical_sha256(outputs)
    audit_id = "aud-" + hashlib.sha256(
        f"{inputs_hash}:{outputs_hash}:{engine_version}:"
        f"{created_at.isoformat()}".encode()
    ).hexdigest()[:16]

    return AuditRecord(
        audit_id=audit_id,
        action=action,
        created_at=created_at,
        engine_version=engine_version,
        period=evaluation.scenario.period,
        simulated=evaluation.scenario.simulated,
        order_count=len(evaluation.results),
        inputs=inputs,
        inputs_hash=inputs_hash,
        outputs=outputs,
        outputs_hash=outputs_hash,
        assumptions=outputs["portfolio"]["assumptions"],
    )


def append_audit_record(record: AuditRecord, path: str | Path) -> Path:
    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    line = (
        json.dumps(record.model_dump(mode="json"), ensure_ascii=False) + "\n"
    )
    with destination.open("a", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    return destination


def verify_audit_record(record: AuditRecord) -> bool:
    try:
        portfolio_assumptions = record.outputs["portfolio"]["assumptions"]
    except (KeyError, TypeError):
        return False
    if record.assumptions != portfolio_assumptions:
        return False
    try:
        return (
            record.inputs_hash == canonical_sha256(record.inputs)
            and record.outputs_hash == canonical_sha256(record.outputs)
        )
    except (TypeError, ValueError):
        return False
