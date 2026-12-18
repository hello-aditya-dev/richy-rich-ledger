# DATA_MODEL_VERIFICATION.md

> Phase 0.1 evidence: the proposed database schema, audited and corrected
> to v0.2. This file records what was wrong in v0.1, what changed, why, and
> how every MVP feature maps to schema structures (the
> **feature-to-schema traceability matrix** required by the directive).
> The schema itself: `../architecture/DATABASE_SCHEMA.md`.

## 1. v0.1 → v0.2 corrections (with findings)

| # | v0.1 defect | v0.2 correction | Finding |
| --- | --- | --- | --- |
| 1 | `TRANSACTION_LIFECYCLE.md` referenced an append-only `txn_events` table; the schema never defined it | `txn_events` defined with event types, actor, UTC timestamp and payload snapshot | F-003 |
| 2 | `txn.status` included a stored `voided` value while the engine requires voids to keep a counter-entry in the journal — a `WHERE status='posted'` balance query would then exclude the original but keep its mirror (double-counting); alternatively keeping both makes the stored status a lie | Status is `draft\|pending\|posted` only; "voided"/"corrected" are derived display states; `posting` rows exist only for posted rows; the `v_posted_posting` view + the no-filter rule make correct balances the lazy default | F-002 |
| 3 | `txn.date` was a single "epoch millis (UTC)" field for what is really a **user calendar date** — a UTC-instant date moves entries between days when time zones differ and breaks period reporting | `date_local` (TEXT `YYYY-MM-DD`) for reporting truth; `created_at` / `posted_at` (UTC millis) kept separate; full semantics table in the schema | F-004 |
| 4 | Recurring materialisation relied on the rule row's `next_run_at` alone — a crash between computing and advancing the run could double-materialise | `recurring_instance` run-book with `UNIQUE(rule_id, scheduled_date)`; confirmed instances carry the materialised txn; skipped occurrences recorded without any journal entry | F-005 |
| 5 | No home for the base-currency configuration; "INR equivalent" was implicit | `settings` table (`base_currency` required before the first account; `tz_name`, …) | F-006 |
| 6 | `reverses_txn_id` was a plain FK — nothing stopped two reversals of one entry | `UNIQUE(reverses_txn_id)` — the database itself enforces once-per-entry reversal (INV-9) | F-002 |
| 7 | `exchange_rate` had no primary key (duplicate rows possible), no source typing, no provenance link from postings | PK `(from_currency, to_currency, as_of)`; typed `source`; postings snapshot the applied rate (`fx_rate`, `rate_as_of`) | F-012 |
| 8 | `budget` had no name, currency or period anchor; `savings_goal` amounts were currency-less | Both carry `currency_code`; budgets gain `name`, `anchor_day`, `active_from` | F-012 |
| 9 | FTS table declared duplicate `tag`/`tags` columns with no population strategy | Single `tag` column, `txn_id` column for row mapping; contentless table maintained by the repository layer on post, rebuilt on migration | F-012 |
| 10 | Account closure was undefined (archive existed, close did not) | `closed_at` column + the zero-balance rule (E31: closure requires a zero balance; the final adjustment entry records where the money went) | F-024 |
| 11 | No audit trail for reference-data changes (rename/merge payees, categories) | `txn_events` covers journal lifecycle; reference-data merges keep a `payload_json` record per event (merge/rename are events, history preserved by design) | F-012 |
| 12 | Draft/pending shells had nowhere to store their intended entries (postings may not exist, so the shell needs its own payload) — found by the independent review pass (IR-2) | `txn.payload_json` holds the shell's accounts/amounts/links; NULL once posted | IR-2 |

**Schema arithmetic parity.** The schema mirrors the verified engine
exactly: every constraint above is exercised by
`scripts/verification/` (E1–E33, P01–P12 — see
[ACCOUNTING_VERIFICATION.md](ACCOUNTING_VERIFICATION.md)); the model's
recurring run-book, event log, and backup round-trip (P09/P10) were
written against this schema's semantics.

## 2. Feature-to-schema traceability matrix

Every specified MVP/P1 feature and where its data lives. "Deferred" means
deliberately out of the MVP with the rationale recorded in
`../product/MVP_SCOPE.md`.

