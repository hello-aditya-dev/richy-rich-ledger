# TRANSACTIONS.md

> Feature specification: transaction entry and lifecycle. Priority P0 · MVP ·
> Free. Personas: all; Mihir (audit trail) and Fatima (splits/refunds) most.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Recording money events must be fast, forgiving and correct; corrections must not destroy history |
| Value proposition | Seconds to record; an audit-grade trail behind every change |
| Complexity | Medium-High |
| Risks | Time-to-entry budget; edit/void semantics leaking confusion into UI |
| Dependencies | Chart of accounts, ledger, payees/tags, keypad components |
| Testing | The full worked-example set (see `../architecture/ACCOUNTING_ENGINE.md`); ≤ 3-tap entry task test |

## Entry types

- **Income:** money arriving (salary, freelance payment, interest) —
  `Dr asset / Cr income category`.
- **Expense:** money leaving — `Dr expense category / Cr asset` (or `Cr
  liability` for card purchases, worked example 4).
- **Transfer:** moving between own accounts — `Dr destination / Cr source`;
  never an expense (worked example 3).
- **Split:** one payment, multiple categories; the parts must sum exactly to
  the payment (worked example 7).
- **Refund:** contra-entry linked to the original, crediting the original
  expense category (worked example 6).
- **Reversal:** mirror entry linked to the erroneous entry (worked example 9).

## UI/UX requirements

- **Amount-first entry** with a large custom keypad; category smart-suggested
  from recent history and payee; ≤ 3 taps for a common expense (NFR-02).
- Editing an entry opens a "corrected via void + re-entry" flow that *feels*
  like normal editing while the journal keeps both lines (plain language:
  "Corrected — original kept for the record").
- Void asks for a reason (optional, 1 line) and shows consequences ("this
  entry's ₹2,000 returns to your cash balance").
- Duplicate detection prompts *before* posting ("Looks like you recorded
  ₹300 to Auto — same day. Keep both?").
- Attachments (P1) attach at entry or later; stored encrypted
  (`SECURITY_AND_PRIVACY.md`).

## Accounting and database implications

- Every write is atomic: transaction header + postings commit together or
  not at all (worked example 15).
- Idempotency keys prevent double-posting (worked example 14).
- Scheduled (future-dated) entries hold `status = pending` and materialise
  to `posted` on their date (state machine in
  `../architecture/TRANSACTION_LIFECYCLE.md`).

## Acceptance criteria

1. All worked examples 1–33 pass as UI-driven E2E tests.
2. Time-to-entry ≤ 10 s / ≤ 3 taps for a recurring expense (task test).
3. No code path can physically delete a posted transaction.
4. A forced process kill during save leaves the journal valid and no
   duplicate behind.
