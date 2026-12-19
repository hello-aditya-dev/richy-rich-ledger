# HANDOFF.md

> The handoff from the most recent work session. A completely fresh agent
> must be able to continue immediately from this file. It is updated at
> the end of every session and whenever the next-session state changes.
> Never write vague instructions like "continue developing the project" —
> this file names exact files and tasks.

## Session S-017 — 2026-12-19 — DELIVERED: app pushed 7b6f462 → 4be0f2d (current handoff)

### 0. State ladder (post-delivery)

| Work | Preserved | Verified locally | Committed | Pushed | CI | Device |
|---|---|---|---|---|---|---|
| S-015 (CSV v3 + fail-closed) | ✅ | ✅ 300/300 + gates | ✅ b5a3067 | ✅ | see S-017 log entry | ❌ |
| S-016 audit (JSON tags, scrub) | ✅ | ✅ 300/300 + gates | ✅ 4bd905f | ✅ | same run | ❌ |
| S-016 void+repost (3.3) | ✅ | ✅ 306/306 + gates | ✅ 4be0f2d | ✅ same run | ❌ |

App remote main = `4be0f2d5276837cf4405c0faf44d74219e24723a` (three
commits, author `hello-aditya-dev` per D-003, repo-local config).
Local CI mirror before the push: 306/306, ktlint 0, detekt 0 (pinned
jar SHA matches CI), lintDebug 0, androidTest compiles, assembleDebug,
no-network posture fully green.

### 1. How delivery happened (S-017)

The sandbox was recycled between S-016 and S-017 and BOTH repos' trees
were wiped. Everything was rebuilt from the S-016 recovery snapshots
(checksum-verified first), the toolchain was re-provisioned (portable
JDK 21; android-37.2 platform jar), the three commits were created with
the owner's identity, the full CI-mirror battery re-run green on the
exact pushed tree, and the push was a fast-forward. The chat-pasted
token was used ONCE for the push (and API reads) via a self-deleting
askpass helper — never stored anywhere. **The owner must still REVOKE
it (chat exposure = compromised).**

### 2. Blockers resolved / remaining

- D-003 authorship: RESOLVED for these commits (repo-local
  `user.name/user.email` = owner identity; nothing global was touched;
  no history rewritten — verify each future session that the config
  survived recycling).
- Push channel: USED under explicit owner instruction (twice given).
  For future sessions treat a chat-pasted token as unusable unless the
  owner again explicitly instructs otherwise; recommend the owner
  provision an out-of-band mechanism and revoke chat-exposed tokens.
- Device/VLM gates: STILL OPEN (no hardware in any session so far):
  connected Compose tests (incl. the void+repost journey), SQLCipher /
  FTS5 instrumented, SAF round-trip, P-01/P-06 measurements, VLM
  captures.

### 3. Exact next task (S-018)

1. Check CI for run `50469164532` (push 4be0f2d) if S-017's session
   ended before it finished — record job-by-job results in the session
   log; on any failure, fix-forward on a new commit (never rewrite
   pushed history).
2. Owner device gates (the standing OPEN list above).
3. JVM-testable backlog: refunds stay D-REFUND-1-blocked; next
   candidates per CURRENT_PRIORITIES.md and IMPLEMENTATION_BACKLOG.md
   (payee directory P1 surface, reports/views track).

### 4. Key artifacts

- Recovery system: `/home/z/my-project/richy-rich-s016-recovery-2026-12-19/`
  (README_RECOVERY.md; r1/r2/s016-worktree snapshot sets — STILL the
  authoritative fallback for anything predating the push).
- Scripts: `/home/z/my-project/scripts/s017_*` (verification, commits,
  gates, push — all persisted and re-runnable).
- After this ledger push, both repos are clean-of-secrets, committed
  and pushed; `git status` in each should be clean.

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


## Session S-009 — 2026-12-18 — SQLCipher audit + P0 slices (closed; close-out recorded late in e691285)

