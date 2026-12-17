# SECURITY_ARCHITECTURE.md

> Security for an app whose product is sensitive financial records.
> "Security cannot be postponed until after the MVP" — this is the plan
> that makes the MVP itself secure. Privacy obligations are covered in
> `../business/LEGAL_AND_COMPLIANCE.md`.

## 1. Threat model (plain language)

| Adversary | Vector | Mitigation |
| --- | --- | --- |
| Casual snooper | Picks up unlocked phone | App lock (PIN/pattern + biometric), FLAG_SECURE |
| Device thief | Steals phone, pulls data via ADB/root | At-rest encryption keyed via Android Keystore; no removable SD by default |
| Backup thief | Obtains backup file | AES-256-GCM + Argon2id passphrase; no key escrow |
| Malware on device | Screen scraping / accessibility abuse | Biometric gate; no accessibility service used by the app; Android 13+ restricted-settings makes sideloaded abuse harder (SRC-004) |
| Supply chain | Compromised dependency | Lockfiles, dependency audit, CI provenance, minimal dependency count |
| Network adversary | MITM / exfiltration | Core app requests **no** network permission — the strongest policy is no radio (`OFFLINE_FIRST_ARCHITECTURE.md`) |
| The developer | Curiosity / accidental logging | No telemetry by default; local logs only on user-initiated export; crash data opt-in and anonymised |

## 2. Data at rest

- **SQLite encryption:** the database file is encrypted with a key held in
  the **Android Keystore** (StrongBox where available), never in
  preferences or code. (Final choice between SQLCipher-style full-file
  encryption and Keystore-wrapped file encryption happens in Phase 3 spike;
  both meet the requirement.)
- **Attachments:** encrypted blobs outside the database, SHA-256
  manifested; tampering detectable by the integrity check.
- **Backups:** separate key model (passphrase-derived, user-held —
  `BACKUP_AND_RESTORATION.md`), so device compromise does not equal backup
  compromise.

## 3. Authentication and app protection

- Biometric unlock via **BiometricPrompt** (no custom biometric code);
  PIN/pattern fallback; auto-lock timeout configurable; app switcher
  privacy (content hidden).
- No user accounts exist in the MVP — there is nothing to phish.

## 4. Input and integrity

- Every entry passes domain validation (E13) before touching storage;
  CHECK constraints back the domain rules (defence in depth).
- Idempotency keys defeat double-posting (E14); atomicity defeats partial
  writes (E15).
- The integrity self-check (settings) verifies invariants INV-1..INV-8 on
  demand and after every restore.

## 5. Permissions policy

- Core app requests **no dangerous permissions**. Backups/exports use the
  system file picker (no storage permission). Notifications (reminders)
  are runtime-optional. Nothing else.

## 6. Supply chain and build

- Minimal dependencies; every dependency justifiable; lockfile-committed
  versions; automated dependency audit in CI; releases built only in CI
  from the repository (provenance), signed with a key that **never**
  touches the repository (`../engineering/RELEASE_ENGINEERING.md`).
- Secret scanning with push protection enabled on this repository since
  Stage A.

## 7. What the app will never do

Request banking passwords, UPI PINs or OTPs; scrape banks or SMS;
execute payments; collect personal data silently; hold user data hostage
(D-010). These prohibitions are product-level, not implementation
details.

## 8. Testing requirements

Bypass attempts (rooted device, intent probing), biometric failure paths,
backup brute-force (rate + wrong-passphrase behaviour), permission audit
(diff against declared list), and tamper tests (modified DB file, modified
attachment) — all in the security test pass
(`../engineering/TESTING_STRATEGY.md`).
