# TRANSFERS.md

> Feature specification: transfers between own accounts. Priority P0 · MVP ·
> Free. Personas: Divya most.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Moving money between own accounts inflates "expenses" in most trackers, destroying trust |
| Value proposition | Transfers are transfers — net worth unchanged, reports honest |
| Complexity | Medium |
| Risks | Cross-currency transfer rounding; ATM-withdrawal UX flow |
| Dependencies | Accounts, journal (worked example 3) |
| Testing | Net-worth invariance property; cross-currency worked example 12 |

## Semantics

- A transfer posts `Dr destination asset / Cr source asset` — **no income or
  expense account is touched**; net worth is invariant (worked example 3).
- **Cash withdrawal (ATM):** a transfer from bank to cash presented in the UI
  as a familiar real-world action ("Withdraw cash") but posted as a plain
  transfer — cash in hand updates, no expense recorded.
- **Credit-card repayment:** a transfer from bank to the card liability
  account (worked example 5) — not an expense.
- **Cross-currency transfer** (sell USD for INR): both legs record original
  amounts and the stored rate. The FX account releases base value at the
  account's **weighted-average cost** and the transaction-date value of the
  proceeds differs by an explicit realised FX gain/loss posting — the
  conversion is never silent, and the FX account's balance always equals
  the cumulative realised differences (worked examples 24 and 25; policy:
  `../architecture/ACCOUNTING_ENGINE.md` § 9).

## UI/UX requirements

- Transfer entry reuses the transaction keypad with both accounts on one
  screen (from/to swap affordance).
- Recent transfer pairs suggested (bank→cash, bank→card).
- The ledger shows transfers with a distinct marker so "money moved" is
  visually separate from "money spent".

## Acceptance criteria

1. Net worth before == net worth after any single-currency transfer
   (property test).
2. ATM withdrawal flow produces exactly one transfer entry; cash and bank
   ledgers reflect it.
3. Cross-currency transfers journal the average-cost release plus an
   explicit FX gain/loss; the FX account's balance equals the cumulative
   realised gains/losses exactly (harness E24/E25/P06).