### 1. Session objective

Recover the S-008 state, independently audit the SQLCipher migration
(`ab1528e`), fix what the audit found, and ship the remaining P0 vertical
slices (splits, transaction detail + void, recurring, per-account history,
global search) with CI green on every push.

### 2. Actual accomplishments

- **Recovery:** remote HEADs == S-008 baselines; local full build green at
  182/182 before changes.
- **CI root cause found + fixed (`398c034`, CI run 50291137424):** the
  bounded Gradle daemon memory was applied to the build job only while the
  no-network-audit job assembles its own APK with default memory — the KSP
  Metaspace OOM wedged it. The bound now applies to every APK-assembling
  job. Four stuck S-008 runs cancelled as superseded.
- **SQLCipher audit — two material findings, both fixed (`68a9b57`):**
  1. `migrateLegacyPlaintextDatabase` opened the SQLCipher DB AT THE
     legacy plaintext path (SQLCipher cannot decrypt a plaintext file):
     upgraders were silently stuck forever. Rewritten to detect plaintext
     by SQLite magic header, copy into a distinct `.enc` destination in
     one transaction, verify per-table row parity, and only then swap
     atomically; failure leaves the plaintext book untouched and
     retryable.
  2. The wrong-key instrumented test had an always-true assertion. Now
     wrong-key refusal must actually fail closed.
- **P0 slices shipped:** splits (`abe69aa`) with exact-sum enforcement +
  UI with live remaining amount; transaction detail + void-with-reason
  (`abe69aa`); recurring (`c6e2abc` + `be11f1f`) with month-end clamp,
  confirm-before-post, pause/resume, per-occurrence idempotency;
  per-account history + search UI (`cb41e02`); lint fix (`affbb4f`).
- **Suite at close: 219 unit tests / 0 failures; full build green;
  ktlint + detekt clean; Android lintDebug clean.** Final CI on `affbb4f`
  run 50300018106: all three jobs success.
- **Release artifact:** unsigned release APK 10,973,747 bytes, SHA-256
  `c4d89c24a5585ccbeba2dbf62485fc0e8c53ee0b578489f690b7944853558a94`,
  permissions audited (USE_BIOMETRIC, USE_FINGERPRINT, own signature
  permission only), versionName 0.1.0. UNSIGNED — no signing key exists.
- **Scope conflicts recorded for the owner (`936a22d`):** D-REFUND-1 and
  D-CSVIMPORT-1 (see `docs/context/PENDING_DECISIONS.md`).

### 3. Unfinished tasks (exact next actions — S-010)

1. **FTS5 population — THE EXACT NEXT TASK (S-010 Sprint 1):** the
   `search_index` FTS5 table (contentless) exists in
   `core/database/.../search_index.sq` but nothing populates it; search
   uses a LIKE path (`posting.sq` `searchPostings`). Implement atomic
   journal-linked population/update/delete/rebuild in
   `JournalRepository` (+ `post`, `rebuildFromJournal`, void/reversal
   paths) with repository tests (insert/update/rebuild/restore parity,
   Unicode/special-character safety, dedupe) and switch the query path
   onto the index.
2. **Onboarding + security setup UX (S-010 Sprint 2):** welcome screen,
   base-currency + first-account gates already exist
   (`FirstRunBaseCurrencyScreen`, `FirstAccountSetupScreen`) — add PIN
   setup/confirmation wired to `PinVerifierStore` +
   `LockGateViewModel.setPin`, biometric enrollment with real
   availability states, truthful no-cloud/no-reset security copy,
   process-death-safe state.
3. **Category/tag/payee management UI (S-010 Sprint 3):** payee table +
   tag schema exist (`payee.sq`, `tag.sq`); build the P0 CRUD/assignment
   journeys per `docs/features/CATEGORIES_AND_TAGS.md` +
   `TRANSACTIONS.md`.
