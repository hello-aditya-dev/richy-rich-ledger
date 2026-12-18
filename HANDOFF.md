# HANDOFF.md

> The handoff from the most recent work session. A completely fresh agent
> must be able to continue immediately from this file. It is updated at the
> end of every session and whenever the next-session state changes.
> Never write vague instructions like "continue developing the project" —
> this file names exact files and tasks.

## Session S-005 — 2026-12-18 — Track 2.1 app shell (closed out by S-006)

### 1. Session objective

Execute the owner's continuation directive: recover the verified S-004
state, then implement Track 2.1 (app shell, four-tab navigation, central
hero-add action, Hilt wiring) and continue through Track 2 in order.

### 2. Actual accomplishments

- **Baseline recovered:** remote HEADs == S-004 SHAs (app `1c387c9`,
  ledger `afc49ea`); Python harness 46/46 reproduced; full local Gradle
  build green after rebuilding the sandbox toolchain (user-space JDK 21 +
  Android SDK platform 37.2/build-tools 37.0.0).
- **Repository hygiene** (`da5e258`): removed the 4 tracked
  `.kotlin/sessions/*.salive` compiler artifacts and added the `.kotlin/`
  gitignore rule. CI run 50221185510 green.
- **Track 2.1 implemented** (`cb50104`): `RichyRichApplication`
  (`@HiltAndroidApp`), `MainActivity` (edge-to-edge themed shell), Hilt
  `DatabaseModule` (SQLDelight `AndroidSqliteDriver` over the generated
  schema + `JournalRepository` singleton), four-tab shell
  (`RichyRichAppShell`: Home/Ledger/Insights/More, cross-fade within the
  ≤350 ms motion envelope, per-tab saveable state), raised central
  hero-add FAB opening a ModalBottomSheet entry sheet (amount-first,
  draft survives process death), `RRTabScreen` surfaces with NO fabricated
  financial figures, Ledger tab keeps the 10k-row prototype, `RRTabTest`
  (3 unit tests) + `AppShellNavigationTest` (instrumented navigation
  smoke). CI run 50227238229 **green** (all three jobs).
- **Toolchain findings** (recorded in the dev repo version catalog +
  gradle.properties): kapt is incompatible with AGP 9 built-in Kotlin →
  Hilt via **KSP 2.2.10-2.0.2**; repo Kotlin unified at **2.2.10** (AGP
  9.5.3's built-in version; a 2.5.0 mix broke `hiltJavaCompileDebug` with
  kotlin-metadata version errors); `android.disallowKotlinSourceSets=false`
  for KSP source registration; detekt CI invocation now passes explicit
  source inputs so SQLDelight generated code is never linted.
- The session ended mid-loop right after the Track 2.1 push; this close-out
  checkpoint (state files, backlog, session log, changelog) was completed
  by S-006 as directed.

### 3. Files created/modified (dev repo, `cb50104`)

`RichyRichApplication.kt`, `MainActivity.kt`, `di/DatabaseModule.kt`,
`app/navigation/RRTab.kt`, `app/navigation/RRTabSpec.kt`,
`app/ui/RichyRichAppShell.kt`, `app/ui/RRTabScreen.kt`,
`app/ui/EntrySheetContent.kt`, `app/ui/AmountField.kt`,
`res/values/strings.xml`, `AndroidManifest.xml` (application name),
`app/build.gradle.kts`, root `build.gradle.kts`, `gradle.properties`,
`gradle/libs.versions.toml`, `.github/workflows/ci.yml` (detekt inputs),
`config/detekt/detekt.yml`, `app/src/test/.../RRTabTest.kt`,
`app/src/androidTest/.../AppShellNavigationTest.kt`.

### 4. Unfinished tasks (exact next actions)

1. **Track 2.2 — THE EXACT NEXT TASK (S-006):** app lock per
   `docs/architecture/SECURITY_ARCHITECTURE.md` and
   `docs/features/SECURITY_AND_PRIVACY.md` (read them before coding):
   PIN lock, BiometricPrompt, FLAG_SECURE, failed-attempt lockout policy,
   no plaintext secrets (Keystore integration), lock-state machine across
   backgrounding/process death/task switching, lock-bypass tests,
   accessibility, a polished lock screen in the design system.
2. **Track 2.3:** encryption spike ADR + Argon2id calibration on the
   reference low-end device (measurements recorded in the dev repo).
3. **Track 2.4:** RICHY-BACKUP v1 container + round-trip/atomic-restore
   tests + integrity self-check.
4. **Track 2.5:** settings + base currency (E8 defaults INR/en-IN).
5. **Track 2.6:** no-network enforcement hardening (merged-manifest +
   dependency + APK permission audits stay green).
6. **Track 3 P0 journeys** after Track 2 (accounts → entry flow → ledger →
   search → dashboard → recurring → CSV export).

### 5. Owner actions outstanding

