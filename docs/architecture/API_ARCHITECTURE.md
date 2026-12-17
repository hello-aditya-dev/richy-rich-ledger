# API_ARCHITECTURE.md

> Richy Rich has no server API in the MVP — this document defines the
> internal contracts that make a future API possible, plus the two
> interface surfaces that do exist: deep links and the backup file format.

## 1. Internal service contracts (in-process "API")

The domain exposes use cases as an explicit contract; the UI can only talk
to these. This is the stable seam a future sync layer will sit behind.

| Contract | Purpose |
| --- | --- |
| `AccountingService.postEntry(draft): Result` | Validation → journal entry → atomic write (E13/E15) |
| `AccountingService.voidEntry(id, reason)` | Void + counter-entry (E11) |
| `AccountingService.refund(id, amount, target)` | Linked contra-entry (E6) |
| `LedgerService.observe(filter): Flow<LedgerPage>` | Reactive, running-balance queries |
| `ReportService.balanceAt(account, instant)` | Point-in-time balance |
| `ReportService.netWorth(basis)` | Net worth with disclosed conversion basis |
| `RecurringService.materialise(now)` | Pending entries from rules |
| `BackupService.create/restore/verify` | Encrypted backup lifecycle |

Design rules: results are typed (`ValidationError`, `DuplicateEntryError` …),
idempotent where meaningful, and synchronous-database-backed (no network
semantics — "offline" is not an error state).

## 2. Deep links (in-app)

```text
richy://txn/{id}          → transaction detail
richy://entry/new         → entry sheet (notifications, widgets later)
richy://pending/confirm   → pending recurring confirmations
richy://settings/backup   → backup & restore screen
```

- Links never bypass validation; they only navigate.
- Unvalidated inputs (unknown ids) land on a graceful state, never a crash.

## 3. Backup file format (versioned contract)

```text
RICHY-BACKUP v1
- header: format_version, app_version, created_at, kdf params, cipher
- payload (AES-256-GCM encrypted, passphrase-derived key):
    schema_version, full journal export (accounts, txns, postings,
    payees, tags, rules, budgets, goals, rates), attachment manifest
    (blobs stored alongside in the same container)
- trailer: SHA-256 of plaintext payload (integrity after decrypt)
```

Rules: restore verifies integrity **before** applying anything; partial
application is impossible (atomic swap); versions newer than the app are
refused with a clear message. See `BACKUP_AND_RESTORATION.md`.

## 4. Future sync API (sketch — not committed)

If cloud sync is ever approved (D-0011 assessment), the shape is
append-only journal replication:

- Each device holds a device id; every entry has `guid` + idempotency key
  (already in the schema).
- The server is a dumb, encrypted entry log — E2EE design target: the
  server stores ciphertext it cannot read.
- Conflict policy: journal entries never conflict (append-only); reference
  data (payees/tags) merges by name; the unit of conflict is metadata, not
  money.

This sketch is deliberately not a commitment; it exists so the MVP schema
does not preclude the option (`SYNCHRONISATION_PLAN.md`).