4. Then screen-by-screen polish, screenshot/a11y suites, release-prep
   audit.

### 4. Owner actions outstanding

Rotate the chat-exposed credential; confirm FOMO identity (PENDING-1);
ratify D-007/D-014; resolve D-REFUND-1 / D-CSVIMPORT-1; supply
reference-hardware measurements (P-06/P-01, SQLCipher instrumented gate,
SAF round-trip) when available; supply the release signing key through a
secure channel when ready.

### 5. Last verified commits

Development: `abe69aa` → `c6e2abc` → `be11f1f` → `cb41e02` → `affbb4f`
(CI 50300018106 all-jobs success). Planning: `936a22d` → `e691285`
(docs-integrity 50301514318 success).

## Session S-010 — 2026-12-18 — start checkpoint

- **Recovery verified:** both remotes == S-009 close SHAs (app `affbb4f`,
  ledger `e691285`); CI runs 50300018106 / 50301514318 re-verified via
  the API (all jobs success); no newer commits on either `main`.
- **Documentation drift fixed** (this commit): `PROJECT_STATE.md` and
  this file now state the SQLCipher reality (Track 2.7 landed `ab1528e`/
  `68a9b57`; hardware gate OPEN), the S-009 test totals and the S-010
  next actions; `IMPLEMENTATION_BACKLOG.md` task 2.7 evidence updated to
  the SQLCipher outcome; stale S-007-era progress tables removed.
- **Local baseline:** full build + tests + ktlint + detekt + lintDebug
  re-run before any code change (result recorded in the S-010 session
  log).
- **Scope unchanged:** D-REFUND-1 / D-CSVIMPORT-1 stay owner-pending;
  no scope changes this session.

## Session S-012 — 2026-12-18 — current handoff (supersedes entries above)

### 1. Verified baseline at session start

- App remote HEAD `4c72491` (CI run 50336837527: Build+unit tests,
  No-network posture, ktlint+detekt — all success); planning HEAD
  `6591efa` (docs-integrity 50337926441 success); no newer commits.
- Local full-module baseline re-run: 226 tests / 0 failures (the
  recorded build-level failure was a corrupted Gradle transform cache;
  the KSP task re-ran clean — not a code failure).

### 2. Landed this session (S-012 Sprint 1 — the guided onboarding journey)

App commit `7d4a8d6`: `OnboardingViewModel` with a persisted step cursor
(`onboarding.step`) that doubles as resume point and completion marker
(process death / restart resumes at the exact step); `OnboardingScreen`
implementing welcome (honest offline/privacy copy) → required base
currency gate → appearance → first account + optional opening balance
(AmountParser → BookService equity posting) → PIN create/confirm
(mismatch/too-short validation; routed through the real
PinVerifierStore via the new `PinStore` interface seam — no plaintext,
raw PIN cleared from state after storage) → biometric offer with honest
BiometricManager branches (available / none-enrolled / unavailable) →
auto-lock timeout → dashboard. MainActivity shows the journey while the
cursor is short of DONE; the pre-existing currency/account gates remain
as enforcement. 10 VM tests on the real JournalRepository-backed
settings + in-memory PinStore double; suite 237 / 0; ktlint + detekt
clean. CI: `7d4a8d6` failed two lint findings
  (configuration-unsafe resource lookup; StateFlow.value in composition);
  repaired in `1c1cac8` — CI run 50348111463 all three jobs success.
  `1c1cac8` is the final green onboarding commit.

### 3. Exact next task (S-012 Sprint 2)

Category/tag/payee journeys per `docs/features/CATEGORIES_AND_TAGS.md`:
D-012 (categories are accounts in the chart), tags many-to-many never
affecting balances, minimum payee capture only (directory stays P1);
wire Compose → ViewModel → repository → SQLDelight/SQLCipher with CRUD,
assignment, search/filter integration and tests. Then Sprint 3 polish,
then Sprint 4 VLM QA when capture hardware exists (protocol in
`docs/qa/VLM_VISUAL_QA_S011.md`).

