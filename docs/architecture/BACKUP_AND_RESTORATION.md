# BACKUP_AND_RESTORATION.md

> The user's books must survive device loss, app reinstall and bad days.
> Backups are local files the user owns — encrypted, verifiable, atomic.
> Phase 0.1: the container format is now specified to implementation depth
> (versioning, metadata, KDF parameters, nonces, authentication,
> compatibility rules — directive § 7) and the key classes are defined in
> `SECURITY_ARCHITECTURE.md` § 2.

## 1. Backup container format (RICHY-BACKUP v1)

```text
RICHY-BACKUP v1
┌──────────────────────────────────────────────────────────────┐
│ Header (PLAINTEXT JSON, UTF-8)                                │
│  format_version: 1            (int — this spec)               │
│  app_version: "1.2.0"         (semver that created the file)  │
│  created_at: 1797648000000     (UTC epoch millis)             │
│  schema_version: 2            (DB schema the payload carries) │
│  kdf: {"algo": "argon2id", "salt": "<b64 16B>",               │
│        "m": 65536, "t": 3, "p": 1}   (calibrated parameters)  │
│  cipher: {"algo": "aes-256-gcm", "nonce": "<b64 12B>",        │
│           "key_check": "<b64 GCM tag over fixed plaintext>"}  │
│  payload_sha256: "<hex>"       (hash of plaintext payload)    │
│  counts: {"accounts": n, "txns": n, "postings": n, …}         │
├──────────────────────────────────────────────────────────────┤
│ Payload (AES-256-GCM encrypted, Argon2id(passphrase, salt))   │
│   full journal export: accounts, txns, postings, payees,      │
│   tags, rules, instances, budgets, goals, rates, events        │
│   settings (incl. base currency)                               │
│   attachment manifest + encrypted attachment blobs             │
│   licence (the user owns it; it contains no personal data)     │
├──────────────────────────────────────────────────────────────┤
│ Trailer: GCM authentication tag(s) + payload_sha256 repeated   │
└──────────────────────────────────────────────────────────────┘
```

Design rules:

- **The header is plaintext** so version, KDF parameters and counts are
  readable before any expensive work; **the key_check blob** lets the app
  verify the passphrase (GCM tag over a fixed constant) before
  decrypting the whole payload — a wrong passphrase fails in
  milliseconds without a decryption attempt, and constant-time
  comparison avoids leaking information.
- **The nonce** is fresh per backup from the CSPRNG (12 bytes, GCM
  standard); the one-key/2^32-encryption budget rule makes collisions
  negligible (`SECURITY_ARCHITECTURE.md` § 3).
- **Payload hash** detects corruption even in unencrypted future
  variants; GCM tags detect any tampering of the encrypted stream.
- **Counts in the header** power the restore preview ("3 accounts, 812
  entries, 2025-08-01 → 2027-12-01") without decryption beyond the
  key_check.
- **Compatibility:** restore refuses `format_version` or `schema_version`
  newer than the app can understand, with a plain-language message;
  older versions restore forward-only (the migration path applies). The
  app never writes a format it cannot itself read back.

## 2. Restore semantics

1. Read header → check versions → verify passphrase via `key_check`
   (rate-limited: five attempts, then a cooling period — no online
   lockout needed).
2. Decrypt payload (one streaming pass) → verify GCM tag → verify
   `payload_sha256`.
3. Show the restore preview (counts, date range, base currency) — the
   user sees what will change.
4. **Atomic swap:** the new database is built and verified beside the
   old one, then swapped in a single step; a failure at any point leaves
   the previous data intact (INV-4 applied at the restore level).
5. Conflict policy is explicit: restoring **replaces** current data —
   the dialog states this in plain language with the money-consequence
   tone (`../design/INTERACTION_SPECIFICATION.md`), and the app offers a
   safety backup of the current state first.
6. After restore, the integrity self-check runs automatically
   (`DATA_MODEL_VERIFICATION.md` § 3) and reports a trust surface.

## 3. Scheduling (P1)

- Automatic backups (weekly/monthly, user-set) via WorkManager, writing
  to the user-chosen folder via the system file picker (SAF); the
  security status card shows backup freshness (`../features/SETTINGS.md`).
- The app never deletes old backups silently; rotation guidance only.
- No network is involved at any point (Option A): "cloud backup" is the
  user sharing the encrypted file with their own cloud app
  (`OFFLINE_FIRST_ARCHITECTURE.md` § 2).

## 4. Verification

- **At creation:** the app immediately re-opens the just-written file and
  verifies it (header parse + key_check + GCM tag + hash + trial parse)
  before reporting success.
- **On demand:** "Verify backup" opens any backup and reports its health
  without restoring.
- **Round-trip release gate:** export → fresh install → import must
  reproduce identical balances (MVP gate 7, `../product/MVP_SCOPE.md`;
  domain-level proof already runs in the verification harness, property
  P09).

## 5. Testing requirements

| Test | Gate |
| --- | --- |
| Wrong passphrase rejected gracefully within milliseconds, nothing applied | Every release |
| Corrupted file (any flipped byte) detected by GCM tag/hash with a precise message | Every release |
| Kill during restore → previous data intact (atomic swap test) | Every release |
| Schema-version-newer-than-app refused with clear message | Every release |
| Round-trip identity (balances + counts + book values) | Every release |
| KDF parameter drift: a backup made with old parameters still restores | Every release |

## 6. Future (post-MVP, Pro, separately assessed)

E2EE cloud backup to user-chosen storage (the same container, uploaded
encrypted by the user's own cloud app today; an assisted flow only under
an Option B decision) — design constraint: the provider must never be
able to read the payload; see `SYNCHRONISATION_PLAN.md`.
