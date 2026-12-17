# ANALYTICS.md

> Feature specification: analytics. Priority P1 basic (Free) · P2 advanced
> (Pro). Personas: Mihir, Fatima.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | "Trends and comparisons" require spreadsheet gymnastics |
| Value proposition | Trustworthy, beautiful answers about spending over time |
| Complexity | Medium |
| Risks | Chart junk; slow queries on large journals; misleading aggregations |
| Dependencies | Ledger queries, chart components, period semantics |
| Testing | Aggregate == ledger cross-checks; render performance; colour-blind palettes |

## Free tier (P1)

- Category trends over selectable periods; account activity trends.
- Month-over-month income vs expenses; simple cash-flow view.
- Category breakdown with drill-down to the filtered ledger (every chart is
  a door, not a picture).

## Pro tier (P2)

- Year-over-year comparisons; custom report periods; saved filter sets
  (`SEARCH_AND_FILTERS.md`).
- Advanced visualisations (heatmaps of spend by day, category Sankey-style
  flows) — all journal-derived.

## Analytics integrity rules

- Every aggregate must reconcile exactly with the ledger for the same
  window (cross-check test on every chart).
- Voided pairs (original + reversal) net to zero automatically — reports
  need no special-casing; refunds are shown net in "net mode" and gross in
  "gross mode" (explicit toggle, never a hidden choice).
- Multi-currency aggregation converts postings at their stored per-entry
  base amounts (journal truth); account-level FX effects are already
  booked explicitly in the FX accounts, so no silent mixing of rates can
  occur (`../architecture/ACCOUNTING_ENGINE.md` § 9).
- Charts respect the accessibility palette and remain legible with colour
  vision deficiencies (`../design/ACCESSIBILITY.md`).

## Acceptance criteria

1. Chart totals == ledger totals for the same filter (automated test).
2. First meaningful chart in ≤ 500 ms on 10k entries.
3. Every visualisation offers a table alternative (accessibility and
   numeracy).
