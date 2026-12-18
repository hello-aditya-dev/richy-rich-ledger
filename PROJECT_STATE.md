# PROJECT_STATE.md

> Authoritative snapshot of the current project state. Updated after every
> checkpoint (see `docs/context/CONTEXT_RECOVERY.md`). If this file
> conflicts with reality, **reality wins** — verify against the repository
> and fix this file.

- **Snapshot date:** 2026-12-18 (session S-009 — CI fully green on
  `affbb4f` run 50300018106; SQLCipher legacy-migration bug + test
  overclaim found by audit and FIXED; P0 slices 1/2/4/5/6 shipped;
  refunds + CSV-import scope conflicts recorded as D-REFUND-1 /
  D-CSVIMPORT-1 for the owner; 219 unit tests / 0 failures)
- **Planning repository:** https://github.com/hello-aditya-dev/richy-rich-ledger
  (public, branch `main`)
- **Development repository:** https://github.com/hello-aditya-dev/richy-rich-app
  (public, branch `main`) — holds all application code, tests, CI and ADRs
- **Overall phase:** Phase 1 implementation. **Track 0** complete except
  two hardware-only measurements; **Track 1 complete** (Gate 1 passed);
  **Track 2.1 complete** (app shell); **Track 2.2 complete** (app lock);
  **Track 2.3 spike landed** (ADR-0003, measurements recorded);
  **Track 2.4 complete** (RICHY-BACKUP v1 + integrity self-check);
  **Track 2.5 complete** (settings + base currency); **Track 2.6
  complete** (no-network hardening: CI audits built artifacts);
  **Track 2.7 ENGINE landed** (`b3beecc`: `EncryptedDatabase`
  atomic seal/open + 8 tests — lifecycle wiring, Keystore wrapping and
  on-device validation remain OPEN).

## Session S-007 progress

| Milestone | Scope | Status |
| --- | --- | --- |
| Recovery | Remote HEADs == S-006 SHAs (app `75a06bd`, ledger `9b673d0`) verified by clone + `ls-remote`; latest CI runs re-checked via authenticated API (app 50240447566 success, planning 50241518502 success); full local Gradle build reproduced green (132 unit tests, 0 failures) before any change | Complete |
| Track 2.5 settings + base currency | SettingsRepository (DB-backed book prefs), BackupService (SAF + container), SettingsViewModel, SettingsScreen (six groups, live previews), FirstRunBaseCurrencyScreen, atomic `rebuildFromJournal`, 11 new tests on real SQLite | Complete (dev `f71a824`, pushed, remote-verified; CI run 50253046264 success) |
| Track 2.6 no-network hardening | NoEgressTest (3 tests), CI audits the BUILT artifacts: merged manifests + aapt2 APK permission dump vs approved matrix + dependency-graph scan + main-source scan | Complete (dev `b1ab1a5`, pushed, remote-verified; CI run 50254994590 success — all three jobs) |

## Verified facts (S-007)

- Remote HEADs at session start equalled the S-006 baseline exactly; no
  newer commits existed.
- Local full `./gradlew build` green at `f71a824`: **143 unit tests,
  0 failures** (56 domain + 31 database + 12 backup + 44 app), ktlint
  clean, detekt 0 code smells, no-INTERNET audit clean, release APK
  2.9 MB unsigned (R8).
- Track 2.5 additions: `app/settings` (SettingsRepository,
  BackupService, SettingsViewModel, SettingsModule, SettingsScreen,
  FirstRunBaseCurrencyScreen), DB settings-table persistence with
  backup/restore carry-over, first-run base-currency gate
  (zero-accounts-only, F-006), atomic restore (one SQLite transaction;
  failure rolls back completely), live locale/date previews, theme
  preference driving `RichyRichTheme` immediately, security status card
  wired to the Track 2.2 lock engine state.
- The restore wipe is the one authorized posting-table clear
  (INV-7 guards dropped/recreated inside the restore transaction;
  routine immutability preserved and re-tested).

## Push status

All commits in both repositories pushed and remote-verified. Working
credential: one-time push use only, chmod-600 gitignored sandbox file,
never in remote URLs/config/commits/logs — **exposed in chat during
S-003; the owner must rotate it** (owner action required; not claimable
by an agent).

## Approved decisions

D-001, D-002 (amended), D-003, D-013, and D-017 (owner-directed, S-003).
D-007/D-014 are implemented as the starter prompt directs; formal
ratification invited (unchanged).

## Known problems and blockers

1. **Owner actions:** rotate the chat-exposed credential; confirm FOMO
   identity (PENDING-1); formal ratification of D-007/D-014.
2. **Hardware-only measurements open** (P-06 60 fps / zero jank > 32 ms
   on the 10k-row scroll; P-01 cold start ≤ 2 s) — methodology in
   dev-repo ADR-0001; close only with real measurements.
3. **Live database at-rest encryption is NOT yet implemented**
   (explicit Track 2.7; ADR-0003 remains a spike — Candidate B
   provisional; on-device numbers OPEN). Customer beta is gated on this.
4. Design-system tokens remain PROPOSALS until the owner reviews the
   visual direction (per the design plan) — implementation proceeds with
   the tokens marked as such.
5. Settings Track 2.5 caveats recorded honestly: biometric enablement
   surface shows availability (the enrolment/setup UI lands with
   onboarding/lock-setup work in Track 3 scope); SAF backup/restore is
   unit-tested at the container+repository level on JVM — the
   instrumented on-device SAF round-trip remains device-pending like the
   rest of the androidTest suite.

## Exact next actions

1. **Track 2.7 — THE EXACT NEXT TASK:** live DB at-rest encryption —
   close the ADR-0003 implementation gap (Keystore-wrapped AES-256-GCM
   whole-file candidate) before any customer beta with real financial
   data. On-device measurement stays honestly OPEN.
2. **Track 3 P0 journeys** (accounts hub → entry flow → splits/voids →
   categories/payees → recurring → ledger → search → dashboard → CSV
   export), then Track 4 hardening/release.
3. **Track 3 P0 journeys** (accounts hub → entry flow → splits/voids →
   categories/payees → recurring → ledger → search → dashboard → CSV
   export), then Track 4 hardening/release.
4. Keep CI green on every push; keep the E1–E33 suite green on every
   commit; update this repository's state files at every milestone.
