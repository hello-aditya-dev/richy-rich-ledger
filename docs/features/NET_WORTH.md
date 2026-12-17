# NET_WORTH.md

> Feature specification: net worth. Priority P0 snapshot (Free) · P2
> history (Pro). Personas: Mihir most.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | "What am I actually worth?" mixes accounts, cards and loans in different places |
| Value proposition | One honest number: assets − liabilities, with the story behind it |
| Complexity | Medium |
| Risks | Multi-currency conversion honesty; loan-interest treatment confusion |
| Dependencies | Accounts, liability accounts, currency conversion policy |
| Testing | Net-worth invariance on transfers; conversion-basis property tests |

## Snapshot (P0, Free — dashboard)

- Net worth = total assets − total liabilities, per the journal at "now".
- Breakdown: each account's contribution; liabilities listed without shame
  framing (information, not judgment).
- Foreign-currency accounts convert at their **weighted-average-cost book
  value** — the only basis the journal supports without valuation entries
  (policy: `../architecture/ACCOUNTING_ENGINE.md` § 9). Where a recent
  stored rate exists, a clearly labelled market view ("if converted today:
  ₹X, unrealised +₹Y") is disclosed **beside**, never inside, the net-worth
  figure.

## History (P2, Pro)

- Net-worth-over-time trend: month-end series derived from the journal —
  recomputed from history, never an accumulator that drifts.
- Milestones handled with quiet positivity (a designed moment, not
  confetti-spam; see `../design/ANIMATION_GUIDELINES.md`).

## Integrity rules

- Transfers between own accounts never change net worth (worked example 3)
  — a property test asserts this across random journals.
- Credit-card spending is an expense **when it happens**: assets
  unchanged, the liability rises, and **net worth falls by the purchase
  amount** (worked example 4). Paying the card from a bank account later
  lowers the bank asset and the liability together — **net worth does
  not change** on repayment, and no second expense is recorded (worked
  example 5).
- Loans: principal drawn increases liability; repayments reduce it; interest
  is an expense — each is a separate posting, never merged.
- Net worth always equals equity + income − expenses at book value (the
  accounting equation, proven by harness property P12).

## Acceptance criteria

1. Net worth == Σ assets − Σ liabilities from the journal, always
   (property test); it also equals equity + income − expenses at book
   value.
2. Any single-currency transfer leaves net worth unchanged.
3. The displayed conversion basis is explicit whenever non-base currencies
   exist: book value in net worth; the market view is disclosed
   separately and never journalled.
