# ACCOUNTS.md

> Feature specification: financial accounts. Priority P0 · MVP · Free.
> Personas: all; Divya (cash parity) most.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Money lives in many places (bank, cash, wallets, cards); other apps flatten this |
| Value proposition | Every real-world money place becomes a first-class account with its own ledger |
| Complexity | Medium |
| Risks | Credit-card cycle semantics; archiving without losing history |
| Dependencies | Chart of accounts, opening-balance equity entries, visual identity |
| Testing | Opening balances post correctly; archive keeps reports; account-type icons |

## Description

Accounts are the user's real money places: bank accounts, cash, digital
wallets, credit cards (liability), and loans (P1). Each account has a type,
currency, visual identity (colour/icon), and its own ledger derived from the
journal. Accounts can be archived (hidden from active use, kept in history
and reports) but never silently deleted.

## Account types and accounting treatment

| Account | Type | Debit means | Credit means |
| --- | --- | --- | --- |
| Bank / cash / wallet | Asset | Money in (balance ↑) | Money out (balance ↓) |
| Credit card | Liability | Payment made to card (owed ↓) | Purchase on card (owed ↑) |
| Loan | Liability | Principal repaid (owed ↓) | Principal drawn (owed ↑) |

- **Opening balance** posts as `Dr asset / Cr Equity:Opening Balances`
  (worked example 8, `../architecture/ACCOUNTING_ENGINE.md`).
- **Credit cards:** purchases increase the liability; repayments transfer
  from a bank account to the card (worked example 5); interest and fees are
  expense entries against the card account.
- **Transfers between own accounts are never expenses**
  (`TRANSFERS.md`).

## UI/UX requirements

- Distinct, beautiful account cards: icon, name, institution-free (privacy:
  no bank names required), colour, current balance.
- Balance typography uses tabular figures; liability balances clearly marked
  as owed.
- Create-account flow is 3 fields maximum (name, type, opening balance);
  advanced options collapsed.
- Archive is a calm, reversible-feeling action with clear "history stays"
  messaging.

## Database implications

- `accounts` table (see `../architecture/DATABASE_SCHEMA.md`): type, subtype,
  currency, archived_at, sort; balances never stored as columns — derived.
- Category accounts (income/expense, D-012) live in the same table,
  partitioned by type.

## Acceptance criteria

1. Creating an account with an opening balance produces a balanced equity
   entry; the ledger shows it as the first line.
2. Archiving hides an account from the active list; its history remains in
   reports and exports.
3. Deleting an account is impossible — only archive.
4. Credit-card flows (purchase, repayment, refund) match the worked
   examples in the accounting engine spec.
