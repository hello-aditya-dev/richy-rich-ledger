# RECURRING_TRANSACTIONS.md

> Feature specification: recurring transactions and rules. Priority P1 (with
> a basic form promoted into MVP) · Free. Personas: Mihir most.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Rent, salary and subscriptions recur; retyping them each month is friction and error |
| Value proposition | The month posts itself; the user just confirms |
| Complexity | Medium |
| Risks | Materialisation correctness around month edges; skipped or edited instances |
| Dependencies | Transaction templates, scheduler, notifications |
| Testing | Rule materialisation across DST-less but variable-length months; edit of a single instance |

## Rule model

- A rule = frequency (weekly/monthly/quarterly/yearly, day selection),
  next-run date, and a transaction template (type, accounts, amount,
  category, note, tags).
- **Materialisation:** on its date, the rule creates a `pending` instance;
  the user confirms (posts it) or edits the instance before posting. An
  auto-post mode (opt-in per rule) skips confirmation.
- **Skips and edits:** skipping a run is recorded; editing one instance must
  not fork the rule's future runs (instance-vs-template separation).
- State machine and materialisation logic follow
  `../architecture/TRANSACTION_LIFECYCLE.md`.

## UI/UX requirements

- Rule creation inline from an entry ("Make recurring").
- Upcoming-runs preview on the rule editor — users see the next 3 dates
  before saving.
- Pending confirmations appear as a calm, dismissible surface on the
  dashboard — never a blocking notification wall.

## Acceptance criteria

1. A monthly rule on the 31st correctly materialises on the last day of
   shorter months (28/29/30) — documented and tested behaviour.
2. Editing a materialised instance never mutates the rule's template.
3. Confirmed instances behave identically to manually created transactions
   (same invariants, same ledger rendering).