| Feature (requirement) | Schema structures | Status |
| --- | --- | --- |
| Accounts (ACC-01..05) | `account` (+ `currency`, `settings.base_currency`) | Complete |
| Opening balances (ACC-02) | `txn(type='adjustment')` + postings to `Equity:Opening Balances` | Complete |
| Archive/close accounts (ACC-03) | `account.archived_at`, `account.closed_at` + E31 rule | Complete |
| Transactions (TXN-01..05) | `txn` + `posting` + `payee` + `txn_tag` + links (`reverses`, `refund_of`, `supersedes`) | Complete |
| Splits (TXN-02) | Multiple `posting` rows per `txn` (sum-validated) | Complete |
| Refunds capped cumulatively (TXN-05) | `refund_of_txn_id` + domain cap check (E17/P05) | Complete |
| Ledger + running balances (LED-01..04) | `v_posted_posting`, `idx_txn_date`, window queries | Complete |
| Filters/search (SRC-01/02, LED-02) | `search_index` (FTS5), `tag`/`txn_tag`, `payee`, indexes | Complete |
| Categories (CAT-01/04) | `account(type='income'/'expense', parent_id)` — categories are accounts (D-012) | Complete |
| Tags (CAT-02) | `tag`, `txn_tag` | Complete |
| Payees (CAT-03) | `payee` | Complete |
| Duplicate detection (CAT-05) | Domain query over `txn(date_local, payee_id, amount)`; no extra table needed | Complete |
| Recurring rules (RCR-01/02, MVP promotion) | `recurring_rule` + `recurring_instance` | Complete |
| Upcoming bills view (RCR-03, P2) | `recurring_instance(state='pending')` — read-only view | Complete (P2 UI) |
| Dashboard (DSH-01/02) | Derived queries only (no stored balances) | Complete |
| Trends/analytics (ANL-01/02) | Derived queries over postings | Complete |
| Budgets (BUD-01, P2) | `budget` | Complete (P2 UI) |
| Savings goals (BUD-02, P2) | `savings_goal` | Complete (P2 UI) |
| Multi-currency accounts (CUR-01, P1) | `account.currency_code`, `posting(fx_rate, rate_as_of)`, `exchange_rate`, `settings.base_currency` | Complete (P1 UI) |
| Attachments (TXN-07, P1) | `attachment` + encrypted blobs outside SQLite | Complete (P1 UI) |
| Backup/restore (SEC-01) | Full-journal export container (`API_ARCHITECTURE.md` § 3) — all tables above | Complete |
| App lock / biometrics (SEC-02) | Not database state (Keystore/BiometricPrompt domain; settings flags) | Complete (non-DB by design) |
| Integrity self-check (SET-03) | Read-only queries over `txn`/`posting`/`txn_events` invariants | Complete |
| Scheduled backups (SEC-04) | OS scheduler + container format; no schema | Complete (non-DB) |
| Import CSV (SET-02, P1) | Uses the same validation pipeline as manual entry | Complete |
| Pro entitlement (post-MVP gate) | Deliberately NOT in this schema — local-only licence store, see `../architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md` | Separate store |

**Gap check:** no MVP feature lacks a home, and no structure exists
without a feature — this matrix is the acceptance evidence for the
"consistent and complete proposed database schema" gate in the
readiness report.

## 3. Integrity self-check (what SET-03 will verify against this schema)

1. Every committed entry balances in base units (INV-1).
2. No posting references a missing account/currency (INV-3).
3. Posting rows exist only on `status='posted'` rows.
4. Every `reverses_txn_id` points at a posted original, and the pair nets
   to zero on every account (E11/P11).
5. `refund_of` cumulative credits never exceed the original per account
   (E17/P05).
6. FX accounts replay exactly at weighted-average cost (P06).
7. `txn_events` exists for every lifecycle transition (posted, voided,
   …).
8. Attachment hashes match their blobs.

These are read-only checks surfaced in settings; failures are severity-
critical (`../engineering/TROUBLESHOOTING.md`).

## 4. Migration and retention policy

- **Forward-only migrations**, each with a fixture test from every prior
  version (`DATA_ARCHITECTURE.md` § 4); the schema is pre-implementation,
  so v0.2 is the *initial* version — no migration debt is being created,
  only documented policy.
- **Nothing is ever destroyed:** voids/reversals stay forever; accounts
  archive; drafts/pending shells may be discarded because they never
  entered the journal.
- **Backups** carry the schema version and refuse newer versions
  (`BACKUP_AND_RESTORATION.md`).
- **Historical balances** are recomputable at any past date from
  `date_local` + postings — no snapshots stored, none needed at MVP scale
  (window queries; see performance budgets).
