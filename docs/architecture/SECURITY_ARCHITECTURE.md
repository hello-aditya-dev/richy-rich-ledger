# SECURITY_ARCHITECTURE.md

> Security for an app whose product is sensitive financial records.
> "Security cannot be postponed until after the MVP" — this is the plan
> that makes the MVP itself secure. Phase 0.1 additions: the network
> posture is now consistent (Option A — the app declares no INTERNET
> permission, so "cannot phone home" is a manifest-verifiable fact, not a
> promise), the cryptographic design is specified to implementation depth
> (nonces, KDF parameters, key classes, rotation), and its practicality
> on low-end devices is addressed. Privacy obligations:
> `../business/LEGAL_AND_COMPLIANCE.md`.

## 1. Threat model

| Adversary | Vector | Mitigation |
| --- | --- | --- |
| Casual snooper | Picks up unlocked phone | App lock (PIN/pattern + biometric), FLAG_SECURE (app-switcher privacy) |
| Device thief | Steals phone, pulls data via ADB/root | At-rest encryption keyed via Android Keystore (StrongBox where available); no removable SD writes by default |
| Backup thief | Obtains backup file | AES-256-GCM + Argon2id passphrase; no key escrow; rate-limited unlock attempts on the restore screen |
| Malware on device | Screen scraping / accessibility abuse | Biometric gate; the app uses no accessibility service; Android 13+ restricted-settings makes sideloaded abuse harder (SRC-004) |
| Supply chain | Compromised dependency | Minimal dependency count, lockfiles, hash-pinned security-sensitive deps, CI dependency audit, provenance builds |
| Network adversary | MITM / exfiltration | **The app declares no INTERNET permission** — there is no radio path (Option A; `OFFLINE_FIRST_ARCHITECTURE.md`) |
| The developer | Curiosity / accidental logging | No telemetry by default; local ring-buffered logs only; user-initiated diagnostics export contains no amounts by default and previews before sharing |
| The user's future self | Forgotten passphrase | Honest UI: no escrow, no recovery service — stated at backup creation and in support docs |
| Physical tamper | Modified database file | GCM authentication tags detect any byte change; the integrity self-check (SET-03) reports tampering as a designed trust surface |

## 2. Data at rest — the key classes (who holds what)

| Key | Class | Lives in | Survives device change? |
| --- | --- | --- | --- |
| Database encryption key | Device-bound | Android Keystore (StrongBox when available), non-exportable | **No** — a new device re-keys its own database; data moves via backups |
| Backup payload key | User-held (derived) | Argon2id(passphrase, per-backup salt) — never stored | **Yes** — whoever knows the passphrase can restore |
| Licence verification | Public-key (non-secret) | Bundled with the app | Yes (ships in the app) |
| Attachment blobs | Device-bound (same as DB) | Encrypted with a Keystore-held key; manifest hashed | Via backup container |

Rules: no custom cryptography anywhere — Android Keystore, platform
AES-256-GCM, Conscrypt and the standard Argon2id implementation only;
every primitive is a maintained, audited implementation. Key rotation:
the database key may re-key (decrypt + re-encrypt in one transaction)
after a security event; backup keys rotate naturally (each backup
derives from its own salt); licence keys rotate by key id
(`PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md` § 2).

## 3. Cryptographic specification (implementation-ready)

- **SQLite encryption:** database file encrypted with AES-256-GCM using a
  Keystore-held key. Final mechanism (SQLCipher-style full-file vs
  Keystore-wrapped file encryption) is decided by the Phase 3 spike with
  the low-end device benchmark as the criterion; both satisfy the
  requirement, and the choice is recorded as an ADR then.
- **Nonces:** every GCM encryption uses a fresh 96-bit random nonce from
  the platform CSPRNG. Nonce collision risk under a per-key random-nonce
  regime is bounded by the birthday bound — at 2^32 encryptions per key
  the collision probability stays below 2^-32; the app will never
  approach this (per-backup, per-attachment encryptions). The rule
  "one key, at most 2^32 encryptions, then re-key" is documented and
  trivially satisfied.
- **Backup KDF:** Argon2id, per-backup 16-byte random salt, parameters
  calibrated at Phase 3 to a **≤ 500 ms derivation on the low-end
  reference device** (initial calibration target: m=64 MiB, t=3, p=1;
  measured and recorded in the spike report — v1's "~100 ms on mid-range"
  under-stated low-end latency). Parameters are stored **in the backup
  header** so old backups remain readable after future calibration
  changes.
- **Integrity:** GCM authentication tags on every encrypted stream +
  SHA-256 of the plaintext payload in the trailer (belt and braces:
  detect corruption even before decryption) + the full container format
  in `BACKUP_AND_RESTORATION.md`.
- **Practicality on low-end devices:** AES-256-GCM is hardware-accelerated
  on every reference device class (ARMv8 crypto extensions); Argon2id at
  the calibrated parameters costs a one-time sub-second wait per backup
  create/verify — acceptable for a deliberate action. The Phase 3 spike
  measures: cold-open time of the encrypted DB, backup create/restore
  time at 10k entries, and Argon2id derivation on the low-end reference;
  budgets that fail trigger the documented fallback (lower memory
  parameter, never a weaker KDF than Argon2id).

## 4. Authentication and app protection

- Biometric unlock via **BiometricPrompt** (no custom biometric code);
  PIN/pattern fallback; auto-lock timeout configurable; app-switcher
  privacy (content hidden, FLAG_SECURE).
- **No user accounts exist in the MVP** — there is nothing to phish.
- App-lock bypass testing (rooted device, intent probing, direct-boot
  states) is part of the security test pass; the lock is a privacy
  boundary, honestly documented as such (the data underneath is
  encrypted regardless).

## 5. Input and integrity

- Every entry passes domain validation (E13) before touching storage;
  CHECK constraints back the domain rules (defence in depth).
- Idempotency keys defeat double-posting (E14); atomicity defeats partial
  writes (E15); the unique-reversal constraint defeats double voids
  (INV-9).
- The integrity self-check (settings) verifies the journal invariants on
  demand and after every restore (`DATA_MODEL_VERIFICATION.md` § 3).

## 6. Permissions policy

- Core app requests **no permissions at install**. Camera (licence QR
  scan) and notifications (reminders) are runtime and off by default.
  The complete matrix and egress table:
  `OFFLINE_FIRST_ARCHITECTURE.md` § 4–5.

## 7. Supply chain and build

- Minimal dependencies; every dependency justifiable in review;
  lockfile-committed versions; hash-pinning for anything
  security-sensitive; automated dependency audit in CI.
- Releases built only in CI from the repository (provenance from commit
  to artifact), signed with a key that **never** touches the repository
  (`../engineering/RELEASE_ENGINEERING.md`).
- Secret scanning with push protection has been enabled on this
  repository since Stage A.

## 8. What the app will never do

Request banking passwords, UPI PINs or OTPs; scrape banks or SMS; execute
payments; collect personal data silently; hold user data hostage
(D-010). These prohibitions are product-level, not implementation
details.

## 9. Testing requirements

Bypass attempts (rooted device, intent probing), biometric failure
paths, backup brute-force behaviour (rate limiting + constant-time
rejection), permission audit (diff against the matrix), tamper tests
(modified DB file, modified attachment, bit-flipped backup), GCM
replay/nonce discipline (unit property: no nonce reuse under the key
budget), and the egress audit (no socket ever opened) — all in the
security test pass (`../engineering/TESTING_STRATEGY.md`).
