import json
import re
from datetime import UTC, datetime, timedelta, timezone
from decimal import Decimal

import pytest

from dropineto.application.audit import (
    AuditRecord,
    append_audit_record,
    build_audit_record,
    canonical_sha256,
    verify_audit_record,
)
from dropineto.application.scenario import Scenario, evaluate_scenario

CREATED_AT = datetime(2026, 12, 10, 15, 0, tzinfo=UTC)
AUDIT_ID_PATTERN = re.compile(r"^aud-[0-9a-f]{16}$")
HASH_PATTERN = re.compile(r"^[0-9a-f]{64}$")


def scenario_payload(probability="0.60", dropi_fee="10.00") -> dict:
    return {
        "name": "Pedidos de María Pérez",
        "period": "2026-12",
        "currency": "USD",
        "simulated": True,
        "notes": "Llamar a Ana al 0414",
        "orders": [
            {
                "order": {
                    "order_id": "PED-2001",
                    "gross_revenue": "100.00",
                    "product_cost": "30.00",
                    "currency": "USD",
                },
                "fee": {"dropi_fee": dropi_fee, "currency": "USD"},
                "shipping": {
                    "amount": "15.00",
                    "currency": "USD",
                    "carrier": "Servientrega",
                },
                "returns": {"handling_cost": "5.00", "currency": "USD"},
                "risk": {
                    "delivery_probability": probability,
                    "source": "huella de Ana",
                },
                "tax": {
                    "amount": "8.00",
                    "currency": "USD",
                    "source": "cálculo de María",
                },
            }
        ],
    }


def evaluation(probability="0.60", dropi_fee="10.00"):
    scenario = Scenario.model_validate(scenario_payload(probability, dropi_fee))
    return evaluate_scenario(scenario)


def record_for(**kwargs):
    return build_audit_record(evaluation(**kwargs), "margin", created_at=CREATED_AT)


def _all_keys(value):
    if isinstance(value, dict):
        for key, child in value.items():
            yield key
            yield from _all_keys(child)
    elif isinstance(value, list):
        for child in value:
            yield from _all_keys(child)


def test_build_record_metadata_utc_and_identifiers():
    current = evaluation()
    record = build_audit_record(current, "margin", created_at=CREATED_AT)

    assert record.action == "margin"
    assert record.engine_version == "0.3.0"
    assert record.period == "2026-12"
    assert record.simulated is True
    assert record.order_count == 1
    assert record.assumptions == current.portfolio.model_dump(mode="json")["assumptions"]
    assert record.created_at == CREATED_AT
    assert AUDIT_ID_PATTERN.fullmatch(record.audit_id)
    assert HASH_PATTERN.fullmatch(record.inputs_hash)
    assert HASH_PATTERN.fullmatch(record.outputs_hash)
    assert record.inputs["orders"][0]["order_id"] == "PED-2001"
    assert record.outputs["orders"][0]["decision"] == "review"


def test_build_record_converts_aware_datetime_to_utc():
    bogota = datetime(2026, 12, 10, 10, 0, tzinfo=timezone(timedelta(hours=-5)))
    record = build_audit_record(evaluation(), "margin", created_at=bogota)
    utc_record = build_audit_record(evaluation(), "margin", created_at=CREATED_AT)

    assert record.created_at == CREATED_AT
    assert record.created_at.tzinfo is UTC
    assert record.audit_id == utc_record.audit_id


def test_build_record_rejects_naive_datetime():
    with pytest.raises(ValueError, match="created_at_must_be_timezone_aware"):
        build_audit_record(
            evaluation(), "margin", created_at=datetime(2026, 12, 10, 15, 0)
        )


def test_build_record_rejects_engine_version_mismatch():
    base = evaluation()
    mismatched_result = base.results[0].model_copy(update={"engine_version": "0.2.0"})
    mismatched = base.model_copy(update={"results": [mismatched_result]})

    with pytest.raises(ValueError, match="engine_version_mismatch"):
        build_audit_record(mismatched, "margin", created_at=CREATED_AT)


def test_build_record_rejects_order_count_mismatch():
    base = evaluation()
    mismatched = base.model_copy(
        update={"portfolio": base.portfolio.model_copy(update={"order_count": 2})}
    )

    with pytest.raises(ValueError, match="order_count_mismatch"):
        build_audit_record(mismatched, "margin", created_at=CREATED_AT)


