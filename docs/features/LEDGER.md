# LEDGER.md

> Feature specification: the ledger — the central product feature. Priority
> P0 · MVP · Free. Personas: all; Mihir most.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Chronological truth with running balances, filters and export, without spreadsheet maintenance |
| Value proposition | A bank-grade register that ordinary people can read |
| Complexity | Medium-High |
| Risks | Performance at scale; accounting terms alienating non-accountants |
| Dependencies | Journal queries, filters, export pipeline |
| Testing | Balance-derivation property tests; 60 fps scroll with 10k rows; filter combinations |

## Description

The ledger is a chronological, running-balance register: every entry with
its date, payee, note, category and the balance effect on the chosen
account (or all accounts). Per-account ledgers (P1) and an all-accounts
view (P0) share the same core. Period statements (P1) add opening/closing
balances and summaries. The plain-language journal detail shows what a
non-accountant needs ("Cash ₹500 left after ₹200 groceries") while the
underlying double-entry is one tap away for those who want it.

## Ledger semantics

- **Running balance** is derived from opening balance + posted entries in
  date order (entry date, then insertion order as tiebreaker).
- **Pending entries** (future-dated/scheduled) are visible but excluded
  from running balances until posted.
- **Adjustment entries** (cash-count corrections) are a first-class entry
  kind with a distinct marker, reason, and the difference computed — never
  a silent overwrite (journey J3 in `../product/USER_JOURNEYS.md`).
- **Period edges:** a month's opening balance = the balance after the last
  posted entry strictly before the period start; closing similarly.

## UI/UX requirements

- Dense but calm: dates as section dividers; debit/credit effects shown as
  signed balance deltas with colour discipline; tabular figures.
- Filters: account, category, tag, payee, type, date range, amount range —
  combinable, with the active filter visible and one-tap clearable.
- Sticky date headers and a subtle "jump to date" affordance.
- Export button turns the current filtered view into CSV (P0; PDF is P2
  Pro) — the export is the ledger, not a sample.
- Beautiful empty state with the first-entry call to action.

## Performance and testing

- 60 fps scrolling over 10k entries; first screen ≤ 200 ms (reference
  device, `../engineering/PERFORMANCE_REQUIREMENTS.md`).
- Property test: for random journals, every rendered running balance equals
  the engine's derived balance at that point.
- Filter result counts and export contents must match the UI exactly.

## Acceptance criteria

1. Running balances always equal engine-derived balances.
2. All filters composable without dead ends; filtered export == filtered
   view.
3. Ledger understandable in a 5-user test without instruction (accounting
   made human — the directive's explicit requirement).
