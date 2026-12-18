# DATABASE_SCHEMA.md

> Proposed SQLite schema (types in SQLDelight style) — **v0.2, Phase 0.1
> audit revision**. Status: proposed (D-008) — implementation finalises
> names/indexes in Phase 3. Amounts are **integer minor units** (D-006).
> The journal mirrors the rules in `ACCOUNTING_ENGINE.md`; the v0.1 →
> v0.2 changes and their rationale are recorded in
> `../audits/DATA_MODEL_VERIFICATION.md` (findings F-003..F-006, F-012).
>
> **Schema v0.2 headline changes:** the `txn_events` audit table actually
> exists now (v0.1 referenced it without defining it); persisted txn
> status is `draft|pending|posted` only ("voided/corrected" are derived
> display states — v0.1 stored a `voided` status that contradicted the
> append-only journal); transaction dates are **local calendar dates**
> (`date_local`) with UTC timestamps kept separate; a `settings` table
> carries the base-currency configuration; recurring rules own a
> `recurring_instance` run-book for crash-safe, exactly-once
> materialisation; `txn.reverses_txn_id` is UNIQUE (one reversal per
> entry, ever).

## Tables

```sql
-- Currencies: exponent = minor units per major unit (ISO 4217).
CREATE TABLE currency (
  code        TEXT PRIMARY KEY,     -- 'INR', 'USD', 'JPY'
  exponent    INTEGER NOT NULL CHECK (exponent IN (0, 2, 3)),
  symbol      TEXT NOT NULL,
  name        TEXT NOT NULL
);

-- Per-book configuration. base_currency is REQUIRED before the first
-- account exists (v0.1 had no home for it — finding F-006).
CREATE TABLE settings (
  key         TEXT PRIMARY KEY,     -- 'base_currency', 'tz_name', ...
  value       TEXT NOT NULL,
  updated_at  INTEGER NOT NULL
);

-- Chart of accounts: user money places AND categories are accounts (D-012).
CREATE TABLE account (
  id            INTEGER PRIMARY KEY,
  name          TEXT NOT NULL,
  type          TEXT NOT NULL CHECK (type IN ('asset','liability','income','expense','equity')),
  subtype       TEXT,               -- 'bank','cash','wallet','credit_card','loan', ...
  currency_code TEXT NOT NULL REFERENCES currency(code),
  parent_id     INTEGER REFERENCES account(id),   -- subcategory hierarchy
  icon          TEXT,
  color         TEXT,
  sort_order    INTEGER NOT NULL DEFAULT 0,
  archived_at   INTEGER,           -- NULL = active; set on archive (never delete)
  closed_at     INTEGER,           -- set on closure (balance must be zero — E31)
  created_at    INTEGER NOT NULL,  -- UTC epoch millis
  updated_at    INTEGER NOT NULL   -- UTC epoch millis
);
-- Domain rule: names starting 'FX:' are reserved for system FX accounts.

CREATE TABLE payee (
  id    INTEGER PRIMARY KEY,
  name  TEXT NOT NULL UNIQUE
);

-- Transaction header. Immutable once posted; edits = reversal + repost
-- (E9/E10/E32). status: 'draft'|'pending' rows carry NO postings; only
-- 'posted' rows do. 'voided'/'corrected' are derived display states.
CREATE TABLE txn (
  id               INTEGER PRIMARY KEY,
  guid             TEXT NOT NULL UNIQUE,            -- client-generated
  idempotency_key  TEXT UNIQUE,                    -- duplicate guard (E14)
  date_local       TEXT NOT NULL,                  -- 'YYYY-MM-DD' (user's calendar date)
  status           TEXT NOT NULL CHECK (status IN ('draft','pending','posted')),
  txn_type         TEXT NOT NULL CHECK (txn_type IN
                     ('income','expense','transfer','adjustment','refund','reversal')),
  payee_id         INTEGER REFERENCES payee(id),
  note             TEXT,
  payload_json     TEXT,            -- draft/pending shell data (accounts,
                                    -- amounts, links); NULL once posted
  void_reason      TEXT,                           -- on reversal rows: why
  reverses_txn_id  INTEGER UNIQUE REFERENCES txn(id),  -- one reversal per entry, EVER (INV-9)
  refund_of_txn_id INTEGER REFERENCES txn(id),      -- refund link (cumulative caps, E17)
  supersedes_txn_id INTEGER REFERENCES txn(id),    -- correction chain (E10)
  created_at       INTEGER NOT NULL,               -- UTC epoch millis (entry creation)
  posted_at        INTEGER,                        -- UTC epoch millis (post transition)
  updated_at       INTEGER NOT NULL                -- UTC epoch millis (last mutation)
);
-- Domain rules (enforced in core:domain, re-checked by integrity self-check):
--   * posting rows may exist only for status = 'posted'
--   * a reversal row must reference a posted, not-yet-reversed original
--   * refunds must not exceed the original amount per category account

-- Postings: one journal line; amounts positive; side says debit/credit.
-- IMMUTABLE: no UPDATE or DELETE path exists (INV-7); optional triggers
-- raise on any attempted mutation as defence in depth.
CREATE TABLE posting (
  id              INTEGER PRIMARY KEY,
  txn_id          INTEGER NOT NULL REFERENCES txn(id),
  account_id      INTEGER NOT NULL REFERENCES account(id),
  side            TEXT NOT NULL CHECK (side IN ('debit','credit')),
  amount_minor    INTEGER NOT NULL CHECK (amount_minor > 0),   -- in account/entry currency
  currency_code   TEXT NOT NULL REFERENCES currency(code),
  amount_base_minor INTEGER NOT NULL CHECK (amount_base_minor > 0), -- INR equiv
  fx_rate         TEXT,            -- exact decimal text, rate applied (NULL if base)
  rate_as_of      INTEGER,          -- UTC epoch millis: which rate snapshot was used
  sort_order      INTEGER NOT NULL DEFAULT 0
);
-- Balance of any account = SUM over ALL postings (never filtered by status
-- or type). Defensive view used by every balance query:
CREATE VIEW v_posted_posting AS
  SELECT p.* FROM posting p JOIN txn t ON t.id = p.txn_id WHERE t.status = 'posted';

-- Append-only audit trail: one row per lifecycle event, ever (finding F-003).
CREATE TABLE txn_events (
  id           INTEGER PRIMARY KEY,
  txn_id       INTEGER NOT NULL REFERENCES txn(id),
  event_type   TEXT NOT NULL CHECK (event_type IN
                 ('created','posted','voided','reversed','corrected',
                  'refunded','confirmed','skipped','discarded',
                  'instance_edited','date_corrected')),
  actor        TEXT NOT NULL CHECK (actor IN ('user','system','recurring')),
  occurred_at  INTEGER NOT NULL,     -- UTC epoch millis
  payload_json TEXT NOT NULL         -- snapshot: what the actor did
);

CREATE TABLE tag (
  id   INTEGER PRIMARY KEY,
  name TEXT NOT NULL UNIQUE
);

CREATE TABLE txn_tag (
  txn_id INTEGER NOT NULL REFERENCES txn(id),
  tag_id INTEGER NOT NULL REFERENCES tag(id),
  PRIMARY KEY (txn_id, tag_id)
);

-- Recurring rules: the definition. The RUN BOOK lives in recurring_instance
-- (v0.1 kept only next_run_at on the rule — crash-unsafe, finding F-005).
CREATE TABLE recurring_rule (
  id            INTEGER PRIMARY KEY,
  frequency     TEXT NOT NULL CHECK (frequency IN ('weekly','monthly','quarterly','yearly')),
  day_of_month  INTEGER CHECK (day_of_month BETWEEN 1 AND 31), -- clamps to month length
  weekday       INTEGER CHECK (weekday BETWEEN 0 AND 6),       -- for weekly
  next_run_at   INTEGER NOT NULL,      -- UTC epoch millis (scheduler hint)
  auto_post     INTEGER NOT NULL DEFAULT 0,
  template_json TEXT NOT NULL,         -- entry template (accounts, amount, category…)
  active        INTEGER NOT NULL DEFAULT 1,
  created_at    INTEGER NOT NULL,
  updated_at    INTEGER NOT NULL
);

-- Recurring occurrences: UNIQUE(rule, date) makes materialisation
-- exactly-once across crashes, retries and reinstalls (P10).
CREATE TABLE recurring_instance (
  id              INTEGER PRIMARY KEY,
  rule_id         INTEGER NOT NULL REFERENCES recurring_rule(id),
  scheduled_date  TEXT NOT NULL,       -- 'YYYY-MM-DD' (local calendar date)
  state           TEXT NOT NULL CHECK (state IN ('pending','confirmed','skipped')),
  override_json   TEXT,                 -- instance edits (template untouched)
  materialised_txn_id INTEGER REFERENCES txn(id),  -- set on confirm
  created_at      INTEGER NOT NULL,
  updated_at      INTEGER NOT NULL,
  UNIQUE (rule_id, scheduled_date)
);

CREATE TABLE budget (
  id            INTEGER PRIMARY KEY,
  name          TEXT NOT NULL,
  account_id    INTEGER NOT NULL REFERENCES account(id),  -- category account
  currency_code TEXT NOT NULL REFERENCES currency(code),
  amount_minor  INTEGER NOT NULL CHECK (amount_minor > 0),
  period        TEXT NOT NULL CHECK (period IN ('monthly')),
  anchor_day    INTEGER NOT NULL DEFAULT 1,   -- period start anchor
  rollover      INTEGER NOT NULL DEFAULT 0,
  active_from   TEXT NOT NULL                  -- 'YYYY-MM-DD'
);

CREATE TABLE savings_goal (
  id            INTEGER PRIMARY KEY,
  name          TEXT NOT NULL,
  target_minor  INTEGER NOT NULL CHECK (target_minor > 0),
  currency_code TEXT NOT NULL REFERENCES currency(code),
  target_date   TEXT,                          -- 'YYYY-MM-DD', optional
  linked_account_id INTEGER REFERENCES account(id),
  start_snapshot_minor INTEGER NOT NULL DEFAULT 0
);

-- Rate register: snapshot provenance for every conversion used.
CREATE TABLE exchange_rate (
  from_currency TEXT NOT NULL REFERENCES currency(code),
  to_currency   TEXT NOT NULL REFERENCES currency(code),
  rate          TEXT NOT NULL,       -- exact decimal text
  as_of         INTEGER NOT NULL,    -- UTC epoch millis
  source        TEXT NOT NULL CHECK (source IN ('manual','imported','api')),
  PRIMARY KEY (from_currency, to_currency, as_of)
);

CREATE TABLE attachment (
  id         INTEGER PRIMARY KEY,
  txn_id     INTEGER NOT NULL REFERENCES txn(id),
  file_name  TEXT NOT NULL,
  sha256     TEXT NOT NULL,
  size_bytes INTEGER NOT NULL,
  mime_type  TEXT NOT NULL
  -- blob itself lives outside SQLite in encrypted storage; manifest in DB
);

CREATE TABLE schema_version (
  version    INTEGER PRIMARY KEY,
  applied_at INTEGER NOT NULL
);
```