Rotate the chat-exposed credential (S-003 token; only the owner can);
confirm the FOMO reference identity (PENDING-1); formal ratification of
D-007/D-014; supply reference-hardware measurements for P-06/P-01 when
available (methodology in dev ADR-0001).

### 6. Last verified commits

**Development repository** (all pushed, remote-verified):
`1c387c9` (design system, S-004) → `da5e258` (repo hygiene, S-005; CI
run 50221185510 green) → `cb50104` (Track 2.1, S-005; CI run 50227238229
green — build+unit tests, ktlint+detekt, no-INTERNET audit all passed).
**Planning repository:** `e833a04` (S-005 session-start; docs-integrity
run 50221163395 green) → this S-005 close-out + S-006 start checkpoint.

## Session S-006 — 2026-12-18 — Track 2.2/2.3/2.4 (closed)

Track 2.2 app lock (`3135ccd`, CI 50233954909), Track 2.3 encryption
spike (`f2d66d6`, CI 50235564224, ADR-0003 with measured baselines,
on-device numbers OPEN), Track 2.4 RICHY-BACKUP v1 + integrity
self-check (`75a06bd`, CI 50240447566). Full details preserved in
`docs/context/SESSION_LOG.md` (S-006 entries).

## Session S-007 — 2026-12-18 — Track 2.5 settings + base currency (closed)

- Recovery: remote HEADs == S-006 baselines (verified by clone +
  `ls-remote`); CI re-confirmed; local build reproduced green (132
  tests, 0 failures) before changes.
- **Track 2.5 COMPLETE** (dev `f71a824`, pushed, remote-verified; CI run
  50253046264): SettingsRepository (DB-settings-table persistence,
  backup/restore carry-over, first-run base-currency gate — immutable
  after first account), BackupService + atomic `rebuildFromJournal`
  (one-transaction restore, failure rolls back), SettingsScreen (six
  groups per SETTINGS.md: ledger profile with live previews,
  appearance, security status card wiring the 2.2 engine, data
  [SAF backup/restore with explicit destructive confirmation +
  integrity self-check], behaviour, about), FirstRunBaseCurrencyScreen,
  theme preference driving the Compose theme immediately. 11 new tests
  on real SQLite; repo total 143, 0 failures; ktlint + detekt clean;
  release APK 2.9 MB unsigned.
- Honest caveats: on-device SAF round-trip + biometric enrolment UI +
  PIN setup UI are device/Track-3 work; live DB at-rest encryption is
  NOT implemented (Track 2.7, gates customer beta).

### Track 2.7 ENGINE — landed end of S-007 (`b3beecc`, CI 50256446193 green)

`EncryptedDatabase` in `core:backup`: RRDBENC1 container, atomic seal
(verify-then-rename) + atomic open (no plaintext on failure), typed
errors, wipe, 8 tests on a real seeded SQLite journal. NOT closed:
app lifecycle wiring, Keystore key wrap, process-death/WAL handling,
migration, on-device measurements (ADR-0003 stays Proposed).

### Track 2.6 — also complete in S-007 (`b1ab1a5`, CI 50254994590 green)

The CI no-network audit now gates the BUILT artifacts: merged manifests,
the real APK's aapt2 permission dump vs the approved matrix,
dependency-graph scans, main-source backstop; + NoEgressTest (3 tests).

### Exact next actions

1. **Track 2.7 — THE EXACT NEXT TASK (S-008, engine landed `b3beecc`):** complete the lifecycle — threat-model Candidate B under force-stop/process-kill (plaintext+WAL residue), evaluate SQLCipher page-level encryption, implement Keystore key wrapping + driver lifecycle + plaintext-DB migration, harden test claims (byte-equality), only then consider closing
   (ADR-0003 Candidate B: Keystore-wrapped AES-256-GCM whole-file);
   keep on-device measurement honestly OPEN; gate customer beta on it.
3. **Track 3 P0 journeys** in backlog order: accounts hub → entry
   sheet → splits/voids/refunds → categories/payees → recurring →
   ledger + filters → search → dashboard → CSV export. Wire the PIN
   setup UI and biometric enrolment surface with onboarding.
4. Owner actions outstanding: rotate the chat-exposed credential;
   confirm FOMO identity (PENDING-1); ratify D-007/D-014; provide
   reference-device measurements (P-06/P-01, ADR-0003 on-device).

### Last verified commits

Development: `75a06bd` (2.4) → `f71a824` (2.5, remote-verified).
Planning: `9b673d0` (S-006 close) → this S-007 checkpoint.


## S-009 close
App `affbb4f` (CI 50300018106 green; 219/0; APK SHA-256 c4d89c24…);
ledger `936a22d`+. Next: D-REFUND-1/D-CSVIMPORT-1 owner decisions;
Slice 7 onboarding; screenshot/accessibility suites; FTS5 population;
hardware gates.
