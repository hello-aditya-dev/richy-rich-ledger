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

## Session S-006 — 2026-12-18 — in progress (Track 2.2 complete)

- Recovery re-verified at session start: remote HEADs == the SHAs above;
  CI conclusions re-confirmed via the authenticated API.
- S-005 close-out pushed (`3850063`; docs-integrity run 50230060118 green).
- **Track 2.2 app lock COMPLETE** (dev `3135ccd`; CI run 50233954909
  green — all three jobs): pure lock state machine with persisted
  lockout deadlines (5→30 s … 14+→5 min cap), PIN verification with NO
  stored PIN material (dev ADR-0002: Keystore-wrapped random seed +
  HMAC record — a stolen prefs file carries zero PIN entropy), lock
  screen in the design system, platform BiometricPrompt, FLAG_SECURE
  following the lock state, `onStop` relock. 13 unit tests + 7
  instrumented Keystore tests (bypass/tamper/no-plaintext scans). App
  unit total 19/19 green; full build, ktlint, detekt clean.
- **Track 2.3 spike landed** (dev `f2d66d6`, CI run 50235564224 green
  after a transient-429 rerun): dev ADR-0003 with MEASUREED baselines —
  committed `EncryptionSpikeTest` harness (10k entries/4.79 MB: AES-GCM
  seal 133 ms, open 66 ms; Argon2id 411 ms @ m=64/t=3, 97 ms @
  m=32/t=2); provisional selection Keystore-wrapped file; provisional
  backup KDF m=32 MiB t=2 p=1 (recorded per-backup in header);
  on-device numbers honestly OPEN (owner; methodology in the ADR).
- **Track 2.4 COMPLETE** (dev `75a06bd`, CI run 50240447566 green):
  new pure-Kotlin `core:backup` — RICHY-BACKUP v1 container (Argon2id
  KDF params in header, AES-256-GCM payload, key_check fast wrong-
  passphrase rejection, counts/base-currency preview, verify-then-apply
  restore, version refusal, trailer hash) + 8 container tests; integrity
  self-check = the 8 SET-03 checks over the real DB via `integrity.sq`
  (+4 tests on real seeded DB; rogue-INSERT caught by check 1, missing
  event caught by check 6); lossless payload codec (kotlinx-serialization
  1.9.0 — newest Kotlin-2.2-compatible line). Repo unit total: **117
  tests, 0 failures**.
- **Exact next task:** Track 2.5 — settings surfaces + base-currency
  setup (SETTINGS.md; INR/en-IN defaults; security card wiring the
  Track 2.2 lock engine; data rows wiring the Track 2.4 container UI)
  with persistence-across-restart tests. Then 2.6 no-network hardening,
  then Track 3 P0 journeys (accounts → entry flow → ledger → search →
  dashboard → recurring → CSV export).
