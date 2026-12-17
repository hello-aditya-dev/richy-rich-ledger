# TRANSACTION_LIFECYCLE.md

> The lifecycle of a transaction from draft to history. Rules are enforced
> in the domain layer (`ACCOUNTING_ENGINE.md` is the arithmetic;
> this is the state machine).

## State machine

```mermaid
stateDiagram-v2
    [*] --> Draft: entry sheet opened
    Draft --> Posted: valid + confirmed (E1–E8, E12)
    Draft --> [*]: discarded (draft may persist)
    Posted --> Voided: void with reason (E11)
    Posted --> Corrected: edit = void + repost (E10)
    Corrected --> Posted: new entry (linked to original)
    Voided --> [*]: history only
    note right of Posted
        Reversal (E9) and refund (E6)
        are new linked entries —
        the original never mutates.
    end note
```

## Pending entries (scheduled/recurring)

```mermaid
stateDiagram-v2
    [*] --> Pending: recurring rule materialises
    Pending --> Posted: user confirms (or auto-post rule)
    Pending --> Skipped: user skips this run
    Pending --> Edited: user edits instance (template untouched)
    Edited --> Posted
```

- Pending entries are **visible but excluded from balances**; the dashboard
  shows them as a calm "N to confirm" surface.
- Materialisation is idempotent: a rule run materialises exactly once
  (run book in the rule row: `next_run_at` advances only with the write).

## Events (append-only)

State transitions append rows to `txn_events` (who: user/system/recurring;
what: posted/voided/skipped/confirmed; when; payload snapshot) — the audit
trail is data, queryable like everything else.

## Lifecycle rules

1. **Drafts are private and durable:** they persist across process death
   and never touch the journal.
2. **Validation happens once, at the gate** (E13) — no half-valid states
   exist after `Draft`.
3. **Posted is immutable** (INV-7). Every mutation of history is a new,
   linked entry (void/reversal/refund).
4. **Void requires a counter-entry in the same commit** (INV-5).
5. **Idempotency keys travel with the entry** (INV-8) so retries
   (crash-restart, recurring) can never double-post (E14).

## Edge cases to implement and test

- Crash between confirm and write → retry hits the idempotency key → single
  entry (E14/E15).
- Editing a pending recurring instance → instance changes, template does not
  (`../features/RECURRING_TRANSACTIONS.md`).
- Month-edge materialisation (31st in 30-day months) → clamps to last day,
  tested.
- Refund exceeding the original → rejected with a typed error.
- Voiding a voided entry → rejected (no double void).