### 4. Owner actions outstanding

Unchanged from the section above (rotate the chat-exposed credential;
confirm FOMO identity; ratify D-007/D-014; resolve D-REFUND-1 /
D-CSVIMPORT-1; reference-hardware measurements incl. the SQLCipher
FTS5 gate, SAF round-trip, P-06/P-01; release signing key via a secure
channel when ready).


## Session S-013 — 2026-12-18 — current handoff (supersedes entries above)

### 1. Verified baseline at session start

- App remote HEAD `1c1cac8` (CI run 50348111463 all three jobs success);
  planning HEAD `3c39dc8` (docs-integrity 50349861664 success); no newer
  commits on either remote; trees clean.

### 2. Landed this session (categories/tags/payee — app commit `6a3986e`, LOCAL ONLY)

- **Categories (D-012):** repository CRUD with central validation
  (type/blank/duplicate/parent rules; depth ≤ 2), rename
  (display-only), archive/restore, accessible reorder, fold-aware
  totals; merge = view-level folding (ADR-0004: subtype
  `merged_into:<id>` + archive; aggregates identical, conserved sums,
  pickers exclude folded sources, search hits under either name after
  atomic reindex); per-name idempotent seeding.
- **Tags:** assignment/removal/rename through the repository;
  balance-neutral by construction; duplicate normalization in Kotlin
  (BINARY UNIQUE / ASCII NOCASE limits); per-row FTS updates on
  assignment edits; unused tags may be deleted, used ones cannot.
- **Payee (minimum P0):** get-or-create + link INSIDE the atomic post
  transaction (`PostMetadata` on `JournalRepository.post`) — posting
  failures roll back payee/tag rows (no orphans); normalization tests;
  no directory/CRUD surface (P1 deferred as scoped).
- **UI:** EntrySheet gains a type-aware searchable picker (recent-first,
  ≤ 2 levels), payee field with local autocomplete, tag field with
  vocabulary suggestions; new CategoryManageScreen under Settings →
  Manage categories; LedgerScreen gains a fold-aware category filter.
- **Tests:** +17 repository cases, +8 service cases, +3 compiled-only
  Compose UI journeys (production SQLCipher driver; execution needs a
  device). **Suite: 261 tests / 0 failures** (117 app + 66 domain +
  54 database + 20 backup + 4 designsystem); ktlint, detekt,
  lintDebug all clean; no-network posture unchanged (no new
  permissions or dependencies).

### 3. Push + CI verification (COMPLETE)

The owner supplied a fresh credential and authorized the push. Pushed:
app `6a3986e` + `d2d2c1f`, ledger `23ec9ed`..`e80ca80`. CI verified
job-level:

- Ledger `e80ca80`: docs-integrity run 50362141359 **success**.
- App `6a3986e`: run 50362133902 — build+tests 261/0 **success**,
  no-network **success**, detekt **FAILED** (pinned 1.23.8 stricter
  than the local jar: LongParameterList ×2, TooManyFunctions 35/30).
- App `d2d2c1f` (the fix — structural, not threshold edits): the
  category/tag/payee library extracted to CategoryLibraryViewModel
  (BookViewModel 35→17 fns), `EntryMetadata` (postEntry 8→7 params),
  `CategoryActions` (CategoryRow 9→4 params); also fixed a latent
  process-death crash (non-parcelable dialog state) from 6a3986e.
  Run 50365563792: **all three jobs success** (build+unit 261/0,
  ktlint+detekt, no-network posture).

The used credential was removed from the sandbox after the push;
because it too was shared in chat, it must be ROTATED (owner).

### 4. Exact next task

S-013 § 9 remaining matrix items (backup/restore parity tests for the
new metadata are partially covered; CSV export columns untouched) and
the owner-device gates (Compose connected tests, VLM QA).