## Indexes

```sql
CREATE INDEX idx_posting_txn     ON posting(txn_id);
CREATE INDEX idx_posting_account ON posting(account_id);
CREATE INDEX idx_txn_date         ON txn(date_local);
CREATE INDEX idx_txn_status       ON txn(status);
CREATE INDEX idx_txn_type         ON txn(txn_type);
CREATE INDEX idx_txn_refund_of   ON txn(refund_of_txn_id);
CREATE INDEX idx_txn_supersedes  ON txn(supersedes_txn_id);
CREATE INDEX idx_events_txn      ON txn_events(txn_id);
CREATE INDEX idx_instance_rule   ON recurring_instance(rule_id, scheduled_date);
-- FTS over user text for search (SRC-01). Contentless: rows are maintained
-- by the repository layer on post; rebuilt on migration. (v0.1 declared a
-- duplicate 'tag'/'tags' column pair — finding F-012, fixed.)
CREATE VIRTUAL TABLE search_index USING fts5(
  txn_id, note, payee, category, tag,
  content=''
);
```

## Key derived queries (definitions, not stored truth)

```sql
-- Account balance (base minor units): sum of ALL postings, no status
-- filter — postings exist only for committed entries, so this is the
-- whole truth by construction (INV-6, harness P11):
--   debits − credits for debit-normal accounts (assets/expenses),
--   credits − debits for credit-normal (liabilities/income/equity).

-- FX account book value: replay postings in (date_local, txn.id) order —
-- in-flows add (native, base); out-flows release at the running average
-- (proven consistent by harness P06).

-- Running balance for ledger views: ordered window SUM over
-- (date_local, txn.id) with the account's opening equity entry included.

-- Net worth: Σ asset book balances − Σ liability book balances
-- (average-cost basis; the market view is derived and disclosed — never
-- journalled).

-- Historical/period reporting groups by date_local, never by UTC
-- timestamps — a device time-zone change cannot move an entry between
-- days (E32).
```

