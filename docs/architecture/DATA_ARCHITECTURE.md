# DATA_ARCHITECTURE.md

> How Richy Rich treats data: the journal is the truth; everything else is
> derived. See `DATABASE_SCHEMA.md` for tables and `ACCOUNTING_ENGINE.md`
> for the posting rules.

## 1. Principles

1. **The journal is the single source of truth.** Balances, dashboards,
   reports and budgets are queries over postings — never authoritative
   stored state. If a balance disagrees with the journal, the balance is
   wrong.
2. **Immutability with audit.** Posted journal entries are never mutated or
   physically deleted. Corrections are void + re-post; the audit trail is
   data, not logs (E9–E11).
3. **Atomic writes only.** Entry header + all postings + idempotency key
   commit in one transaction (E15) — partial states are unrepresentable.
4. **Original amounts are sacred.** Multi-currency entries store the
   original minor units, currency, rate and base equivalent (E12); base
   conversion is an attribute, never an overwrite.
5. **Local-first.** Every feature works with zero connectivity; the data
   layer has no network code at all (until the separately assessed sync
   capability, which will live behind the repository interface).

## 2. Data domains

| Domain | Contents | Notes |
| --- | --- | --- |
| Chart of accounts | Asset/liability/income/expense/equity accounts; categories are accounts (D-012) | Hierarchy via parent id |
| Journal | Transaction headers + postings + links (refund-of, reversal-of) | Immutable after post |
| Reference data | Payees, tags, recurring rules, budgets, goals | User-owned vocabulary |
| Currency data | Currencies + exponents; per-entry rates | ISO 4217 conventions |
| Attachments | Receipt blobs + manifest | Encrypted at rest; hashed |
| System | Migrations, integrity reports, backup metadata | |

## 3. Derived data and performance

- **Balances:** `SUM` queries over postings, index-backed; in-memory
  caching layer with invalidation on journal change — cache is an
  optimisation, never a truth.
- **Running balances** for ledger views: computed with a window query on
  (date, insertion order); the ledger is the stress case for the
  performance budget (`../engineering/PERFORMANCE_REQUIREMENTS.md`).
- **Full-text search:** FTS index over note/payee/category/tag text,
  rebuilt on migration (see `DATABASE_SCHEMA.md`).

## 4. Migration strategy

- **Schema versioning:** every schema change is an explicit migration with
  a test that migrates a seeded fixture database from every prior version
  to current (`../engineering/TESTING_STRATEGY.md`).
- **Never destructive:** migrations must be forward-only and
  journal-preserving; a migration that cannot preserve data fails loudly
  rather than guessing.
- **Backup format versioning:** backup files carry a schema version and
  restore refuses (with a clear message) versions newer than the app.

## 5. Data lifecycle

| Stage | Behaviour |
| --- | --- |
| Draft | Entry sheets persist drafts locally; drafts survive process death; drafts carry no postings |
| Pending (scheduled) | Recurring/future entries visible, carry no postings, so balances are untouched by construction |
| Posted | Immutable postings; corrections via linked entries |
| Voided | Retained in the journal together with its counter-entry; the pair nets to zero in every balance — "voided" is a derived display state, never a balance filter (E11, P11) |
| Archived (accounts) | Hidden from active surfaces; fully retained in reports |

## 6. Integrity verification

A user-invocable integrity self-check (settings surface, SET-03) verifies:
(a) every journal entry balances; (b) no posting references a missing
account; (c) every reversal links to a posted original, and no entry has
two reversals; (d) refund totals never exceed the original amounts;
(e) FX accounts replay exactly at weighted-average cost; (f) attachment
hashes match. Results render as a designed trust surface, not a console
dump (journey J6).
