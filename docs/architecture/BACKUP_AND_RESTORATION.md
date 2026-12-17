# BACKUP_AND_RESTORATION.md

> The user's books must survive device loss, app reinstall and bad days.
> Backups are local files the user owns — encrypted, verifiable, atomic.

## 1. Backup model

- **Format:** versioned `RICHY-BACKUP` container (`API_ARCHITECTURE.md` § 3)
  holding the complete journal export (accounts, entries, postings, payees,
  tags, rules, budgets, goals, rates) plus encrypted attachment blobs.
- **Crypto:** passphrase → key via **Argon2id** (memory-hard KDF,
  calibrated ~100 ms on mid-range devices); payload encrypted with
  **AES-256-GCM** (authenticated encryption); file header stores KDF
  parameters and a SHA-256 of the plaintext payload for verification.
- **No key escrow:** without the passphrase the backup cannot be opened;
  the UI says this plainly rather than pretending recovery exists
  (`../features/SECURITY_AND_PRIVACY.md`).
- **Output:** user-chosen location via the system file picker (SAF) — the
  user keeps the file; Richy Rich never holds it.

## 2. Restore semantics

1. Read file → decrypt → verify SHA-256 and schema version.
2. Show a summary of what will be restored (accounts, entries, range).
3. **Atomic swap:** the new database replaces the current one in a single
  transaction window; a failure mid-restore leaves the previous data intact
  (INV-4 applied at the restore level).
4. Conflict policy is explicit: restoring **replaces** current data — the
  dialog states this in plain language with the money-consequence tone
  (`../design/INTERACTION_SPECIFICATION.md`).

## 3. Scheduling (P1)

- Automatic backups (weekly/monthly, user-set) via WorkManager, writing to
  the user-chosen folder; the security status card shows backup freshness
  (`../features/SETTINGS.md`).
- The app never deletes old backups silently; rotation guidance only.

## 4. Verification

- **At creation:** the app immediately re-opens the just-written file and
  verifies it (decrypt + hash + trial parse) before reporting success.
- **On demand:** "Verify backup" opens any backup and reports its health
  without restoring.
- **Round-trip release gate:** export → fresh install → import must
  reproduce identical balances (MVP gate 7, `../product/MVP_SCOPE.md`).

## 5. Testing requirements

| Test | Gate |
| --- | --- |
| Wrong passphrase rejected gracefully, nothing applied | Every release |
| Corrupted file (flipped bytes) detected by GCM tag/hash | Every release |
| Kill during restore → previous data intact | Every release |
| Schema-version-newer-than-app refused with clear message | Every release |
| Round-trip identity (balances + counts) | Every release |

## 6. Future (post-MVP, Pro, separately assessed)

E2EE cloud backup to user-chosen storage (the same container, uploaded
encrypted) — design constraint: the provider must never be able to read the
payload; see `SYNCHRONISATION_PLAN.md`.