## Session S-015 — 2026-12-18 — current handoff (supersedes entries above)

### 0. BLOCKERS — read first

1. **D-003 authorship blocker:** the environment git identity is
   `Z User <z@container>`; D-003 requires repo-local
   `hello-aditya-dev <299453785+hello-aditya-dev@users.noreply.github.com>`
   and forbids agent override. No S-015 commits were created (no
   spoofing, no history rewrite). The S-014 closeout wrongly treated
   `Z User` history-match as D-003 compliance — it is not; S-014's
   published commits (app `7b6f462`, ledger `0e29775`, and earlier
   `Z User` commits) remain authored by the wrong identity. Owner
   decision needed: accept history as-is, or a one-time authored
   follow-up (never a forced rewrite).
2. **Push blocker:** no authorised channel (no gh auth/SSH/connector).
   The S-014 chat-shared token is compromised and forbidden (§9).
   S-015's verified work sits UNPUSHED in both working trees.

### 1. Verified baseline at session start

App remote HEAD `7b6f462` (CI 50379346922 all three jobs success);
planning `0e29775` (docs-integrity 50379351748 success) — exactly the
S-014 close; trees clean. Local baseline re-run BEFORE changes: 276
tests / 0 failures; ktlint + pinned detekt 1.23.8 clean.

### 2. Landed this session (LOCAL WORKING TREE ONLY — app repo)

**P0-A — CSV schema v3 (split-category fidelity):** `category` is now
posting-grain (each row's own category; empty on counterpart rows).
v2's txn-grain repetition misstated multi-category splits (reproduced
first: a Groceries+Coffee split exported "Groceries" on the Coffee and
asset rows). Exporter + `docs/features/CSV_EXPORT_CONTRACT.md` + tests
changed together; v2→v3 is a documented behavioral change (identical
header; the app reads no CSV — import stays D-CSVIMPORT-1).

**P0-B — logical row counts:** `CsvExport.Result(csv, dataRowCount)`;
Settings and the ledger export report the exporter's exact record
count, never newline counts (RFC-4180 quoted fields may contain CR/LF;
covered by a multiline-note test).

**P0-C — filtered export UX:** `BookViewModel.exportVisibleCsv(rows,
writeBytes)` exports EXACTLY the visible filtered set (no re-query,
no re-filter — export equals view by construction; the VM stays
Context-free, the composable supplies the SAF write on Dispatchers.IO).
LedgerScreen: "Export view as CSV" chip with busy state, exact
rows/bytes completion, error surfacing, inert picker cancellation.

**P1-D — name safety:** tag join = U+001F UNIT SEPARATOR; a single
central seam (`requireTypeNameSafe`) rejects control characters in
tag/category/payee names on every create/rename/post path AND in
restore validation. Commas/quotes/semicolons/Unicode stay valid.

**P1-E — fail-closed restore:** `validateRestoreMetadata` runs FIRST
inside the transaction, BEFORE the wipe; rejects duplicate names,
missing/self/cyclic parents, unresolvable merge targets, out-of-
directory tag/payee references, unknown txn GUIDs in metadata,
unresolvable journal link GUIDs, non-allowlisted settings keys
(`book.*`/`recurring.v1.*` only — crafted payloads can no longer
overwrite `app.*` state), and control characters in names. The S-014
permissive fallbacks are REMOVED. Diagnostics are typed codes without
names/values. ADR-0005 records the whole decision set.

**Files:** `CsvExport.kt`, `BookViewModel.kt`, `LedgerScreen.kt`,
`BackupService.kt`, `SettingsViewModel.kt`, `JournalRepository.kt`,
`strings.xml`, `CSV_EXPORT_CONTRACT.md`, `BACKUP_TABLE_INVENTORY.md`,
ADR-0005, `BackupRestoreCsvUiTest.kt`; new tests
`BackupValidationFailClosedTest` (12), `TypeNameSafetyTest` (5),
`FilteredCsvExportTest` (5), +2 CSV cases.