## Date and time semantics (finding F-004)

| Field | Type | Meaning |
| --- | --- | --- |
| `txn.date_local` | TEXT `YYYY-MM-DD` | The user's **calendar date** of the money event — what reports group by and what the user believes. Immutable once posted (a date change = reversal + repost, E32). |
| `txn.created_at` | INTEGER UTC millis | When the user first typed the entry. |
| `txn.posted_at` | INTEGER UTC millis | When the entry entered the journal. |
| `txn_events.occurred_at` | INTEGER UTC millis | When each lifecycle event happened (audit). |
| `recurring_instance.scheduled_date` | TEXT `YYYY-MM-DD` | The occurrence's local calendar date (idempotency key component). |
| `recurring_rule.next_run_at` | INTEGER UTC millis | Scheduler hint only — the instance table is the truth. |

Rules: financial reporting uses `date_local` exclusively; scheduling uses
UTC instants internally but materialises to local dates via the device's
current time zone; India has no DST, but a traveller's zone change never
re-dates existing entries (their `date_local` is fixed at entry time).

**Scope: one book per install.** The schema describes a single book with
one base currency (Phase 0.1 decision — a personal ledger's default).
Multiple books (personal + business) would require namespaced accounts
and a book selector; that is a future consideration with its own design,
not an MVP behaviour.

## Design decisions embedded here

- **No `balance` column anywhere** — balances are derived (D-005).
- **`amount_minor` + `amount_base_minor` both stored** — original currency
  is the truth; base equivalent is the reporting attribute (E12). The
  applied rate is snapshotted on the posting (`fx_rate`, `rate_as_of`),
  and rate provenance lives in the `exchange_rate` register.
- **`fx_rate` as decimal text** — no float drift for stored rates.
- **`status` is `draft|pending|posted`** — "voided"/"corrected" are derived
  from links; balance queries need no status filter (v0.1's stored
  `voided` status plus the required counter-entry would have double-counted
  the mirror — finding F-002).
- **`reverses_txn_id` is UNIQUE** — an entry is reversed at most once,
  enforced by the database itself (INV-9).
- **CHECK constraints** enforce what the engine also validates in the
  domain layer (defence in depth); the domain layer remains the primary
  gate because it produces better errors.
- **No `DELETE`** in any workflow: archive, void and link instead (E11).
  The only rows ever deleted are `draft`/`pending` shells that never
  entered the journal.
- **`idempotency_key UNIQUE`** implements E14 at the storage layer;
  recurring confirmations additionally key on `(rule_id, scheduled_date)`
  via the instance table.
- **Migrations:** every change to this schema ships with a forward
  migration + fixture test (`DATA_ARCHITECTURE.md` § 4); backups refuse
  newer schema versions than the app can read.
