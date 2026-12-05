# CONTEXT: fiscal

## Purpose

Provide Venezuelan tax parameters, a fiscal calendar and a monthly close draft that the dropshipper can review with an accountant.

## Responsibilities

- Load configurable IVA, ISLR and municipal parameters with source and validity dates.
- Map obligations to due dates for the period.
- Build a monthly close draft from margin results.
- Mark every estimate as an assumption; never file automatically.

## Public interface

- `TaxProfile` — country, IVA rate, ISLR estimate, municipal rate, withholdings, source, valid_from.
- `FiscalObligation` — type, period, due date, estimated amount, status, source.
- `FiscalCalendar` — obligations for a period.
- `build_close_draft(portfolio, profile, period) -> CloseDraft` — sales, costs, IVA, ISLR, municipal, assumptions.

## Dependencies

- Internal: `margin`.
- External: none in the MVP; parameters live in JSON.

## Persistence / State

- JSON configuration file; no database.

## Commands

- Test: `uv run pytest tests/unit/test_fiscal.py`
- Run: `uv run dropineto fiscal --month 2026-12` (later story)

## Gotchas / Observed tech debt

- This is not tax advice and does not replace the SENIAT filing.
- Municipal rates vary by alcaldía; keep them configurable.
- ISLR is progressive; the MVP uses a configurable estimate, clearly labeled.
- IVA may be passed to the customer; model both scenarios.

## Last updated

2026-12-04 (skill 0.1.0)
