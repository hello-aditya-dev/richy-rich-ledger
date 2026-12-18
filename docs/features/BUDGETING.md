# BUDGETING.md

> Feature specification: budgets. Priority P2 (post-MVP; Free basic, Pro
> advanced). Personas: Divya, Mihir.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Category budgets need live tracking against real spending, not end-of-month surprises |
| Value proposition | Spend-aware categories that keep the month's promise visible |
| Complexity | Medium |
| Risks | Rollover semantics complexity; budgets discouraging rather than informing |
| Dependencies | Categories (as accounts, D-012), ledger queries, notifications |
| Testing | Budget == filtered ledger totals; rollover edge cases; month boundaries |

## Model

- **Monthly category budgets** (P2, Free basic): an amount per category
  per month; live progress (spent / budget) on the dashboard and in the
  category list.
- **Rollover** (P2, Pro): unspent amounts roll to the next month; the
  policy (roll vs reset) is per-budget, explicit and visible — no silent
  defaults.
- **Forecasting** (P3, Pro): projected month-end position from posted +
  pending + recurring rules — clearly labelled as projections.

## Integrity rules

- Budget progress is always computed from the ledger for the period, never
  cached as truth.
- Pending and future-dated entries are shown separately ("committed") so a
  budget is never silently consumed by unposted items.
- Refunds reduce net spend in "net" mode (explicit), matching
  `ANALYTICS.md` gross/net policy.

## UI/UX requirements

- Budget progress is calm information: thin, elegant progress; no red
  alarms or guilt mechanics — over-budget is a state, not a scolding.
- Budget creation in two fields (category, amount) from the category
  screen.

## Acceptance criteria

1. Budget spent equals the filtered ledger sum for the category and period
   (automated cross-check).
2. Rollover produces documented, tested month-boundary behaviour.
3. Budgets never mutate the journal (read-only over the ledger).