### 3. Gates (LOCAL, after all changes)

300 tests / 0 failures (domain 66 + database 59 + backup 38 +
designsystem 4 + app 133 — +24 over the S-014 baseline; the androidTest
suite also compiles). ktlint clean (after one `-F` pass over the
session's scripted edits); pinned detekt 1.23.8 clean (exit 0); Android
`lintDebug` clean; no-network posture green (APK permission set ==
approved matrix; merged debug+release manifests clean; no network API
in source). Planning docs-integrity green (94 required, 98 checked).
NO CI ran for S-015 — nothing was pushed.

### 4. Hardware gates (re-probed this session) — all OPEN

No device, no USB bus, no system images, no AVDs, no `/dev/kvm`;
`z-ai vision` available but no capture path. Zero screenshots/recordings
captured or reviewed; no VLM claims. Connected-test execution of the
S-013/S-014/S-015 suites remains owner-hardware work.

### 5. Exact next task (S-016)

1. Owner: configure the D-003 repo-local identity + an authorised push
   channel outside chat; rotate the S-014 token.
2. Session: commit the two preserved working trees (conventional
   messages), push, verify CI job-by-job (app 3 jobs + ledger
   docs-integrity).
3. Then the owner device gates (connected tests, SQLCipher/FTS5
   instrumented, SAF backup/restore round-trip incl. hostile payloads,
   CSV device timing, VLM captures per docs/qa/VLM_VISUAL_QA_S011.md).

## Session S-014 — 2026-12-18 — current handoff (supersedes entries above)

### 1. Verified baseline at session start

- App remote HEAD `d2d2c1f` (CI run 50365563792 all three jobs
  success); planning HEAD `3e4f81a` (docs-integrity run 50366455136
  success) — exactly the S-013 close; trees clean; no stashes or
  pending merges.
- Local baseline re-run BEFORE any change: **261 tests / 0 failures**
  (app 117 + domain 66 + database 54 + backup 20 + designsystem 4);
  ktlint clean; pinned detekt 1.23.8 (SHA-verified, CI-identical jar)
  clean. One infrastructure event recorded honestly: the first
  full-`build` attempt had the Gradle daemon OOM-killed (4 GB sandbox;
  kernel log confirms 1.9 GB RSS kill) — not a code failure; the
  suite ran green module-sequentially afterwards. Sandbox toolchain
  rebuilt: user-space Temurin JDK 21 (system Java was JRE-only),
  Android SDK platform 37.2 + build-tools 37.0.0.

### 2. Landed this session (app commit `7b6f462`)

**Workstream A — backup/restore metadata parity (release gate):**
- Payload v1.1 (container format_version stays 1; all new fields
  optional with defaults): account merge markers (NAME-form — ids are
  unstable across restore), parent names, archivedAt, sortOrder,
  icon/color, payee directory, tag vocabulary + txn_tag joins,
  per-txn payee links, book-scoped settings (`book.*`,
  `recurring.v1.*`). Device-scoped settings excluded with documented
  rationale. Full table inventory: app-repo
  `docs/backup/BACKUP_TABLE_INVENTORY.md` (the A1 deliverable).
- `rebuildFromSnapshot`: one-transaction metadata-aware restore;
  two-pass txn link + payee backfill — **the v1 restore silently
  dropped reverses/refunds/supersedes links; now restored**.
- **Two real defects exposed by the new tests, both fixed:**
  merge markers keyed by unstable DB row ids (now name-form in the
  payload, translated both ways at the repository boundary); repeated
  restore failed because the first restore's `_restore`-named INV-7
  guard triggers blocked the second wipe (guard-off drops both names).
- `BackupMetadataRoundTripTest` (6 tests, real file-backed SQLite,
  production codec + production restore path): full metadata round
  trip; FTS/search parity incl. merged source AND target names;
  idempotent repeated restore; failed-restore atomicity including the
  metadata tables; v1.0-payload compatibility (v1 restores with v1
  behaviour, invents nothing); container-level failure paths (wrong
  passphrase / tampered byte / truncation) leave the populated book
  intact.

**Workstream B — explicit CSV export contract:**
- `docs/features/CSV_EXPORT_CONTRACT.md` (schema v2, normative):
  16-column posting-grain schema; UTF-8 no BOM; CRLF; RFC-4180;
  integer minor units; locale-independent by construction;
  split/transfer/reversal row semantics (reversals NOT pre-netted —
  documented); filtered export == filtered view; v1→v2 column
  migration notes; **import explicitly not implemented**
  (D-CSVIMPORT-1).
- `CsvExport` v2: + `status, account_type, category, payee, tags,
  note, reverses` columns; merged categories keep historical names
  (ADR-0004); `exportRows()` for filtered views.
- Settings → Data: "Export ledger as CSV" — SAF create-document +
  completion summary (exact rows + bytes; failed writes never report
  success).
- `CsvExportTest` (12 tests): exact header; metadata columns; splits
  (sums exact); transfers (no category/payee); reversals (link
  carried); merged history; RFC-4180 escaping (commas/quotes/CR-LF/
  Unicode/10k-char note/amount extremes); filtered export == view;
  journal-derived value parity; 10k-entry export **1091 ms JVM**
  (< 5 s bound; device timing remains a reference gate).

**Workstream C — QA (honest limits):**
- Re-probed 2026-12-18: adb present (user-space SDK) but zero
  devices, no USB bus, no system images, no AVDs, **no /dev/kvm**;
  VLM CLI available but NO capture path — no screenshots or
  recordings exist; none fabricated; no VLM claims made.
- `BackupRestoreCsvUiTest` added **COMPILED-ONLY** (3 journeys:
  backup/restore service seam with metadata, CSV service seam,
  settings CSV button presence) — labelled "not executed" in-file.

### 3. Gates at `7b6f462` (local, before push)

276 tests / 0 failures (domain 66 + database 54 + backup 26 +
designsystem 4 + app 126 — **+15 over the 261 baseline**); ktlint
clean; pinned detekt 1.23.8 clean; `lintDebug` clean; no-network
posture green (APK permission set == approved matrix; merged debug +
release manifests clean; no network API in source). Full Gradle
`build` cannot run in one invocation in this 4 GB sandbox (daemon
OOM) — gates ran module-sequentially; CI's larger runner is the
authoritative full-build evidence.

### 4. Push + CI verification

Pushed with the owner-authorized credential (supplied with the S-014
directive; used once via a chmod-600 gitignored file, never in
URLs/args/config/commits/logs). **The credential appeared in chat and
must be ROTATED (owner).** CI results for the final commits are
recorded in the SESSION_LOG S-014 close entry (job-level).

### 5. Exact next task (S-015)

**Owner device gates** (or JVM-possible work if hardware remains
unavailable): run `./gradlew :app:connectedDebugAndroidTest` on a
real device (S-013's CategoryTagPayeeUiTest + S-014's
BackupRestoreCsvUiTest), the SQLCipher/FTS5 instrumented suites, the
SAF backup/restore round trip, CSV export timing on device, and
capture screenshots/recordings for VLM review per
`docs/qa/VLM_VISUAL_QA_S011.md`. Alternatives: Track 3.5 recurring
UI hardening, entry-edit (void+repost) journey polish.

### 6. Owner actions outstanding

Rotate the chat-exposed credential (S-014's too); confirm FOMO
identity (PENDING-1); ratify D-007/D-014; resolve D-REFUND-1 /
D-CSVIMPORT-1; reference-hardware measurements (P-01/P-06, SQLCipher
gate, SAF round-trip, CSV device timing); release signing key via a
secure channel when ready.
