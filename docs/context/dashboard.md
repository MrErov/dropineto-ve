# CONTEXT: dashboard

## Purpose

Render a PII-masked HTML dashboard that summarizes margin, return risk and fiscal obligations for the demo and the accountant review.

## Responsibilities

- Render a single self-contained HTML file with inline CSS.
- Mask buyer names, phones and addresses.
- Show per-order margin, portfolio totals, risk flags and fiscal summary.
- Stay print-safe and readable at 1080p for the 60-second video.

## Public interface

- `render_dashboard(portfolio: PortfolioMargin, fiscal: CloseDraft, orders: list[MarginResult]) -> str` — returns HTML.
- `write_dashboard(html, path)` — writes the file.

## Dependencies

- Internal: `margin`, `fiscal`.
- External: Jinja2.

## Persistence / State

- Writes `artifacts/dashboard.html`; no database.

## Commands

- Test: `uv run pytest tests/unit/test_dashboard.py`
- Run: `uv run dropineto dashboard --input portfolio.json --output artifacts/dashboard.html`

## Gotchas / Observed tech debt

- No CDN, external fonts or JavaScript; the file must work offline.
- Never render raw PII, even in hidden HTML attributes.
- Use Spanish labels and Venezuelan currency/date formatting.
- The dashboard is evidence, not the source of truth; the engine is.

## Last updated

2026-12-04 (skill 0.1.0)
