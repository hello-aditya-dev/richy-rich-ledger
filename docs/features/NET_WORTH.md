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
- Multi-currency accounts convert at stored per-entry/last-known rates with
  the basis disclosed ("at stored rates, as of …").

## History (P2, Pro)

- Net-worth-over-time trend: month-end series derived from the journal —
  recomputed from history, never an accumulator that drifts.
- Milestones handled with quiet positivity (a designed moment, not
  confetti-spam; see `../design/ANIMATION_GUIDELINES.md`).

## Integrity rules

- Transfers between own accounts never change net worth (worked example 3)
  — a property test asserts this across random journals.
- Credit-card spending raises a liability without touching net worth; paying
  the card from a bank account lowers the bank asset and the liability
  together.
- Loans: principal drawn increases liability; repayments reduce it; interest
  is an expense — each is a separate posting, never merged.

## Acceptance criteria

1. Net worth == Σ assets − Σ liabilities from the journal, always
   (property test).
2. Any single-currency transfer leaves net worth unchanged.
3. The displayed conversion basis is explicit whenever non-base currencies
   exist.
