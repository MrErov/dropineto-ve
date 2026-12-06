# CONTEXT: margin

## Purpose

Calculate the real net margin of a Dropi order after commission, shipping, expected return loss and taxes, so the dropshipper can decide whether to ship it or review it.

## Responsibilities

- Normalize monetary inputs with `Decimal` and explicit currency.
- Apply Dropi fee, shipping cost, expected return loss and tax estimate.
- Produce a per-order breakdown and a portfolio aggregate.
- Record assumptions, engine version and evidence for audit.
- Never fetch data or call the MCP; it only receives normalized inputs.

## Public interface

- `NormalizedOrder` — order id, revenue, items, product cost, currency.
- `FeeProfile` — Dropi fee rate or fixed amount, payment fee.
- `ShippingCost` — carrier, amount, currency.
- `BuyerRisk` — delivery probability (0..1), signals, source.
- `TaxEstimate` — provisión de ISLR/municipal; el IVA trasladable se modela en el cierre fiscal, source, assumptions.
- `MarginResult` — revenue, costs, expected return loss, taxes, net margin, margin %, decision inputs, engine version, assumptions.
- `calculate_margin(order, fee, shipping, risk, tax) -> MarginResult` — pure function.
- `calculate_portfolio(results) -> PortfolioMargin` — totals and weighted margin %.

## Dependencies

- Internal: none.
- External: Pydantic v2, Python `decimal`.

## Persistence / State

- N/A. Pure calculation; the caller persists JSON if needed.

## Commands

- Build: `uv sync --all-groups`
- Test: `uv run pytest tests/unit/test_margin.py`
- Run: `uv run dropineto margin --input examples/demo-orders.json`

## Gotchas / Observed tech debt

- Tax rates are inputs, not invented by the engine.
- Delivery probability must be validated in `[0, 1]`.
- Currency mismatch must be rejected unless an explicit FX rate is provided.
- Negative margins are valid results, not errors.

## Last updated

2026-12-04 (skill 0.1.0)
