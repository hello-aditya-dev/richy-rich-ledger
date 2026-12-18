# SECURITY_AND_PRIVACY.md

> Feature specification: in-app security and privacy. Priority P0 · MVP ·
> Free. This is the user-facing companion to
> `../architecture/SECURITY_ARCHITECTURE.md`.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Financial records are the most personal data on a phone |
| Value proposition | Bank-grade local protection with zero data harvesting |
| Complexity | Medium-High |
| Risks | Keystore edge cases; biometric UX friction; backup passphrase recovery |
| Dependencies | Android Keystore, biometric APIs, backup format |
| Testing | Lock bypass attempts; backup brute-force resistance; permission audit |

## App protection (P0)

- **App lock:** PIN/pattern plus biometric unlock; auto-lock after
  configurable inactivity; hide content in the app switcher (FLAG_SECURE).
- **Keystore-backed:** the key protecting the encrypted database and
  backups lives in the Android Keystore (StrongBox where available).

## Data privacy (P0)

- **No account, no cloud, no telemetry.** The app declares **no INTERNET
  permission at all** (Option A) — "cannot phone home" is a
  manifest-verifiable fact, not a promise
  (`../architecture/OFFLINE_FIRST_ARCHITECTURE.md`). Crash reporting is
  not in the MVP; support uses user-initiated diagnostics exports.
- **Never requested:** banking passwords, UPI PINs, OTPs, net-banking
  credentials (a hard product rule, stated in onboarding and marketing).
- Permissions: none at install for the core (camera and notifications are
  runtime, optional, off by default; the full matrix:
  `../architecture/OFFLINE_FIRST_ARCHITECTURE.md` § 4).
- **Export is a right** (`REPORTS_AND_EXPORTS.md`) — data hostage-taking is
  prohibited by decision D-010.

## Backups (P0)

- Encrypted backup files (authenticated encryption), user-held passphrase;
  restore verifies integrity before applying — no partial restores.
- Passphrase recovery is honest: without the passphrase the backup cannot
  be opened; the UI says so plainly rather than pretending recovery exists.

## Settings surface

- Security status card: lock state, backup freshness, last integrity
  check — trust made visible (journey J6).

## Acceptance criteria

1. With lock enabled, the app content is not visible on a locked device or
   in the app switcher (screenshot-suppressed).
2. A backup file cannot be decrypted without its passphrase (tested with
   wrong passphrase; graceful failure, no data applied).
3. A permissions audit shows no permission used beyond the documented set.
4. Fresh install, zero network: every feature used in the test script
   succeeds (airplane-mode gate, MVP_SCOPE).
