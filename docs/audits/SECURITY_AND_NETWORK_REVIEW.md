# SECURITY_AND_NETWORK_REVIEW.md

> Phase 0.1 evidence: the security, privacy, backup and network-posture
> review. What was audited, what was found, what was decided, and what
> remains an honest limitation. Full details live in the corrected
> architecture documents; this file is the review record and decision
> summary.

## 1. The network decision (finding F-009) — resolved

**The v1 contradiction:** the foundation promised an app that "cannot
phone home" (no INTERNET permission) while planning in-app Pro payments,
crash-report upload, cloud backup, automatic FX rates and an in-app update
check — five features that all require the `INTERNET` permission, which is
a *normal install-time* permission: either it is declared (the app can
always communicate) or it is not (no code path can ever communicate).
There is no third option.

**The two coherent designs were compared** in
`../architecture/OFFLINE_FIRST_ARCHITECTURE.md` § 2:

| | Option A — strictly local | Option B — declared INTERNET |
| --- | --- | --- |
| Privacy guarantee | Manifest-verifiable ("check the APK") | A promise about behaviour |
| Pro payments | Browser checkout + offline-verified signed licence | In-app checkout possible |
| Crash reports | Dropped (user-initiated diagnostics export instead) | Possible |
| Cloud backup | Share sheet to the user's own cloud app | In-app upload possible |
| Auto FX rates | Deferred | Possible |
| Sync (future) | Impossible | Possible (with own assessment) |
| Attack surface | Zero network code paths | Every dependency networked |
| Infrastructure cost | Zero | Backend earlier |

**Selected (proposed for owner ratification — PENDING-1): Option A**, with
every planned feature through P2 given an honest no-network path
(browser licence flow, share-sheet backup, manual rates, browser update
hand-off, crash reporting dropped). The only capability that genuinely
requires Option B is multi-device synchronisation (D-011), already gated
behind its own assessment; if ever approved it ships as a clearly
messaged major update.

**Permissions matrix and data-egress table** are now part of the
architecture document (§ 4–5): no permissions at install; camera and
notifications runtime and off by default; a CI permission audit and
no-socket egress test make the guarantee enforceable, not aspirational.

## 2. Payment security (finding F-010) — resolved

The entitlement design (`../architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`)
keeps every payment secret server-side: the app ships only Ed25519
**public** keys and verifies licences offline; the minimal backend is a
serverless function behind the gateway's webhook. Forgery is
cryptographically impossible; licence tampering (any flipped byte) fails
verification; refunds revoke via a signed public list. The documented
honest tolerances: offline device limits are unenforceable (accepted at
this price point), and auto-renewing mandates are deferred without
network.

## 3. Cryptography and backup review — resolved with spikes scheduled

- **Key classes are now explicit** (`SECURITY_ARCHITECTURE.md` § 2):
  device-bound (Keystore) for the database and attachments, user-held
  (passphrase-derived) for backups, public (bundled) for licences — with
  the device-migration story for each.
- **No custom cryptography anywhere**: platform Keystore, AES-256-GCM,
  standard Argon2id, Conscrypt — all maintained implementations.
- **Nonce discipline** specified (96-bit random per encryption; 2^32
  per-key budget — trivially satisfied) and made a unit property.
- **Argon2id calibration honestly re-scoped**: v1's "~100 ms on
  mid-range" under-stated low-end latency; the Phase 3 spike now calibrates
  to ≤ 500 ms **on the named low-end reference device** and records the
  parameters.
- **Backup container fully specified** (`BACKUP_AND_RESTORATION.md` § 1):
  versioned header, KDF parameters stored in-file (old backups stay
  readable), key_check for fast wrong-passphrase rejection, counts for the
  restore preview, GCM tags + payload hash, compatibility rules, and the
  six release-gate tests including bit-flip corruption and kill-mid-restore.

## 4. Threat-model review result

The v1 threat table was directionally sound; Phase 0.1 hardened it:
tamper rows (modified DB/attachments/backups), the developer-honesty row,
the forgotten-passphrase row, and the clock-manipulation row
(licence trust-max policy). Testing requirements now include lock bypass,
licence forgery, nonce discipline and the egress audit.

**Honest limitations stated rather than hidden:** app-lock is a privacy
boundary, not an encryption boundary (root defeats it; the database is
encrypted regardless); a wrong passphrase means an unreadable backup by
design (no escrow); revocation without network works only when the user
sees the list (stated plainly); and the security posture assumes a
correctly implemented Keystore by the OS — the attack surface the app
itself controls is what the audits cover.

## 5. Outstanding security items (with owners)

| Item | Owner | When |
| --- | --- | --- |
| Option A ratification | Owner (PENDING-1) | before Phase 3 |
| Encryption-mechanism spike (SQLCipher-style vs Keystore-wrapped file) with low-end benchmarks | Implementation Phase 3 | Track 2 |
| Argon2id calibration measurement | Implementation Phase 3 | Track 2 |
| Professional security review before commercial launch | Owner (pending decision 7) | before Phase 11 |