def test_inputs_exclude_free_text_and_pii_at_every_level():
    record = record_for()

    assert set(record.inputs) == {"period", "currency", "simulated", "orders"}
    assert not {"name", "notes", "carrier", "source"} & set(_all_keys(record.inputs))

    serialized = record.model_dump_json()
    for pii in ("María", "Ana", "0414"):
        assert pii not in serialized

    order_input = record.inputs["orders"][0]
    assert set(order_input) == {
        "order_id",
        "order",
        "fee",
        "shipping",
        "returns",
        "risk",
        "tax",
    }
    assert set(order_input["order"]) == {
        "order_id",
        "gross_revenue",
        "product_cost",
        "currency",
    }
    assert set(order_input["risk"]) == {"delivery_probability"}


def test_hashes_are_stable_and_sensitive():
    first = build_audit_record(evaluation(), "margin", created_at=CREATED_AT)
    second = build_audit_record(evaluation(), "margin", created_at=CREATED_AT)

    assert first.inputs_hash == second.inputs_hash
    assert first.outputs_hash == second.outputs_hash
    assert first.audit_id == second.audit_id

    changed_fee = build_audit_record(
        evaluation(dropi_fee="11.00"), "margin", created_at=CREATED_AT
    )
    assert changed_fee.inputs_hash != first.inputs_hash
    assert changed_fee.audit_id != first.audit_id

    base = evaluation()
    changed_result = base.results[0].model_copy(update={"decision": "do_not_ship"})
    changed_decision = build_audit_record(
        base.model_copy(update={"results": [changed_result]}),
        "margin",
        created_at=CREATED_AT,
    )
    assert changed_decision.inputs_hash == first.inputs_hash
    assert changed_decision.outputs_hash != first.outputs_hash
    assert changed_decision.audit_id != first.audit_id


def test_canonical_sha256_ignores_key_order_and_rejects_non_json_values():
    assert canonical_sha256({"b": 1, "a": 2}) == canonical_sha256({"a": 2, "b": 1})
    assert HASH_PATTERN.fullmatch(canonical_sha256({"a": 1}))

    with pytest.raises(TypeError):
        canonical_sha256({"amount": Decimal("1.00")})
    with pytest.raises(TypeError):
        canonical_sha256({"amount": float("nan")})


def test_build_record_rejects_non_json_safe_assumptions():
    base = evaluation()
    bad_portfolio = base.portfolio.model_copy(
        update={"assumptions": {"bad": object()}}
    )

    with pytest.raises(TypeError):
        build_audit_record(
            base.model_copy(update={"portfolio": bad_portfolio}),
            "margin",
            created_at=CREATED_AT,
        )


def test_append_creates_directories_and_preserves_previous_lines(tmp_path):
    path = tmp_path / "tmp" / "auditoria" / "nested" / "audit.jsonl"
    first = build_audit_record(evaluation(), "margin", created_at=CREATED_AT)
    second = build_audit_record(evaluation(), "dashboard", created_at=CREATED_AT)

    assert append_audit_record(first, path) == path
    first_line = path.read_bytes().splitlines()[0]
    assert append_audit_record(second, path) == path

    raw = path.read_bytes()
    assert raw.count(b"\n") == 2
    assert b"\r" not in raw
    lines = raw.decode("utf-8").splitlines()
    assert len(lines) == 2
    assert raw.splitlines()[0] == first_line

    for line in lines:
        json.loads(line)
        parsed = AuditRecord.model_validate_json(line)
        assert AUDIT_ID_PATTERN.fullmatch(parsed.audit_id)


def test_verify_detects_input_output_and_assumption_mutations():
    record = build_audit_record(evaluation(), "margin", created_at=CREATED_AT)
    assert verify_audit_record(record) is True

    payload = record.model_dump(mode="json")
    payload["inputs"]["orders"][0]["fee"]["dropi_fee"] = "999.00"
    assert verify_audit_record(AuditRecord.model_validate(payload)) is False

    payload = record.model_dump(mode="json")
    payload["outputs"]["orders"][0]["net_margin"] = "999.00"
    assert verify_audit_record(AuditRecord.model_validate(payload)) is False

    payload = record.model_dump(mode="json")
    payload["assumptions"]["min_margin_pct"] = "0.99"
    assert verify_audit_record(AuditRecord.model_validate(payload)) is False
