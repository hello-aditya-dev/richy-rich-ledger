# TRANSACTION_LIFECYCLE.md

> The lifecycle of a transaction from draft to history. Rules are enforced
> in the domain layer (`ACCOUNTING_ENGINE.md` is the arithmetic; this is the
> state machine). **Phase 0.1 correction:** the v1 state machine mixed
> persisted states, events and display states into one diagram (finding
> F-002/F-004 in `../audits/PHASE_0_1_CRITICAL_AUDIT.md`); this version
> separates them precisely.

## The three kinds of "state"

| Kind | Values | Where they live |
| --- | --- | --- |
| **Persisted txn status** | `draft` · `pending` · `posted` | `txn.status` column — the only stored state |
| **Events** | `created`, `posted`, `voided`, `reversed`, `corrected`, `confirmed`, `skipped`, `discarded`, `refunded` | `txn_events` table — append-only audit trail |
| **Derived display states** | voided, corrected, refund-of, superseded | Computed from links (a reversal exists / a successor exists) — never stored, never a balance filter |

**The rule that keeps this safe:** balance queries never read `txn.status`
at all. Postings exist **only** for committed (`posted`) entries, so
"sum of all postings" is always the whole truth (INV-6, proven by property
P11 in `../audits/ACCOUNTING_VERIFICATION.md`).

## Persisted state machine (txn.status)

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Draft: entry sheet opened (autosaved)
    Draft --> Posted: valid + confirmed (E1–E8, E12, E16–E33)
    Draft --> Pending: scheduled for a future date
    Draft --> [*]: discarded (draft may persist; never posted)
    Pending --> Posted: due date + user confirms (or auto-post rule)
    Pending --> [*]: cancelled before its date
    Posted --> Posted: void/correct/refund = NEW linked entries
    note right of Posted
        Posted is terminal for the row itself.
        A void appends a reversal entry;
        a correction appends reversal + new entry;
        a refund appends a linked contra-entry.
        The original row never mutates
        except the pending→posted transition.
    end note
```

Drafts and pending rows carry **no postings** — they are shells that
become journal entries only at post time. This is why "pending entries are
excluded from balances" needs no filter: there is nothing to exclude.

## Derived display states (how history reads)

- **Voided** — the entry has an active reversal (`reverses_txn_id` points
  at it). Displayed with the void reason; contributes zero net effect
  (original + mirror cancel; both remain in the journal).
- **Corrected** — the entry has a reversal *and* a linked successor
  (`supersedes` chain). Displayed as "Corrected — original kept for the
  record".
- **Refund** — a linked contra-entry exists (`refund_of_txn_id`).
- **Reversal** — the entry itself is a counter-entry (`reverses_txn_id`
  set). Reversal entries cannot be voided or refunded; undoing a mistake
  about a mistake is a new correction chain.

## Events (append-only audit trail)

State transitions append rows to `txn_events` (defined in
`DATABASE_SCHEMA.md`; the v1 schema omitted it — finding F-003, corrected):
who (`user`/`system`/`recurring`), what (`posted`/`voided`/`corrected`/
`confirmed`/`skipped`/`discarded`/`refunded`), when (UTC), and a payload
snapshot. The audit trail is data, queryable like everything else. Void
reasons, correction chains and date changes (E32) are events + linked
entries, never mutations of history.

## Recurring materialisation (the run-book model)

Recurring rules own an **instance ledger** (`recurring_instance`) rather
than mutating a rule row's `next_run_at` as the only book (finding F-005):

1. On its scheduled date, the rule **materialises an instance**: one row
   keyed `UNIQUE(rule_id, scheduled_date)` — a retried or interrupted
   scheduler can never create a second instance for the same date (P10).
2. The instance starts `pending` (visible on the dashboard as a calm
   "N to confirm" surface, excluded from balances because it has no
   postings yet).
3. The user **confirms** (or an opt-in `auto_post` confirms): the
   instance's txn shell transitions to `posted`, gaining its postings —
   the posting idempotency key is `rule:<id>:<scheduled_date>`, so a
   crash between confirm and write retries safely.
4. The user may **edit** the instance (template untouched) or **skip**
   it (recorded as a `skipped` event; no journal entry ever exists for a
   skipped occurrence).
5. Month edges: a monthly rule on the 31st materialises on the last day
   of shorter months (28/29/30), without changing the rule (E10 of the
   harness suite; `month_end_clamp`).

## Lifecycle rules

1. **Drafts are private and durable:** they persist across process death
   and never touch the journal.
2. **Validation happens once, at the gate** (E13) — no half-valid states
   exist after `Draft`.
3. **Posted is immutable** (INV-7). Every mutation of history is a new,
   linked entry (void/reversal/refund).
4. **A void and its counter-entry commit together** in one database
   transaction (INV-5); the original stays in the journal (E11, P11).
5. **Idempotency keys travel with the entry** (INV-8) so retries
   (crash-restart, recurring) can never double-post (E14, P07, P10).

## Edge cases to implement and test

- Crash between confirm and write → retry hits the idempotency key → a
  single entry (E14/E15, P07).
- Editing a pending recurring instance → the instance changes, the rule
  template does not (`../features/RECURRING_TRANSACTIONS.md`).
- Month-edge materialisation (31st in 30-day months) → clamps to the
  last day, tested (harness `month_end_clamp`).
- Refund exceeding the remaining refundable amount → rejected with a
  typed error (E17, P05).
- Voiding a voided entry → the retry returns the existing reversal
  (idempotent); a changed-payload second void is rejected (INV-9, E9).
- Device clock/time-zone change → entries keep their local calendar
  dates (`DATABASE_SCHEMA.md` § date semantics; reports never move an
  entry between days).
