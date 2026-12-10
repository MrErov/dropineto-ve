# CONTEXT: audit

## Purpose

Leave an append-only, reproducible record of every deterministic calculation so the
dropshipper, the accountant and the jury can trace which sanitized inputs, assumptions and
engine version produced a result, without storing buyer PII.

## Responsibilities

- Build one `AuditRecord` per successful `margin`, `dashboard` or `demo` run.
- Store the sanitized calculation inputs, the engine outputs, the portfolio assumptions,
  the engine version and an aware UTC timestamp.
- Compute SHA-256 hashes over canonical JSON for integrity checks.
- Append records as JSON Lines, creating parent directories when needed.
- Verify a record by recomputing its input and output hashes.

## Public interface

```python
# src/dropineto/application/audit.py
AuditAction = Literal["margin", "dashboard", "demo"]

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

canonical_sha256(payload: JsonSerializable) -> str
build_audit_record(evaluation, action, created_at=None) -> AuditRecord
append_audit_record(record, path) -> Path
verify_audit_record(record) -> bool
```

`engine_version` is copied from `evaluation.portfolio.engine_version`; every `MarginResult`
in `evaluation.results` must share it, otherwise `ValueError("engine_version_mismatch")`.
`order_count` is `len(evaluation.results)`; if it differs from `portfolio.order_count`,
`ValueError("order_count_mismatch")`. `JsonSerializable` is
`dict | list | str | int | bool | None`; non-serializable values raise `TypeError`.
`MarginResult` is serialized in full through `model_dump(mode="json")` (including
`order_id`, `net_margin`, `decision`, `engine_version` and `assumptions`);
`PortfolioMargin` is serialized in full (including `engine_version`, `order_count` and
`assumptions`). The exact field set is the US-007 model; changing it requires a new
`engine_version`, so `outputs_hash` is reproducible per version.

## Sanitized inputs

`inputs` contains only calculation data:

```text
period, currency, simulated
orders[].order:   order_id, gross_revenue, product_cost, currency
orders[].fee:     dropi_fee, currency
orders[].shipping: amount, currency
orders[].returns: handling_cost, currency
orders[].risk:    delivery_probability
orders[].tax:     amount, currency
```

Each sub-dict is built with `model_dump(mode="json")` from `NormalizedOrder`, `FeeProfile`,
`ShippingCost`, `ReturnPolicy`, `BuyerRisk` and `TaxEstimate`, filtered to the keys above.

It excludes `name`, `notes`, `carrier`, `risk.source` and `tax.source`. Those values are
free text and do not affect the engine. The scenario contract rejects unknown buyer fields;
scenario `name`/`notes` and the `source` fields are free text and may contain PII, so they are
never projected into audit inputs.

`Scenario.period` is validated with `^\d{4}-\d{2}$`; invalid periods are rejected before
evaluation, so `build_audit_record` always receives a valid period.

## Outputs and assumptions

```text
outputs = {
  "portfolio": PortfolioMargin.model_dump(mode="json"),   # includes assumptions
  "orders": [MarginResult.model_dump(mode="json") without "assumptions"]
}
assumptions = PortfolioMargin.assumptions  # JSON-safe copy
```

Because `portfolio` includes `assumptions`, `outputs_hash` covers the assumptions. The
record-level `assumptions` field is a copy for readability; `verify_audit_record` requires it
to equal `outputs["portfolio"]["assumptions"]`, so mutating the copy is detected.

Decimal values become strings through Pydantic JSON mode. Order-level assumptions are
excluded because they carry free-text `tax_source`; portfolio assumptions carry the policy
thresholds, improvement and cap. If assumptions are not JSON-safe, `canonical_sha256` raises
`TypeError`.

## Hashing and IDs

- `canonical_sha256(payload)` = SHA-256 over UTF-8 bytes of
  `json.dumps(payload, sort_keys=True, separators=(",", ":"), ensure_ascii=False)`.
  Non-JSON-serializable payloads raise `TypeError`.
- `inputs_hash` and `outputs_hash` are 64 lowercase hex characters.
- `audit_id = "aud-" + sha256("{inputs_hash}:{outputs_hash}:{engine_version}:{created_at.astimezone(timezone.utc).isoformat()}")[:16]`
  (Python 3.12, `+00:00` suffix).
- `created_at` must be timezone-aware; it is converted to UTC. Naive datetimes raise
  `ValueError("created_at_must_be_timezone_aware")`.
- Hashes detect accidental edits; they are not a digital signature.

## Persistence

- JSON Lines, one record per line, LF-terminated, UTF-8, append-only.
- `simulated` mirrors `scenario.simulated`; the dashboard/demo demo scenario sets it to `true`.
- `append_audit_record` creates parent directories and never rewrites previous lines.
- Each written line round-trips through `AuditRecord.model_validate_json`; `OSError` propagates
  without retries.
- `verify_audit_record` recomputes both hashes and checks the assumptions copy equality; it
  does not re-run the engine.
- CLI default: `Path("artifacts/audit.jsonl")`, resolved relative to the process working
  directory; `margin`, `dashboard` and `demo` accept `--audit PATH`.
- `load_scenario` validates `BuyerRisk.delivery_probability` in `[0,1]`; a failed validation
  writes no record, never calls `build_audit_record`, and `dropineto.cli.main(argv)` returns 2.
- The audit does not change the existing `margin` JSON (`scenario`, `portfolio`, `orders`) or
  the dashboard HTML (`render_dashboard`); neither receives audit fields, hashes or `audit_id`.

## Commands

```powershell
uv run dropineto margin --input examples/demo-orders.json --audit artifacts/audit.jsonl
uv run dropineto dashboard --input examples/demo-orders.json --audit artifacts/audit.jsonl
```

## Gotchas / observed tech debt

- No database, no server, no multi-user locking; single-user CLI only.
- Never store `name`, `notes`, `carrier`, `source` or raw MCP payloads.
- The audit record is evidence, not a new source of truth; the engine remains authoritative.
- Deleting or rotating `artifacts/audit.jsonl` is out of scope for the MVP.

## Last updated

2026-12-10 (US-008)
