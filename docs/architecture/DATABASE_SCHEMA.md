# DATABASE_SCHEMA.md

> Proposed SQLite schema (types in SQLDelight style). Status: proposed
> (D-008) — implementation finalises names/indexes in Phase 3. Amounts are
> **integer minor units** (D-006). The journal mirrors the rules in
> `ACCOUNTING_ENGINE.md`.

## Tables

```sql
-- Currencies: exponent = minor units per major unit (ISO 4217).
CREATE TABLE currency (
  code        TEXT PRIMARY KEY,     -- 'INR', 'USD', 'JPY'
  exponent    INTEGER NOT NULL,    -- INR=2, JPY=0, BHD=3
  symbol      TEXT NOT NULL,
  name        TEXT NOT NULL
);

-- Chart of accounts: user money places AND categories are accounts (D-012).
CREATE TABLE account (
  id            INTEGER PRIMARY KEY,
  name          TEXT NOT NULL,
  type          TEXT NOT NULL CHECK (type IN ('asset','liability','income','expense','equity')),
  subtype       TEXT,              -- 'bank','cash','wallet','credit_card','loan', ...
  currency_code TEXT NOT NULL REFERENCES currency(code),
  parent_id     INTEGER REFERENCES account(id),   -- subcategory hierarchy
  icon          TEXT,
  color         TEXT,
  sort_order    INTEGER NOT NULL DEFAULT 0,
  archived_at   INTEGER,           -- NULL = active; set on archive (never delete)
  created_at    INTEGER NOT NULL,
  updated_at    INTEGER NOT NULL
);

-- Transaction header. Immutable once posted; edits = void + repost (E9/E10).
CREATE TABLE txn (
  id               INTEGER PRIMARY KEY,
  guid             TEXT NOT NULL UNIQUE,           -- client-generated
  idempotency_key  TEXT UNIQUE,                    -- duplicate guard (E14)
  date             INTEGER NOT NULL,               -- epoch millis (UTC)
  txn_type         TEXT NOT NULL CHECK (txn_type IN
                     ('income','expense','transfer','adjustment','refund','reversal')),
  status           TEXT NOT NULL CHECK (status IN ('pending','posted','voided')),
  payee_id         INTEGER REFERENCES payee(id),
  note             TEXT,
  void_reason      TEXT,
  voided_at        INTEGER,
  reverses_txn_id  INTEGER REFERENCES txn(id),     -- reversal link
  refund_of_txn_id INTEGER REFERENCES txn(id),     -- refund link
  created_at       INTEGER NOT NULL,
  updated_at       INTEGER NOT NULL
);

-- Postings: one journal line; amount always positive; side says debit/credit.
CREATE TABLE posting (
  id              INTEGER PRIMARY KEY,
  txn_id          INTEGER NOT NULL REFERENCES txn(id),
  account_id      INTEGER NOT NULL REFERENCES account(id),
  side            TEXT NOT NULL CHECK (side IN ('debit','credit')),
  amount_minor    INTEGER NOT NULL CHECK (amount_minor > 0),  -- in currency
  currency_code   TEXT NOT NULL REFERENCES currency(code),
  amount_base_minor INTEGER NOT NULL CHECK (amount_base_minor > 0), -- INR equiv
  fx_rate         TEXT,            -- rate applied (NULL if same as base)
  sort_order      INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE payee (
  id    INTEGER PRIMARY KEY,
  name  TEXT NOT NULL UNIQUE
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

CREATE TABLE recurring_rule (
  id            INTEGER PRIMARY KEY,
  frequency     TEXT NOT NULL CHECK (frequency IN ('weekly','monthly','quarterly','yearly')),
  day_of_month  INTEGER,           -- for monthly; clamps to month length
  weekday       INTEGER,           -- for weekly
  next_run_at   INTEGER NOT NULL,
  auto_post     INTEGER NOT NULL DEFAULT 0,
  template_json TEXT NOT NULL,     -- entry template (accounts, amount, category…)
  active        INTEGER NOT NULL DEFAULT 1,
  created_at    INTEGER NOT NULL,
  updated_at    INTEGER NOT NULL
);

CREATE TABLE budget (
  id            INTEGER PRIMARY KEY,
  account_id    INTEGER NOT NULL REFERENCES account(id),  -- category account
  amount_minor  INTEGER NOT NULL CHECK (amount_minor > 0),
  period        TEXT NOT NULL CHECK (period IN ('monthly')),
  rollover      INTEGER NOT NULL DEFAULT 0,
  active_from   INTEGER NOT NULL
);

CREATE TABLE savings_goal (
  id            INTEGER PRIMARY KEY,
  name          TEXT NOT NULL,
  target_minor  INTEGER NOT NULL CHECK (target_minor > 0),
  target_date   INTEGER,
  linked_account_id INTEGER REFERENCES account(id),
  start_snapshot_minor INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE exchange_rate (
  from_currency TEXT NOT NULL REFERENCES currency(code),
  to_currency   TEXT NOT NULL REFERENCES currency(code),
  rate          TEXT NOT NULL,      -- stored as decimal text, exact
  as_of         INTEGER NOT NULL,
  source        TEXT NOT NULL DEFAULT 'manual'
);

CREATE TABLE attachment (
  id            INTEGER PRIMARY KEY,
  txn_id        INTEGER NOT NULL REFERENCES txn(id),
  file_name     TEXT NOT NULL,
  sha256        TEXT NOT NULL,
  size_bytes    INTEGER NOT NULL,
  mime_type     TEXT NOT NULL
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
CREATE INDEX idx_txn_date        ON txn(date);
CREATE INDEX idx_txn_status      ON txn(status);
CREATE INDEX idx_txn_type        ON txn(txn_type);
-- FTS over user text for search (SRC-01 … search requirements):
CREATE VIRTUAL TABLE search_index USING fts5(
  note, payee, category, tag, tags,
  content=''
);
```

## Key derived queries (definitions, not stored truth)

```sql
-- Account balance (minor units, in account currency):
--   debits − credits for debit-normal accounts (assets/expenses),
--   credits − debits for credit-normal (liabilities/income/equity).

-- Running balance for ledger views: ordered window SUM over
-- (date, txn.id) with the account’s opening equity entry included.

-- Net worth: Σ asset balances − Σ liability balances,
-- each converted at its stored last-known rate (disclosed basis).
```

## Design decisions embedded here

- **No `balance` column anywhere** — balances are derived (D-005).
- **`amount_minor` + `amount_base_minor` both stored** — original currency
  is the truth; base equivalent is the reporting attribute (E12).
- **`fx_rate` as decimal text** — no float drift for stored rates.
- **CHECK constraints** enforce what the engine also validates in the
  domain layer (defence in depth); the domain layer remains the primary
  gate because it produces better errors.
- **No `DELETE`** in any workflow: archive, void and link instead
  (E11). `idempotency_key UNIQUE` implements E14 at the storage layer.
