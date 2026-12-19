# SESSION_LOG.md

> Append-only session history. Never erase previous session records. Every
> session appends its record here before finishing. Commit hashes are
> recorded at the *following* checkpoint (a commit cannot contain its own
> hash).

## Format

```
### <session-id> — <date> — <objective>
Work completed: ...
Documents changed: ...
Decisions made: ...
Research performed: ...
Problems encountered: ...
Commits created: <hashes and messages>
Verification performed: ...
```

## Session S-001 — 2026-12-17 — Master Project Foundation Directive

### S-001 / Stage A — repository and context infrastructure

- **Work completed:** token-based GitHub access verified; public repository
  `hello-aditya-dev/richy-rich-ledger` created via API and verified
  (`private: false`, `visibility: public`, branch `main`); topics, labels,
  secret scanning, push protection, private vulnerability reporting
  configured; local repository initialised with owner authorship; foundation
  documents, context-preservation documents, research register and GitHub
  templates written.
- **Documents changed:** all files listed in `HANDOFF.md` § 3 (Stage A set).
- **Decisions made:** D-001, D-002, D-003 approved (owner-directed); D-004
  through D-012 documented as proposals.
- **Research performed:** see `docs/research/SOURCE_REGISTER.md`
  (SRC-001 … SRC-018).
- **Problems encountered:** one dead Google support URL (replaced with the
  correct restricted-settings article); reference apps' signed-in screens
  inaccessible (documented as a limitation).
- **Commits created:** `docs: initialize project foundation` — **6eeaae1**.
- **Verification performed:** API check of repository visibility and default
  branch; push verification protocol applied at every commit
  (`git ls-remote` == local HEAD).

### S-001 / Stage B — product specification

- **Work completed:** product vision; functional requirements (ACC, TXN,
  LED, CAT, RCR, DSH, ANL, BUD, CUR, SRC, SEC, SET groups) and non-functional
  requirements with measurable targets; target audience; four personas;
  seven user journeys; India competitor analysis with sourced pricing;
  feature catalogue with priorities/tiers; MVP scope with acceptance gates;
  13-phase roadmap with dependency graph; success metrics with labelled
  hypotheses; 16 per-feature specifications in `docs/features/`.
- **Documents changed:** all of `docs/product/`, all of `docs/features/`,
  plus this checkpoint update to `PROJECT_STATE.md`, `CHANGELOG.md` and
  `scripts/check_docs.py`.
- **Decisions made:** none new; D-012 (categories as accounts) exercised in
  the feature specs.
- **Research performed:** competitor pricing consolidated from SRC-007/011;
  no new sources opened.
- **Problems encountered:** none.
- **Commits created:** `docs: define product vision and requirements` —
  **b90d2b1**; `docs: define feature catalogue and MVP scope` — **7deabb2**.
- **Verification performed:** `scripts/check_docs.py` green before commit;
  push verification after commit.

### S-001 / Stage C — design research and design system

- **Work completed:** reference audit of Pump.fun (public web app, patterns
  P1–P6) and the FOMO app (fomo.family, patterns F1–F5) with an explicit
  honesty log of inaccessible surfaces; design philosophy; proposed visual
  identity (semantic colour tokens, type scale, iconography); design system
  plan (token architecture + 13-component inventory); information
  architecture (17-screen inventory, sitemap, depth rules); navigation
  specification (4 tabs + central add); interaction specification; 
  accessibility commitments and test plan; animation guidelines.
- **Documents changed:** all of `docs/design/`, plus checkpoint updates to
  `PROJECT_STATE.md`, `CHANGELOG.md`, `scripts/check_docs.py`.
- **Decisions made:** none new (design proposals remain pending owner
  sign-off — OQ-08).
- **Research performed:** design research consolidated from SRC-001/002/003
  (already opened in Stage A); no new sources.
- **Problems encountered:** none.
- **Commits created:** `docs: document UI UX research and design system`
  — **39232cb**.
- **Verification performed:** `scripts/check_docs.py` green before commit;
  push verification after commit.

### S-001 / Stage D — technical architecture and accounting engine

- **Work completed:** system architecture (layered, journal-first, with
  Mermaid data flow); framework comparison across the directive's 14
  criteria with a documented recommendation (Kotlin + Jetpack Compose;
  Flutter runner-up; React Native not recommended now) citing official
  sources (SRC-008/009/010); data architecture; database schema (12
  tables, indexes, derived queries, no stored balances); application
  structure (Gradle modules, pure-Kotlin domain); internal API contracts,
  deep links and backup format; accounting engine specification with
  invariants, validation rules and all 15 worked examples — each example
  verified by a mechanical double-entry simulation in the session workspace
  (script intentionally outside the repository per D-002); transaction
  lifecycle state machines; offline-first architecture; backup and
  restoration plan (Argon2id + AES-256-GCM); synchronisation assessment
  frame; security architecture with threat model.
- **Documents changed:** all of `docs/architecture/`, plus checkpoint
  updates to `PROJECT_STATE.md`, `CHANGELOG.md`, `scripts/check_docs.py`.
- **Decisions made:** D-005..D-008, D-011 exercised in specifications;
  all remain *proposed* pending owner approval.
- **Research performed:** framework positioning consolidated from
  SRC-008/009/010 (opened in Stage A); no new sources.
- **Problems encountered:** none.
- **Commits created:** `docs: define technical architecture` — **9a6d671**;
  `docs: design accounting engine and transaction lifecycle` — **8854bf4**.
- **Verification performed:** worked-example verification script passes
  (ALL WORKED EXAMPLES VERIFIED); `scripts/check_docs.py` green before
  commit; push verification after commit.

### S-001 / Stage E — engineering and business planning

- **Work completed:** engineering set — prerequisites and device matrix,
  ordered implementation sequence with per-task verification, coding
  standards, testing strategy with release gates, 13 performance budgets,
  release engineering (CI, signing, checksums, staged rollout, rollback),
  direct-APK distribution plan (sideload guidance per SRC-004, signing,
  update mechanism), troubleshooting playbook. Business set — business
  model (zero-infrastructure free core), monetisation with the five
  guarantees and Razorpay cost model (SRC-006), pricing strategy against
  the sourced landscape (SRC-007/011), go-to-market channels, phased
  launch plan (alpha → beta → GA), customer acquisition funnel, support
  strategy, and legal/compliance research (DPDP Rules 2025 —
  SRC-012/013/014).
- **Documents changed:** all of `docs/engineering/` and `docs/business/`,
  plus checkpoint updates to `PROJECT_STATE.md`, `CHANGELOG.md`,
  `scripts/check_docs.py`.
- **Decisions made:** none new; D-009/D-010 exercised in plans, remain
  proposed.
- **Research performed:** consolidation of existing sources only; no new
  sources opened.
- **Problems encountered:** none.
- **Commits created:** `docs: define engineering standards and delivery
  plan` — **0bd74fc**; `docs: define business model and monetisation` —
  **c9e6fd7**.
- **Verification performed:** `scripts/check_docs.py` green before commit;
  push verification after commit.

### S-001 / Stage F — full repository audit and final handoff

- **Work completed:** documentation integrity check (82 required files,
  81 Markdown documents, links and placeholders verified); full-history
  secret scan (clean); GitHub API verification of every commit (all eight
  authored by `hello-aditya-dev`); repository visibility re-verified
  (public, branch `main`); final audit report written
  (`docs/context/FINAL_AUDIT.md`); final state of `PROJECT_STATE.md`,
  `HANDOFF.md`, `CURRENT_PRIORITIES.md`, `NEXT_CHAT_INSTRUCTIONS.md`,
  `CHANGELOG.md` and this log; README documentation index linked.
- **Documents changed:** `docs/context/FINAL_AUDIT.md` (new),
  `HANDOFF.md`, `PROJECT_STATE.md`, `CURRENT_PRIORITIES.md`,
  `NEXT_CHAT_INSTRUCTIONS.md`, `CHANGELOG.md`, `README.md`,
  `scripts/check_docs.py`, this file.
- **Decisions made:** none new.
- **Research performed:** none new.
- **Problems encountered:** none.
- **Commits created:** `docs: final audit, update project handoff` —
  final commit of S-001; hash recorded below and reported to the owner in
  the session summary (a commit cannot contain its own hash).
- **Verification performed:** checker green; history secret scan clean;
  API commit listing 8/8 authored by the owner; push verification after
  commit; `git ls-remote` == local HEAD confirmed.

## Session S-001 close-out

Session S-001 executed all six stages (A–F) of the Master Project
Foundation Directive. The repository is complete as a planning foundation
and permanent project memory: 89 files, 9 commits, 18 registered sources,
all pushes verified. **Next milestone: the owner's answers to
`docs/context/PENDING_DECISIONS.md`, which close Phase 1.**

## Session S-002 — 2026-12-17 — Phase 0.1 Critical Audit & Implementation Readiness

### S-002 / full session record

- **Work completed:** repository recovered and verified against remote
  (baseline `62be6aa`); the entire documentation set read and audited; an
  **independent verification harness** built in `scripts/verification/`
  (deterministic, 46/46: E1–E33 worked examples + P01–P12 property tests
  + business-economics arithmetic); the two Critical accounting defects
  proven and fixed (credit-card net worth, append-only void semantics) and
  the FX carrying policy unified to weighted-average cost; schema
  finalised to v0.2 (`txn_events`, `recurring_instance`, `settings`,
  local-date semantics, `payload_json`, unique reversals) with a full
  feature-to-schema traceability matrix; the network contradiction
  resolved by selecting Option A (no INTERNET permission) with permission
  and egress matrices; the complete Pro entitlement design created
  (browser checkout + offline-verified Ed25519 licence keys); security and
  backup specifications taken to implementation depth; product
  inconsistencies fixed (loans P1, currency scope, P0 traceability matrix);
  the technology stack finalised; screen-level UI specifications and the
  component-to-screen matrix written; the FOMO reference re-verified live;
  the DPDP legal timeline re-verified (phased commencement; Rule 4 already
  in force since 13 Nov 2026) with the confirmed/good-practice/assumption/
  professional separation; the audit set written (findings register: 30
  findings, 27 resolved, 3 owner-routed; independent review: 6 further
  findings, all resolved; readiness report scored 9.0/10; implementation
  backlog; implementation starter prompt).
- **Documents changed:** see `HANDOFF.md` § 3–4 (files created/modified).
- **Decisions made:** D-013 approved (owner-directed: verification
  utilities authorised); D-014/D-015/D-016 recorded as audit
  recommendations pending ratification; D-002 amended for the harness.
- **Research performed:** DPDP phased-commencement re-verification
  (SRC-020..022), Data Protection Board status (SRC-020), GST digital-
  services rate (SRC-023/024), fomo.family live re-fetch (SRC-019).
- **Problems encountered:** no authenticated GitHub access in the sandbox
  — **all six Phase 0.1 commits are local on `main`; the owner must
  push**; the first harness run failed 18 checks, exposing one real
  specification defect (transfers vs liability accounts) and several
  test-arithmetic errors, all fixed; conflicting DPDP dates across
  credible sources recorded honestly for counsel confirmation.
- **Commits created:** `b286b73` (harness), `9e1188c` (accounting),
  `e1be6d4` (schema/network/payments), `8520a87` (product/UI),
  `362c294` (legal/business), `f534258` (audit set), + this close-out
  commit. **None pushed from the sandbox — push pending (owner).**
- **Verification performed:** `scripts/verification/run_all.py` 46/46
  PASSED (run twice — identical output, deterministic);
  `business_economics.py` outputs match the documents;
  `scripts/check_docs.py` green (94 required files); authorship check on
  every commit; working tree clean at every checkpoint.

## Session S-002 close-out

The foundation is now audited, corrected and implementation-ready
(readiness 9.0/10 with all deductions scheduled and explained). Next
milestone: the owner answers `docs/context/PENDING_DECISIONS.md`
(items 1–9; the network architecture D-014 is the highest-impact new
one), then implementation begins via
`docs/context/IMPLEMENTATION_STARTER_PROMPT.md` in a fresh chat.

### S-002 postscript — push completed (same day)

After the close-out recorded the push blocker, the owner supplied a
reauthorised credential in chat. All Phase 0.1 commits were pushed with
a one-time credential (never stored in any config, file or commit; never
echoed in output) and the remote was verified against local `main`
(`d821a2ae9fee9f0e1fa19dd6bfe26752af4b31ed`; the public commits page
confirms every commit attributed to `hello-aditya-dev`), followed by
this state-file verification commit. **The chat-shared credential is to
be treated as exposed and revoked/rotated — no future session may reuse
it.**

## Session S-003 — 2026-12-17 — Implementation begins: Track 0 validation spike

### Directive

The owner directed implementation to start in chat (2026-12-17):
"Read the attached RICHY_RICH_MASTER_BUILD_PROMPT.md completely. Treat it
as the master development directive… Recover the current context from
GitHub, verify the project state, and begin implementation in the exact
sequence specified. Every meaningful step must be documented, committed
and pushed." Per this register's own rules (explicit owner chat
instruction), pending decision 7 — implementation start — is resolved.
The directive also supplies the working credential for pushes (same
handling rules as before: one-time use per push, never stored or echoed;
revoke/rotate after the session — see PROJECT_STATE § credential).

### Recovery and environment (Step 1–2 of the starter prompt)

- Planning repo cloned and the full context chain read (README,
  PROJECT_STATE, MASTER_CONTEXT, HANDOFF, IMPLEMENTATION_READINESS,
  IMPLEMENTATION_BACKLOG, ACCOUNTING_ENGINE, the verification harness
  sources, APPLICATION_STRUCTURE, TECHNOLOGY_DECISIONS §5,
  CODING_STANDARDS).
- `python3 scripts/verification/run_all.py` reproduced locally: 46/46,
  ALL CHECKS PASSED (the baseline is intact).
- Development repository created: **`hello-aditya-dev/richy-rich-app`**
  (D-017). Build environment verified and assembled: Gradle 9.9.4,
  AGP 9.5.3 (built-in Kotlin, KGP 2.5.0 pinned at root), SQLDelight
  2.4.1, Compose BOM 2026.12.00, compileSdk 37.2 / targetSdk 37 /
  minSdk 26, Android SDK + JDK 21 (Temurin, checksum-verified).

### Work completed (development repository, conventional commits)

| Commit | Content |
| --- | --- |
| `df18274` | chore: bootstrap — CI (build+tests, ktlint 1.8.0 + detekt 1.23.8 SHA-256-pinned, Option A no-network audit), version catalog, wrapper, core:domain skeleton |
| `bf42bc9` | feat(domain): the double-entry reference model ported to pure Kotlin |
| `a5e3a8f` | test(domain): E1–E33 + P01–P12 — **reproduces the Python harness 46/46 output byte-for-byte**, incl. a bit-exact MT19937 port of CPython's random.Random verified against a Python 3.12 fixture (the property tests exercise the identical journals Python did) |
| `3bd8fa3` | fix(ci): sdkmanager located by absolute path on hosted runners |
| `98281da` | feat(app): Compose ledger-scrolling prototype (10k deterministic rows, perf-shaped: immutable rows, precomputed running balances, stable keys) + ADR-0001; release-unsigned APK **0.94 MB** (budget ≤ 25 MB — PASS); Option A verified: the merged manifest declares **zero network permissions** |
| `a4204e2` | fix(ci): detekt CLI flag fix |

### Verification performed

- `:core:domain:test` — 48 tests, 0 failures; harness output
  byte-identical to the golden file generated from the Python harness.
- `:app:testDebugUnitTest` — 3 tests, 0 failures (formatter/ledger data).
- ktlint + detekt clean on all sources (Compose conventions configured
  in .editorconfig + detekt.yml).
- Merged release + debug manifests audited with aapt2: no INTERNET, no
  network permissions of any kind (Option A holds from the first APK).
- Every push remote-verified (`git ls-remote` == local HEAD at each
  step); all commits authored as `hello-aditya-dev` (D-003).

### Track 0 status (ADR-0001 in the dev repo)

0.1 ✅ done · 0.3 ✅ done (the critical gate) · 0.2 ◐ prototype built,
frame-budget measurement (P-06, 60 fps / zero jank > 32 ms) pending
reference hardware · 0.4 ◐ APK size 0.94 MB PASS vs 25 MB, cold-start
(P-01 ≤ 2 s) pending reference hardware. Nothing unmeasured is claimed
passed; measurement methodology is documented in ADR-0001.

### Known deviations / notes for the next session

1. `ktlint` + `detekt` had to learn the @Composable PascalCase
   convention (editorconfig + detekt ignoreAnnotated) — a tooling
   accommodation, not a blueprint deviation.
2. lint-vital (`checkReleaseBuilds`) is deferred to CI/Track 4
   (memory ceiling in constrained build environments) — recorded in
   ADR-0001.
3. Next: Track 1 in strict order — 1.1 Money type (exponents JPY=0,
   BHD=3, overflow guards), then the SQLDelight schema v0.2
   (DATABASE_SCHEMA.md) with migration tests, the atomic repository
   (kill-mid-write), and derived queries parity (property: query
   results == domain-computed values).

### S-003 addendum — Track 1 begun: tasks 1.1 and 1.6 complete

- **1.1 Money type** (`ecdde16`): minor units + per-currency exponent
  (JPY=0, BHD/KWD=3 in the test matrix), lakh/western formatting, checked
  overflow arithmetic, typed CurrencyMismatch. 10 tests green.
- **1.6 SQLDelight schema v0.2** (`102764c`): the full schema in
  SQLDelight (sqlite-3.35 dialect) — 16 tables, v_posted_posting view,
  INV-7 posting-immutability triggers, exactly-once recurring run-book,
  contentless FTS5 index. 11 tests against real in-memory SQLite (UNIQUE
  idempotency/guid/reverses constraints, trigger enforcement, CHECKs,
  balance sums, run-book, FTS). `verifyMigrations` enabled; v0.2 is
  schema version 1 — every future change ships a forward .sqm migration.
- Next in strict order: 1.7 atomic repository (idempotency, kill-mid-write
  integration tests) then 1.8 derived-queries parity.

## Session S-004 — 2026-12-18 — CI repair, Track 1 completed, Gate 1

### Directive

The owner's continuation directive (chat, 2026-12-18): continue from the
live GitHub state, repair the failing CI first, then proceed through
Track 1 (audit 1.2–1.5, repository 1.7, parity 1.8), the design system
and the staged roadmap; record everything in both repositories.

### Baseline recovery (recorded before any change)

- Development repo `richy-rich-app` @ `102764c` (local == remote, clean
  tree); planning repo @ `b21a671` (local == remote, clean).
- Python baseline reproduced: 46/46, ALL CHECKS PASSED.
- CI on `102764c`: run `50149923673` — `Build + unit tests` FAILED at
  `:core:database:verifyMainRichyRichDatabaseMigration` ("Verifying a
  migration requires a database file to be present"); ktlint+detekt and
  the Option A audit job passed.
- Credential posture: the working push credential is stored ONLY in a
  chmod-600, gitignored file in the sandbox workspace (never in any
  remote URL, git config, commit or log; verified by history search).
  It was shared in plaintext chat during S-003 and therefore remains
  exposed until the owner rotates it — owner action required; not
  claimable as done by any agent.

### CI repair (root cause + fix, all verification left enabled)

Root cause: SQLDelight 2.4.1's `verifyMigrations` requires a committed
`<version>.db` schema snapshot in the sqldelight source folder; the
plugin registers no generator task; the v0.2 schema landed without one.
Fix (dev repo `275ceaf`): `:core:database:generateSchemaSnapshot` task
(JavaExec over the test classpath) writes the snapshot from SQLDelight's
own generated `Schema` object; `1.db` committed (`*.db` binary in
`.gitattributes`); `MigrationBaselineTest` proves the committed snapshot
equals a fresh generation (sqlite_master catalog comparison) and pins
version 1. `./gradlew build` green locally (107 tasks) before pushing;
CI run `50157413378` green (all three jobs).

### Track 1 completion

- **1.2–1.5 audit** (`docs/audits/TRACK_1_ENGINEERING_AUDIT.md`, this
  repository): criterion→code→test mapping for the journal model,
  validation gate, void/reversal/refund mechanics and the FX engine;
  gaps closed in dev repo `2779b12` (8 named tests: wrong-currency
  rejection, user-category/equity-on-transfer rejection, reserved-FX
  positive case, refund-of-reversal/refund, empty entry, rate
  validation, reversal-target existence).
- **1.7 atomic repository** (dev repo `40ecdaf`): `JournalRepository` —
  one transaction per entry (header+postings+event), typed errors, no
  update/delete API path, idempotent replay / typed duplicate-key
  semantics with the UNIQUE constraint as the cross-connection backstop.
  12 tests on real file-backed SQLite including crash-mid-write
  (connection dropped inside an open transaction → journal rollback)
  and restart recovery. Engineering note recorded in the commit: insert
  + last_insert_rowid must be pinned inside one transaction on
  file-backed drivers (the naive form returns 0 from a pooled
  connection and wrote account_id=0 postings — caught by the parity
  tests).
- **1.8 derived-query parity** (same commit): accountTotals /
  netWorthAtBookValue / flowTotals / ledger-with-running-positions;
  5 property tests compare every derived value against the pure domain
  engine over a 120+ entry seeded journal (same-date tie-breaks,
  transfers, card expenses, void mirror pairs, FX entries) — all equal.

### Gate 1 assessment

| Criterion | Status |
| --- | --- |
| Python 46-check baseline | ✓ green (reproduced this session) |
| Kotlin port reproduces golden result | ✓ HarnessOutputTest in CI |
| Schema generation + migration verification in CI | ✓ run 50157413378 |
| Atomicity / idempotency / posting-immutability | ✓ 12 repository tests |
| Derived queries == domain calculations | ✓ 5 parity tests |
| CI green on the latest remote commit | ✓ at checkpoint time (`2779b12`); `40ecdaf`/`db3df93` follow on the same pipeline |
| Device-bound Track 0 measures (P-06 fps, P-01 cold start) | **OPEN** — hardware-only, honestly recorded in ADR-0001 |

**Gate 1: passed** (with the two hardware-only measures explicitly open).
Track 2 (app shell, lock, backup, settings) and the design system are
next; S-004 continues into that work.

### S-004 addendum — design research, the design system, session close-out

- **UI/UX reference audit** (continuation §7.1) —
  `docs/research/UI_UX_REFERENCE_AUDIT.md`: 37 repositories scanned via
  the live GitHub API; 6 deep-inspected at pinned commit SHAs
  (nowinandroid `2982e63c`, nkuppan/expensemanager `4b85a308`,
  Finance-Manager `db207de3`, Expenso `0b495c97`, perako `3c8b13d5`,
  Compose-Expense `d2171949`) — manifests audited for permissions,
  catalogues for telemetry/network, design-system inventories mapped.
  Transferable patterns: nowinandroid's core:designsystem module shape,
  token screenshot galleries (nkuppan), token unit tests
  (Finance-Manager), Expenso's permissionless posture. Rejected:
  Firebase/INTERNET stacks, GPL-3 licences, wrong-platform noise.
- **The Richy Rich design system** (dev `1c387c9`): `core:designsystem`
  — proposal-status tokens (rich ink + gold + spring mint; light+dark),
  tabular-figure money typography, 4dp spacing grid, motion envelope
  (≤350 ms, no shaders in MVP), `RichyRichTheme` entry point, RR
  components (RRAmount/RRCard/RRPrimaryButton/RRBalancePill) with
  light/dark previews, 4 token-discipline tests. The app shell now
  themes with it.
- **CI chain at close-out:** five consecutive green runs —
  `50157413378` (275ceaf), `50157798620` (2779b12), `50159380762`
  (40ecdaf), `50159419313` (db3df93), `50162153079` (1c387c9).
- **Session totals:** dev repo 102764c → 1c387c9 (7 commits, all pushed
  and remote-verified); 93+ tests green across modules (56 domain, 30
  database, 4 designsystem, 3 app); full `./gradlew build` green; ktlint
  + detekt clean; Option A manifest audit clean.
- **Credential hygiene:** all pushes used the one-time-credential
  discipline (never stored in remote URLs/config/commits, never echoed);
  the chat-exposed token file was REMOVED from the workspace at session
  end after the final push. The owner must still rotate the token
  server-side (agent-verifiable only as "removed locally"; rotation is
  an owner action).
- **Not started (next session):** Track 2 app shell/navigation + Hilt,
  app lock, encrypted-DB ADR, RICHY-BACKUP v1, settings; then Track 3
  P0 journeys. The device-bound P-06/P-01 measurements remain open.

## Session S-005 — 2026-12-18 — New-chat continuation: Track 2 implementation start

### S-005 / Stage A — recovery and baseline (session start record)

- **Objective:** execute the owner's continuation directive — recover the
  S-004 checkpoint, then implement Track 2.1 (app shell, four-tab
  navigation, central hero-add, Hilt wiring) and continue through Track 2
  and Track 3 in order, checkpointing both repositories throughout.
- **Recovery verification performed this session:**
  - Dev repo remote HEAD = `1c387c97b9e6` (matches S-004 close-out);
    latest CI run 50162153079 on that SHA: success (all three jobs).
  - Ledger repo remote HEAD = `afc49ea0bc0d` (matches S-004 close-out);
    docs-integrity run 50163446729: success.
  - No newer commits on either repository — no reconciliation needed.
  - Python planning harness re-run locally: **46 passed, 0 failed**,
    "ALL CHECKS PASSED" (matches the recorded golden result).
  - Local Gradle baseline: full `./gradlew build` green on the recovered
    checkout (JDK 21 + Android SDK installed into the sandbox user space
    this session; the box has 4 GB RAM, builds run with a single worker).
- **Task:** Track 2.1 — app shell, four-tab navigation, central hero-add
  action, Hilt wiring (in progress; evidence will be recorded at its
  checkpoint below).

### S-005 close-out — Track 2.1 landed (recorded by S-006 on instruction)

- **Why this entry exists:** the S-005 session ended mid-loop right after
  the Track 2.1 push (`cb50104`); its planning-repo checkpoint was not
  yet written. The S-006 continuation directive ordered the gap closed
  factually. All facts below were re-verified by S-006 against the live
  repositories before recording.
- **Track 2.1 complete** (dev `cb50104`): app shell —
  `RichyRichApplication` + Hilt (`DatabaseModule`: SQLDelight
  `AndroidSqliteDriver` + `JournalRepository` singleton), four-tab
  navigation with per-tab saveable state and ≤350 ms cross-fades, raised
  central hero-add opening a ModalBottomSheet amount-first entry sheet
  (draft survives process death), no fabricated financial figures on the
  placeholder surfaces, Ledger tab keeps the 10k-row prototype, RRTabTest
  (3 unit tests) + instrumented navigation smoke test.
- **Repo hygiene** (dev `da5e258`): 4 tracked `.kotlin/` compiler-session
  artifacts removed; `.kotlin/` ignored.
- **Toolchain findings worth keeping:** kapt is incompatible with AGP 9
  built-in Kotlin — Hilt runs via KSP 2.2.10-2.0.2; repository Kotlin
  unified at 2.2.10 (the AGP 9.5.3 built-in version; a 2.5.0 mix breaks
  `hiltJavaCompileDebug` with kotlin-metadata version errors);
  `android.disallowKotlinSourceSets=false` enables KSP source
  registration; detekt CI now passes explicit source inputs so
  SQLDelight-generated code is never linted (narrow, documented
  exclusion; hand-written sources detekt-clean).
- **CI evidence:** run 50227238229 on `cb50104` — completed/success
  (build+unit tests, ktlint+detekt, no-INTERNET audit). Run 50221185510
  on `da5e258` — success. Ledger docs-integrity 50221163395 on `e833a04`
  — success.
- **Session totals:** dev repo 1c387c9 → cb50104 (2 commits, pushed,
  remote-verified); 92 unit tests green across modules (56 domain + 30
  database + 3 prototype + 3 shell tab-model); full local
  `./gradlew build` green; ktlint + detekt clean.

## Session S-006 — 2026-12-18 — Continuation: close S-005 checkpoint, Track 2.2 app lock

### S-006 / Stage A — recovery verified, S-005 checkpoint closed (start)

- **Recovery verification performed this session (authenticated API):**
  - Dev repo remote HEAD = `cb501046671b` (== S-005 verified checkpoint);
    CI run 50227238229 on that SHA re-confirmed completed/success.
  - Ledger repo remote HEAD = `e833a042a032` (== S-005 session-start);
    docs-integrity run 50221163395 re-confirmed success.
  - No newer commits on either repository — no reconciliation needed.
- **First directive completed:** the S-005 close-out checkpoint (this
  commit): PROJECT_STATE.md, HANDOFF.md, SESSION_LOG.md (S-005 close-out
  entry above), IMPLEMENTATION_BACKLOG.md (2.1 → done with evidence),
  CHANGELOG.md (0.5.0 entry).
- **Next task:** Track 2.2 — app lock (PIN, BiometricPrompt,
  FLAG_SECURE, lockout policy, Keystore, no plaintext secrets) per
  `docs/architecture/SECURITY_ARCHITECTURE.md` +
  `docs/features/SECURITY_AND_PRIVACY.md`, read before coding.

### S-006 / Stage B — Track 2.2 app lock complete (checkpoint)

- **Track 2.2 implemented** (dev `3135ccd`, pushed, remote-verified;
  CI run 50233954909 **completed/success** — all three jobs):
  - **Lock state machine** (`LockState.kt`): pure Kotlin — cold-start
    locked-when-enabled, PIN unlock, wrong-attempt escalation ladder
    (5→30 s, 8→60 s, 11→120 s, 14→5 min cap; persisted deadline so
    process death never clears lockout), relock per configured timeout
    (IMMEDIATE/1 min/5 min/SESSION), biometric unlock, disable path.
  - **PIN verification without stored PIN material** (ADR-0002 in the
    dev repo `docs/adr/0002-app-lock-pin-verification.md`): random
    32-byte seed sealed AES-256-GCM under the Android Keystore key
    `rr-lock-pin` (StrongBox on P+); the stored record is
    HMAC-SHA-256(seed, label‖PIN) + the wrapped seed. A stolen prefs
    file carries ZERO PIN entropy (the seed is random, not PIN-derived).
    Constant-time compare; clear() destroys Keystore key + record
    together; tampered records fail closed.
  - **Lock screen** in the design system (`LockScreen.kt` +
    `LockOverlayHost.kt`): calm consequence-first messaging, PIN field
    (never pre-filled on cold start), cooldown-disabled submit,
    biometric chip only when enrolment exists, platform
    **BiometricPrompt** (no custom biometric code), TalkBack labels.
  - **MainActivity wiring**: FLAG_SECURE set/cleared as the lock's
    enabled state changes (app-switcher/screenshot privacy); `onStop`
    (not onPause) relocks so overlays never falsely lock; the lock
    composes OVER the shell — tab state survives unlocking.
  - **Tests**: 13 JVM tests (LockStateMachineTest 11 + LockGatePolicy
    2) + 7 instrumented tests on the REAL Keystore (round-trip,
    wrong-PIN storm, replace, clear, no-plaintext dump scan, tampered
    record fails closed, on-device unlock flow). App unit tests total:
    **19/19 green** (was 6). Full `./gradlew build` green; ktlint +
    detekt clean (hand-written sources).
  - Lint fix folded in: StrongBox request guarded for API < 28.
- **Next task:** Track 2.3 — encryption spike decision ADR (SQLCipher
  style vs Keystore-wrapped file) + Argon2id calibration
  (SECURITY_ARCHITECTURE.md § 3; measurements on the low-end reference
  device remain the owner's to run — methodology to be recorded).

### S-006 / Stage C — Track 2.3 encryption spike landed (checkpoint)

- **ADR-0003 written** (dev repo `docs/adr/0003-at-rest-encryption.md`,
  dev commit `f2d66d6`): at-rest database encryption decision
  framework — Candidate A (SQLCipher-style page encryption, vendored
  native library) vs Candidate B (Keystore-wrapped whole file, open/
  close-only cipher cost). **Provisional selection: B** — keeps the APK
  native-free (Option-A posture, ≤ 25 MB budget), leaves steady-state
  query/scroll performance untouched, uses only approved primitives.
  Fallback rule documented (switch to A only if on-device open/close or
  the plaintext-window test fails; driver swap stays inside
  DatabaseModule).
- **Real measurements, not estimates** (committed harness
  `core/database/src/test/.../spike/EncryptionSpikeTest.kt`, run on the
  sandbox JVM): 10k-entry journal = 4.79 MB; whole-file AES-256-GCM seal
  133 ms / open 66 ms (round-trip verified); Argon2id m=64MiB t=3 p=1 =
  411 ms (inside the 500 ms budget on THIS JVM, but low-end devices run
  3–6× slower); provisional backup KDF calibration therefore
  m=32MiB t=2 p=1 = 97 ms, recorded per-backup in the header so
  parameters can strengthen without breaking old files. countTxns on the
  plain DB: 3 ms @ 10k rows.
- **On-device numbers stay honestly OPEN** (owner action, methodology
  recorded in the ADR) — no hardware claims made.
- Bouncy Castle `bcprov-jdk18on` 1.83 pinned as the Argon2id provider
  (maintained, audited, pure-Java; also the future backup-container KDF).
- **CI:** first run on `f2d66d6` failed on a transient 429 rate-limit
  downloading the pinned ktlint jar (not a code failure); rerun
  completed/success (run 50235564224; build+unit tests, ktlint+detekt,
  no-INTERNET audit all green).
- **Next task:** Track 2.4 — RICHY-BACKUP v1 container + integrity
  self-check (BACKUP_AND_RESTORATION.md rounds out the same
  AES-GCM + Argon2id engine).

### S-006 / Stage D — Track 2.4 backup container + integrity self-check (checkpoint)

- **RICHY-BACKUP v1 container implemented** (dev `75a06bd`, pushed,
  remote-verified; CI run 50240447566 **completed/success**): new pure-Kotlin
  `core:backup` module — plaintext JSON header (format/app/schema versions,
  Argon2id KDF params recorded per-backup, base64 nonce, key_check GCM tag
  over a fixed constant, payload_sha256, counts, base currency),
  AES-256-GCM sealed payload, magic+hash trailer. `key_check` rejects a
  wrong passphrase in milliseconds BEFORE payload work; verify-then-apply
  restore; readHeader powers the restore preview without decryption;
  version-newer-than-app refused. 8 container tests: round-trip identity
  (via REAL domain journal export/import), wrong passphrase fast+graceful,
  payload byte-flip detected by GCM, header byte-flip detected, truncated
  refused, future-format refused, on-demand verify, preview fields.
- **Integrity self-check (SET-03) implemented**: the 8 documented checks
  over the real database via a new `integrity.sq` (INV-1 balance,
  dangling refs, postings-only-on-posted, reversal-pairs-net-zero,
  refund caps, events-exist, idempotency uniqueness, integer money
  columns) + `IntegritySelfCheck` in core:backup + 4 tests on a real
  seeded DB (healthy journal all-pass; rogue INSERT caught by check 1
  with named detail; missing event caught by check 6; spec wording).
  Engineering note: the posting table's INV-7 UPDATE/DELETE triggers
  rightly blocked the test's tamper UPDATE — the realistic attack is a
  rogue INSERT outside the repository, which check 1 catches.
- **Payload codec**: lossless DTO mapping JournalSnapshot ⇄ JSON
  (kotlinx-serialization 1.9.0 — the newest Kotlin-2.2-compatible line;
  1.10+ requires Kotlin 2.3+). Domain model stays serialization-free.
- **Module graph**: `core:backup` depends on `core:domain` +
  `core:database` + Bouncy Castle (Argon2id) — the same engine will serve
  the DB-at-rest encryption (ADR-0003 Candidate B) without duplication.
- **Tests:** core:backup 12/12 green (8 container + 4 integrity); repo
  totals now 56 domain + 30 database + 12 backup + 19 app = **117 unit
  tests, 0 failures**. Full `./gradlew build` green; ktlint + detekt
  clean.
- **Next task:** Track 2.5 — settings surfaces + base-currency setup
  (E8; INR/en-IN defaults; persistence across restart), then 2.6
  no-network hardening, then Track 3 P0 journeys.


### S-007 — session start + Track 2.5 (2026-12-18)

- **Recovery re-verified at session start:** remote HEADs == S-006 SHAs
  (app `75a06bd`, ledger `9b673d0`) via fresh clone + `git ls-remote`;
  latest CI runs confirmed via the authenticated API (app run
  50240447566 success, planning docs-integrity run 50241518502
  success). Sandbox toolchain rebuilt (user-space Temurin JDK 21 +
  Android SDK platform 37.2/build-tools 37.0.0); the full local
  `./gradlew build` reproduced green (132 unit tests, 0 failures) BEFORE
  any code change — the baseline was real, not taken on trust.
- **Track 2.5 COMPLETE** (dev `f71a824`, pushed, remote-verified):
  settings + base currency. New app module surface `app/settings`:
  - **SettingsRepository** — book-level preferences persisted in the
    DATABASE `settings` table (not SharedPreferences), so every setting
    travels with the book through backup/restore (SETTINGS.md
    acceptance 1). First-run base-currency choice gated to zero accounts
    (finding F-006) and immutable once the first account exists —
    re-basing historical base amounts is forbidden by the product rules;
    format prefs (locale tag, date style, first day of week) are
    display-only and never touch the journal (acceptance 3, tested).
  - **BackupService + atomic `rebuildFromJournal`** — full-book export
    (accounts/txns/postings with names and link guids) through the pure
    domain Journal; restore = one SQLite transaction (wipe + repopulate
    + base-currency setting restore); ANY failure rolls back completely
    and leaves the live book byte-identical (tested with a genuinely
    invalid snapshot). The posting-table wipe is the one authorized
    INV-7 bypass: guards dropped/recreated INSIDE the restore
    transaction; routine immutability re-verified afterwards.
  - **SettingsScreen** — six groups per SETTINGS.md: ledger profile with
    LIVE previews (currency, locale number sample, date sample), theme
    (light/dark/system — drives `RichyRichTheme` immediately, persisted),
    haptics, security (lock status card wired to the live Track 2.2 lock
    state + auto-lock rows), data (backup now via SAF CreateDocument,
    restore via OpenDocument → header counts preview → passphrase
    verify → EXPLICIT destructive confirmation naming the consequence →
    atomic apply; integrity self-check renders the 8 results), behaviour
    (honest "arrives with Track 3" note), about (version, licences,
    privacy posture).
  - **FirstRunBaseCurrencyScreen** — the unskippable onboarding step 1
    with live per-currency samples from the domain Money type.
  - **Tests:** 11 new on real SQLite (SettingsRepositoryTest 7:
  persistence-through-reload, base-currency gate both directions,
  unknown-code refusal, journal orthogonality; BackupRestoreRoundTripTest
  4: export completeness, full-rebuild identity, container round-trip
  through the real journal, failed-restore rollback). Repo total
  **143 unit tests, 0 failures**; full build, ktlint, detekt (0 code
  smells) clean; release APK 2.9 MB unsigned.
- **Honest caveats recorded:** on-device SAF round-trip and the
  biometric enrolment surface remain device/Track-3 work (the
  androidTest suite runs on hardware only); PIN setup UI surfaces with
  the onboarding work (Track 3 scope) — the lock engine itself is
  complete from 2.2.
- **Next task:** Track 2.6 — no-network hardening (merged manifest,
  dependency + egress audits, CI enforcement, airplane-mode regression),
  then Track 2.7 (explicit live-DB at-rest encryption gap).


### S-007 / Track 2.6 — no-network hardening (checkpoint)

- **CI run 50254994590 on `b1ab1a5` = success (all three jobs).** The
  no-network-audit job was hardened from source-grep to BUILT-artifact
  gates: (1) merged debug AND release manifests scanned for any
  network/privacy permission; (2) the real debug APK's permission set
  dumped via aapt2 and matched against the approved matrix (only
  USE_BIOMETIC, USE_FINGERPRINT and the app's own signature-protected
  dynamic-receiver permission — verified locally and in CI); (3) full
  debug+release runtime dependency graphs scanned for network/telemetry
  artifacts (okhttp/retrofit/volley/firebase/crashlytics/analytics/
  play-services/ads/sentry/... — zero hits); (4) main-source scan kept
  as backstop.
- **NoEgressTest** (3 unit tests) added: structural scan (no
  network-capable imports in any main source), manifest posture
  assertions, and documentation of the OS-level guarantee (no INTERNET
  permission → the platform refuses sockets outright).
- One CI iteration was needed: the first version of the source scan
  tripped on the test suite's own assertion string literals; fixed by
  scoping the scan to main sources (commit `b1ab1a5`; intermediate
  `d98aa2f` failed that job, build+tests and lint stayed green).
- Repo totals now **146 unit tests, 0 failures**.
- **Next task:** Track 2.7 — live-DB at-rest encryption (the explicit
  ADR-0003 implementation gap).


### S-007 / Track 2.7 — at-rest encryption ENGINE landed (checkpoint)

- **`b3beecc` pushed, remote-verified** (CI run 50256446193 on the
  commit): `EncryptedDatabase` in `core:backup` — the production
  Candidate-B engine from ADR-0003. RRDBENC1 container layout; seal is
  ATOMIC (temp file → self-verify by re-open → rename; a failed seal
  leaves the previous encrypted container byte-identical); open is
  ATOMIC (plaintext only after full GCM tag + sha256 validation — no
  plaintext file is ever left behind on failure); typed error taxonomy
  (Unreadable/WrongKey/Corrupted/Io); wipePlain overwrites-then-deletes
  the working file (flash-storage honesty documented, never
  over-promised). 8 tests over a REAL seeded SQLite journal:
  round-trip identity (hash + reopened rows), wrong key (no plaintext
  written), every-flipped-byte detection (sampled positions across the
  whole container), truncation at 5 cut points, failed-seal rollback,
  wipe, key freshness, version-newer refusal. Repo total **154 unit
  tests, 0 failures**.
- **Track 2.7 is NOT closed**: the app-module lifecycle wiring (open at
  startup, re-seal at checkpoint/close, Keystore wrapping of the file
  key, process-death/force-stop handling, migration of existing
  plaintext books) and the on-device measurements remain. ADR-0003
  stays Proposed; beta stays gated on this track.



### S-008 — session start (2026-12-18, one-day launch-candidate sprint)

- **Recovery re-verified:** remote HEADs equalled the S-007 close
  exactly (app `b3beecc`, CI run 50256446193 success; ledger `d0457ea`,
  docs-integrity run 50257013930 success). Sandbox had been recycled;
  toolchain rebuilt (Temurin JDK 21.0.6, Android platform 37.2 +
  build-tools 37.0.0) and the FULL baseline build reproduced green
  locally: **154 unit tests, 0 failures** before any change.
- **Document drift fixed** (identified in the S-008 directive):
  PROJECT_STATE/HANDOFF now record the Track 2.7 ENGINE milestone;
  MASTER_CONTEXT/CHAT_STARTER_PROMPT planning-phase language reconciled
  below; CURRENT_PRIORITIES rewritten for the launch-candidate sprint.
- **Sprint order (S-008 directive):** B (security closure of Track 2.7:
  threat-model Candidate B under abrupt termination; likely move to
  SQLCipher page-level encryption with Keystore-wrapped key; test-claim
  hardening) → C (P0 vertical slices: accounts hub, entry flow, ledger,
  dashboard, CSV) → D (UX hardening) → E (release candidate APK + gates).
  Launch decision at the end is evidence-based; gates not met ⇒ honest
  "not ready for public launch" verdict.


### S-008 — Sprint B + C checkpoint (2026-12-18)

**Sprint B — Track 2.7 live-DB security closure (app `ab1528e`):**
- THREAT-MODEL VERDICT: Candidate B (file-layer decrypt-to-plain) leaves
  plaintext DB + WAL/SHM residue after force-stop/process-kill — exactly
  the threat at-rest encryption exists to stop. DEMOTED (ADR-0003
  Revision 1 appended with the evidence; EncryptedDatabase stays as the
  hardened container engine for backup-at-rest uses).
- REPLACEMENT: SQLCipher 4.22.0 page-level encryption (net.zetetic,
  Maven Central) wired through AndroidSqliteDriver(SupportOpenHelperFactory);
  every page + WAL encrypted — no plaintext on disk at ANY lifecycle
  point. DatabaseKeyManager: unique 256-bit CSPRNG DB key per book,
  wrapped by a hardware Keystore key (StrongBox when available); the
  backup passphrase key stays separate (portable). Legacy plaintext-DB
  migration: rows copied in one transaction, plaintext deleted only
  after commit.
- Test overclaims fixed per the directive's review: round-trip identity
  and failed-seal rollback now prove BYTE equality (were size).
- DatabaseEncryptionInstrumentedTest (device-pending): not-plaintext
  file bytes, canary absence, wrapped-blob never contains raw key,
  encrypted-driver round-trip, wrong-key refusal.
- CI on ab1528e initially failed: KSP Metaspace OOM on the 7 GB runner
  with the SQLCipher native lib in the graph; fix = bounded daemon
  memory in the build job (`7ae4211`).

**Sprint C — P0 vertical slices (app `548d1d1`):**
- BookService (use cases: opening balances to Equity, income/expense/
  transfer sides, void-as-reversal, dashboard totals, deterministic
  idempotency so double-taps replay (E14)); AmountParser (exact minor
  units, per-currency exponents, Indian/western grouping, typed errors,
  never silent rounding); CsvExport (RFC-4180, free per D-010).
- Real screens replace placeholders: Dashboard (net worth/assets/
  liabilities/month flows/recent — all journal-derived), Ledger (running
  balances), Accounts hub, EntrySheet (income/expense/transfer + live
  amount preview), FirstAccountSetup (opening balance posted properly).
- Repo totals: 182 unit tests, 0 failures; full build green; ktlint +
  detekt clean (one overlong line fixed at `2930d43`).
- CI runs on ab1528e/548d1d1/7ae4211/2930d43 were still in progress or
  failed-then-fixed at write time; final statuses must be re-verified at
  the next session start (baseline = the last run with a conclusion).

**Honestly open:** instrumented encryption gate + SAF round-trip run only
on hardware; on-device benchmarks (P-06/P-01, ADR-0003 table) remain
owner measurements; P0 journeys 5-9 (splits UI, recurring, search,
per-account history) not yet built; CSV import is P1 and its round-trip
scope stays unclaimed.


### S-009 — session (2026-12-18, continuation sprint)

**Recovery + CI stabilisation (first):**
- Both repos matched the S-008 close (app `2930d43`, ledger `af251b3`);
  trees clean; local full build green at 182/182 BEFORE changes.
- Root cause of the four S-008 runs stuck `in_progress` for hours:
  `7ae4211` bounded Gradle daemon memory in the BUILD job only, while
  the no-network-audit job runs its own `:app:assembleDebug` with
  default daemon memory — the same KSP Metaspace OOM class (SQLCipher
  native lib in the graph), wedging the audit job. Fix: the bound
  applies to the audit job too (`398c034`, CI run 50291137424 — all
  jobs success). The four stuck runs were cancelled as superseded.

**Independent SQLCipher audit (§5) — TWO material findings, both fixed:**
1. `migrateLegacyPlaintextDatabase` opened the SQLCipher DB AT THE
   LEGACY PLAINTEXT PATH — SQLCipher cannot decrypt a plaintext file,
   the copy threw every launch and the catch swallowed it: upgraders
   from pre-encryption builds were silently stuck forever. Rewritten:
   detect legacy by SQLite magic header, open encrypted DB at a
   distinct `.enc` path, ATTACH + copy all tables in ONE transaction,
   verify per-table ROW PARITY, only then delete legacy + -journal/
   -wal/-shm sidecars, rename `.enc` over the legacy path, write the
   marker. Failure at any point leaves the plaintext book untouched
   and retries from a clean destination (`68a9b57`).
2. `wrongKeyCannotOpenTheEncryptedDatabase` ended in a constant-true
   assert — an overclaim. Now either the open fails OR the handle
   yields zero rows; the wrong key must never expose data (`68a9b57`).
- On-device execution of the instrumented gate remains OPEN (hardware).

**P0 vertical slices (all pushed, CI-verified where final):**
- Slice 1 splits (`abe69aa`): domain exact-sum enforcement, balanced
  multi-posting, idempotent double-tap, split UI with live remaining
  amount, long-press hero-add; 10 tests.
- Slice 2 transaction detail + void (`abe69aa`): journal lines, links,
  void-with-required-reason + confirm dialog; 4 tests.
- Slice 4 recurring (`c6e2abc` + `be11f1f`): scheduling engine
  (month-end clamp w/ anchor preservation, leap years, intervals),
  confirm-before-post UI, per-occurrence idempotency, pause/resume,
  rules in settings store; 15 tests.
- Slices 3+8 conflicts recorded for the OWNER (ledger `936a22d`):
  D-REFUND-1 (engine refunds exist and tested; catalog says P1) and
  D-CSVIMPORT-1 (round-trip acceptance needs import; catalog says P1).
  No silent downgrade; Gate A stays PARTIAL.
- Slice 5 per-account history (`cb41e02`): journal-derived running
  balance per account, tappable accounts, empty state; 3 tests.
- Slice 6 search (`cb41e02`): note + account/category search,
  entry-grain dedupe, no-result/prompt states, Insights third tab;
  5 tests. (Honest interim: contentless FTS5 not yet populated —
  documented in-schema; population arrives with the FTS track.)
- Lint fixes: unused non-remembered MutableInteractionSource removed
  (`affbb4f`); Android lintDebug now passes.

**CI status at close:** `affbb4f` run 50300018106 — Build+unit ✓,
No-network audit ✓, ktlint+detekt ✓. `cb41e02`/`be11f1f`/`c6e2abc`
failed on the same lint error fixed in `affbb4f` (chain documented).

**Release artifact:** unsigned release APK from `affbb4f`,
10,973,747 bytes, SHA-256
`c4d89c24a5585ccbeba2dbf62485fc0e8c53ee0b578489f690b7944853558a94`,
permissions audited via aapt2: USE_BIOMETRIC, USE_FINGERPRINT, own
signature permission only. versionName 0.1.0. UNSIGNED — no signing
key exists; owner action required before any distribution.

**Suite at close: 219 unit tests / 0 failures; full build green;
ktlint + detekt clean; Android lintDebug clean.**

**Honestly OPEN:** instrumented encryption/lock/SAF gates on hardware;
P-06/P-01 on-device measurements; TalkBack/screenshot suites; 10k-row
perf on reference device; refunds + CSV-import scope decisions
(D-REFUND-1, D-CSVIMPORT-1); signing key; release notes/publication.

### S-010 — session start (2026-12-18)

- **Recovery verified:** clones of both repositories match the S-009
  remote HEADs exactly (app `affbb4f`, ledger `e691285`); CI re-verified
  via the authenticated API: app run 50300018106 (Build+unit, No-network,
  ktlint+detekt — all success) and docs-integrity run 50301514318
  (success). No newer commits on either `main`.
- **Documentation drift fixed** (the S-009 close-out commit updated the
  session log but left these stale):
  - `PROJECT_STATE.md` still claimed live-DB encryption NOT implemented
    and pointed at Track 2.7 Candidate B as the next task, carried an
    S-007-era progress table and a duplicated next-action. Rewritten to
    the verified reality (SQLCipher 4.22.0 landed S-008/S-009 with the
    migration audit fixes; on-device gate honestly OPEN) and the S-010
    priorities (FTS5, onboarding, categories/tags/payees, QA suites).
  - `HANDOFF.md` ended with obsolete S-007 next steps. Now carries a
    full S-009 close-out entry (CI evidence, audit findings, APK facts)
    and the S-010 start checkpoint with exact next tasks.
  - `IMPLEMENTATION_BACKLOG.md` task 2.7 evidence updated from the
    Candidate-B "NOT closed" state to the SQLCipher outcome (JVM-level
    done, hardware OPEN); 3.7 search marked in-progress with the FTS5
    population remaining; a duplicated 2.6 row removed.
- **Local baseline reproduced BEFORE any code change:** full
  `./gradlew build` + `lintDebug` attempted; BUILD SUCCESSFUL with
  **219 unit tests / 0 failures** (98 app + 66 domain + 31 database +
  20 backup + 4 designsystem). ktlint 1.8.0 (SHA-256-verified) clean;
  detekt 1.23.8 (SHA-256-verified) clean. Honest sandbox caveat:
  `lintDebug`'s lint-analysis step exceeds this 4 GB sandbox's Metaspace
  (the same KSP/AGP memory class CI already tunes on 7 GB runners); CI
  runs it green on `affbb4f`. Toolchain rebuilt user-space: Temurin JDK
  21, Android platform 37.2 + build-tools 37.0.0.
- **Scope unchanged:** D-REFUND-1 / D-CSVIMPORT-1 remain owner-pending;
  no scope changes this session.

### S-010 — Sprint 1 checkpoint: FTS5 population landed (app `db5e9f9`)

- **FTS5 is now live**: `search_index` rows insert INSIDE the post
  transaction (index can never lag the journal); restore rebuilds the
  full index atomically (raw-driver `delete-all` + per-txn reinsert
  inside the restore transaction); the query path runs sanitized
  tokens through MATCH and hydrates matches via a bound-parameter IN
  list on the raw driver. Key discoveries recorded for future
  sessions: contentless FTS5 columns read back as NULL (match on
  `rowid AS txn_id`); SQLDelight's grammar rejects the `delete-all`
  command row and bare `rowid` selects on virtual tables (raw-driver
  escape hatch used, documented in-code); the JdbcDriver binder index
  is 0-based. Sanitizer: letter/digit/underscore tokens only, quoted
  with our own prefix `*`, OR-joined; punctuation/percent/quote/
  injection-like input degrades to empty results, never a MATCH
  expression error. 219 tests green (SearchTest expectations hold on
  the FTS path incl. prefix matching + void/reversal discoverability);
  ktlint + detekt clean. CI on `db5e9f9` pending verification at close.
- Honest gates still OPEN: on-device ≤100 ms first-results budget
  (NFR-03) — JVM tests cannot claim it; a large-corpus perf harness
  and explicit FTS rebuild/restore-parity tests land next session.

### S-011 — session start + Sprint 0/1 (2026-12-18)

**CI failure correction (S-010's real status):** app CI run 50321598305
on `db5e9f9` FAILED — Build+unit tests job: three `core:backup` test
files (`EncryptedDatabaseTest.kt` ×2, `IntegritySelfCheckTest.kt` ×1)
constructed `JournalRepository(db)` without the new `SqlDriver`
parameter; the S-010 session ran only database+app module tests locally
and missed `core:backup`'s test compilation. The other two jobs
(no-network, ktlint+detekt) were green. **S-010's "CI pending" note was
in fact a failure — corrected here.**

**Repair + FTS5 upgrade safety (app `afcb3b6`):**
- The three call sites fixed (`driver` passed; teardown/close semantics
  unchanged — the driver was already in scope and closed per test).
- `ensureSearchIndexBackfilled()` added: open-time divergence check
  (posted-txn count vs index-row count) heals pre-FTS (S-009) books and
  any future drift in ONE transaction; idempotent; a crash mid-rebuild
  retries next launch. Wired at driver creation in DatabaseModule.
- `SearchIndexLifecycleTest` (6 tests on file-backed SQLite): pre-FTS
  book backfill + idempotency; atomic post+index (FK abort leaves BOTH
  journal and index untouched); restore index parity; failed restore
  preserves original book AND index; hostile/Unicode/edge queries safe
  (`100%`, quotes, `NEAR()`, `-`, `*`, NUL bytes, 400-char tokens);
  void/reversal discoverability. searchPostings is posting-grain by
  design; BookService.search dedupes to entry grain (documented in test).
- All modules: **225 tests / 0 failures** (98 app + 66 domain + 37
  database + 20 backup + 4 designsystem); ktlint + detekt clean. CI on
  `afcb3b6` to be verified before further claims.
- Sandbox note: full `build` target cannot complete here (KSP
  Metaspace OOM at 4 GB); module tests + static gates run instead —
  CI executes the full matrix on 7 GB runners.

### S-011 — Sprint 1 completion checkpoint (app `4c72491`)

- **CI REPAIRED AND VERIFIED:** `afcb3b6` CI run 50334405062 — all three
  jobs (Build+unit tests, No-network posture, ktlint+detekt) **success**.
  The S-010 failure is closed.
- **FTS5 upgrade safety complete at JVM level:** backfill gate + 6-test
  lifecycle suite as recorded above (in the S-011 start entry).
- **SQLCipher FTS5 availability gate (instrumented):**
  `Fts5AvailabilityInstrumentedTest` — proves on device that the SHIPPED
  SQLCipher SQLite can create/query contentless FTS5 and that the
  production search path works end-to-end through
  SupportOpenHelperFactory. Compiles in CI; **execution remains a
  hardware gate (OPEN)** — JVM availability is not claimed as device proof.
- **10k corpus benchmark (JVM):** `SearchCorpusBenchmarkTest` — search
  first-100 ~13 ms, uncapped 4000 rows ~22–28 ms, full index rebuild
  ~97–114 ms, posting 10k txns ~8.9 s, all on file-backed SQLite.
  Timings explicitly labeled JVM/not-device; **NFR-03 ≤100 ms first
  results stays reference-device gated (OPEN)**.
- Repo totals now 226 unit tests / 0 failures (37 database incl. the
  lifecycle suite + benchmark). ktlint + detekt clean. CI on `4c72491`
  (run 50336837527) queued at write time; verify before further claims.

### S-011 — session close (verified checkpoints)

- **App `4c72491` CI run 50336837527: ALL THREE JOBS SUCCESS**
  (Build+unit tests, No-network posture, ktlint+detekt). Every app
  commit this session (afcb3b6 → 4c72491) is remotely verified green.
- **Ledger docs-integrity green on every push** (376c9fb, 05a2294,
  5949e3f).
- **VLM QA status recorded honestly** (`docs/qa/VLM_VISUAL_QA_S011.md`):
  the server-side VLM (`z-ai vision`) is AVAILABLE and probe-verified,
  but the sandbox has NO capture path (no emulator/device) — zero
  screenshots exist, zero were reviewed, nothing was fabricated. The
  per-screen protocol is documented and ready to execute on hardware;
  that gate stays OPEN.
- **Session totals:** 226 unit tests / 0 failures; FTS5 upgrade
  safety complete at JVM level (backfill gate + lifecycle suite +
  instrumented gate compiled + 10k benchmark); CI repaired from the
  S-010 failure to fully green.
- **Still OPEN (next session entry points):** Sprint 2 onboarding +
  PIN/biometric UX (HANDOFF.md); Sprint 3 categories/tags/payees; screen
  inventory + VLM QA on hardware; release-gate items (signing, hardware
  instrumented runs, D-REFUND-1/D-CSVIMPORT-1 owner decisions).

### S-012 — session start (2026-12-18)

- **Recovery verified:** remotes == S-011 close (app `4c72491` CI
  50336837527 all-jobs success; ledger `6591efa` docs-integrity
  50337926441 success); no newer commits; trees cleaned of recycle
  mode-noise only.
- **Full-module baseline re-run:** 226 tests / 0 failures (98 app +
  66 domain + 38 database + 20 backup + 4 designsystem). The build-level
  `StreamCorruptedException` was a corrupted Gradle transform cache —
  the failing KSP task re-ran clean in isolation; not a code failure.
- **Drift reconciliation (this commit):** PROJECT_STATE.md was still at
  S-010-start (FTS5 "not populated", onboarding/PIN "incomplete");
  IMPLEMENTATION_BACKLOG 3.7 still "IN PROGRESS". Both now state the
  S-011/S-012 reality; HANDOFF gains the current-session section.

### S-012 — Sprint 1: guided onboarding journey landed (app `7d4a8d6`)

The complete vertical slice per SCREEN_SPECIFICATIONS § 15/16:
persisted step cursor (resume-after-process-death proven by test),
required base-currency gate, appearance, first account + opening
balance through BookService/equity, PIN create/confirm through the
real Keystore-backed store (new `PinStore` interface seam so JVM tests
double it; LockGateViewModel/DI now inject the seam), honest biometric
branches via BiometricManager, auto-lock timeout, dashboard arrival.
10 OnboardingViewModelTest cases; suite 237 / 0; ktlint + detekt clean.
CI on `7d4a8d6` pending at write time — verify before describing it
green. Compose UI tests / device execution / VLM capture remain OPEN
(no emulator in this sandbox).

### S-012 — Sprint 1 close + session close (verified checkpoints)

- **App `7d4a8d6` CI run 50344991670: Build+unit tests FAILED** — two
  Android lint errors in my onboarding code (LocalContext resource
  lookup not configuration-aware; StateFlow.value inside composition).
  Both fixed (`1c1cac8`): `stringResource` hoisted into composition;
  `collectAsState` for the onboarding flow. Local `:app:lintDebug` now
  clean; full suite re-run 237 / 0.
- **App `1c1cac8` CI run 50348111463: ALL THREE JOBS SUCCESS**
  (Build+unit tests, No-network posture, ktlint+detekt). The guided
  onboarding vertical slice is landed and CI-verified.
- **Ledger drift reconciliation pushed** (`cdc2c10`, docs-integrity
  run 50345128466 success): PROJECT_STATE no longer describes S-010;
  IMPLEMENTATION_BACKLOG 3.7 marked DONE at JVM level with device gates
  honestly open; HANDOFF carries the current-session section.
- **VLM QA re-probe (this session):** capture path still absent — no
  emulator binary, no adb, no system images, and **no /dev/kvm**; the
  VLM CLI itself remains verified available. Recorded in
  `docs/qa/VLM_VISUAL_QA_S012.md` with the exact owner action required.
- **Session totals:** app +3 commits (7d4a8d6, 1c1cac8) landing the
  S-012 Sprint 1 minimum objective (onboarding + security setup
  vertical slice) with 237 tests / 0 failures and all static gates
  clean; planning +2 commits (cdc2c10, this close-out).
- **Next entry point:** S-012 Sprint 2 — category/tag/payee journeys
  (D-012; minimum payee capture only, directory P1), then Sprint 3
  polish, then Sprint 4 VLM QA when capture hardware exists.

### S-013 — session start (2026-12-18)

- **Recovery verified:** remotes == S-012 close (app `1c1cac8` CI
  50348111463 all three jobs success — the final green onboarding commit
  after the two lint repairs; ledger `3c39dc8` docs-integrity
  50349861664 success); trees clean; no newer commits.
- **Credential policy change per the S-013 directive § 5:** the
  chat-exposed token is treated as compromised and is NO LONGER USED —
  removed from the sandbox credential helper and disk. No alternative
  authenticated mechanism exists here (no gh CLI, no SSH key; anonymous
  GitHub API rate-limited). Consequence: this session accumulates local
  commits; PUSH IS BLOCKED until the owner provides a fresh credential
  through a secure channel. No fake push will be reported. CI checks for
  already-pushed commits were verified during S-012 close.
- **Drift repair (this commit):** PROJECT_STATE snapshot now names the
  final S-012 SHAs and the honest 7d4a8d6→1c1cac8 lint-repair story;
  HANDOFF's stale "CI pending" line fixed; CURRENT_PRIORITIES rewritten
  from the obsolete S-008 list to the S-013 priorities; BACKLOG 3.4
  marked in progress; implementation map recorded in
  `docs/engineering/IMPLEMENTATION_MAP_S013.md` (source-audit facts:
  payee_id column unused, tag tables unwritten, FTS payee/tag columns
  empty, subtype column free for merge mapping, seeding per-name via
  runCatching).

### S-013 — implementation close (2026-12-18)

- **Phase B (data/domain):** account.sq/tag.sq/payee.sq/posting.sq
  query additions; JournalRepository category ops (create/rename/
  archive/restore/reorder/children/recents/totals with ADR-0004
  view-folding merge), PostMetadata atomic post path (payee get-or-
  create + tags + FTS text inside the post transaction), tag ops with
  per-row index updates and atomic rebuilds, wipeAllTables parity.
  17 repository cases green.
- **Phase C (service/UI):** EntryDraft payee/tags; central
  validateCategoryUse (Result-contract failures for archived/merged/
  wrong-type categories); per-name idempotent seeding; EntrySheet
  type-aware picker + payee + tags; CategoryManageScreen + Settings
  entry; LedgerScreen fold-aware filter. 8 service cases green.
- **Gates:** suite 261 / 0 across all five modules; ktlint clean;
  detekt clean; lintDebug clean (after fixing one StateFlow-in-
  composition error in my own code, caught by lint before any push);
  no-network posture unchanged. Two environment artifacts recorded:
  Gradle Metaspace ceiling on the default lint heap (worked around
  with -Dorg.gradle.jvmargs), and a corrupted KSP cache from two
  gradle runs colliding (cleared, re-ran clean).
- **Compose UI tests:** compiled against the production SQLCipher
  driver stack (`:app:compileDebugAndroidTestKotlin` green);
  NOT executed — no device (documented, not claimed).
- **Push blocker (§ 5):** verified by attempt — no credential
  mechanism; exposed token removed and unused. App `6a3986e` and the
  planning commits of this session are LOCAL ONLY. CI on them: OPEN.

### S-013 — push + CI verification close (2026-12-18)

- Pushed with the owner-authorized fresh credential: app 6a3986e +
  d2d2c1f, ledger e80ca80 (plus this commit). Remote HEADs == local.
- CI: ledger docs-integrity GREEN (50362141359). App 6a3986e: 2/3
  green; detekt job failed on 3 real findings (pinned 1.23.8 stricter
  than the local jar — a local-gate gap, now closed: all local detekt
  runs use the pinned SHA-verified jar).
- Fix d2d2c1f: CategoryLibraryViewModel extracted (library vs journal
  separation), EntryMetadata + CategoryActions bundles, parcel-safe
  dialog state. CI run 50365563792: ALL THREE JOBS SUCCESS.
- The credential was removed from the sandbox post-push; ROTATE it
  (shared in chat).

### S-014 — session start + implementation close (2026-12-18)

- **Recovery verified:** remotes == S-013 close exactly (app `d2d2c1f`
  CI 50365563792 all-jobs success; ledger `3e4f81a` docs-integrity
  50366455136 success); trees clean; no stashes/detached heads/merges.
- **Toolchain rebuilt:** user-space Temurin JDK 21 (system Java was
  JRE-only — no javac; the first build attempt failed on the missing
  compiler), Android SDK platform 37.2 + build-tools 37.0.0, ktlint
  1.8.0 + detekt 1.23.8 (both SHA-256-verified against the CI values).
- **Baseline re-run BEFORE changes:** 261 tests / 0 failures across
  five modules (matches S-013 exactly); ktlint + pinned detekt clean.
  Infrastructure event (not a code failure): the first full-`build`
  invocation died with the Gradle daemon OOM-killed (4 GB sandbox;
  kernel log shows the 1.9 GB RSS java kill). Gates subsequently ran
  module-sequentially with `--max-workers=1`, all green.
- **Workstream A (backup/restore metadata parity) landed:** payload
  v1.1 optional metadata fields (account subtype NAME-form merge
  markers, parent names, archivedAt, sortOrder, icon/color; payees;
  tags; txnTags; per-txn payee; book-scoped settings); container
  format_version stays 1; v1.0 payloads restore with v1 behaviour.
  `rebuildFromSnapshot` one-transaction restore with parents-first
  accounts, merge-marker name↔id translation, two-pass link + payee
  backfill (the v1 restore had SILENTLY DROPPED
  reverses/refunds/supersedes links — now restored). Table inventory
  documented at app `docs/backup/BACKUP_TABLE_INVENTORY.md`.
- **Two real defects found by the new tests, fixed:**
  (1) merge markers stored DB row ids — freshly allocated on every
  restore, so a restored marker pointed at the wrong account; the
  payload now carries the target NAME with repository-side translation.
  (2) repeated restore failed — the first restore's `_restore`-named
  INV-7 guard triggers blocked the second wipe; guard-off now drops
  both the original and `_restore` trigger names.
- **Workstream B (CSV contract) landed:** schema v2 documented
  (app `docs/features/CSV_EXPORT_CONTRACT.md` — 16 posting-grain
  columns, UTF-8 no BOM, CRLF, RFC-4180, integer minor units,
  locale-independent, split/transfer/reversal semantics, filtered
  export == view, v1→v2 notes, no import per D-CSVIMPORT-1); exporter
  extended (status/account_type/category/payee/tags/note/reverses;
  merged categories keep historical names); Settings → Data CSV
  export button with SAF create-document + rows/bytes completion
  summary; 12-test regression suite (incl. RFC-4180 hostile fields,
  10k-entry export 1091 ms JVM < 5 s bound).
- **Workstream C (QA honest limits):** environment re-probed — adb
  exists but zero devices, no USB bus, no system images, no AVDs, no
  /dev/kvm; VLM CLI available but no capture path (no screenshots
  exist; none fabricated; no VLM-passed claims).
  `BackupRestoreCsvUiTest` added COMPILED-ONLY with in-file status
  labels.
- **Local gates at `7b6f462`:** 276 tests / 0 failures (+15 over
  baseline: +6 backup round-trip, +9 net CSV); ktlint clean; pinned
  detekt 1.23.8 clean (structural fixes for the 4 findings: Entry
  bundle for the test fixture, CsvExportSection extraction — no
  threshold edits, no suppressions); lintDebug clean; no-network
  posture green (APK permissions == approved matrix).
- **Credential policy:** pushed through the owner-authorized
  credential supplied with the S-014 directive — used once via a
  chmod-600 gitignored file, never in URLs/args/config/commits/logs;
  removed after push. It appeared in chat and MUST be rotated (owner).
\n### S-015 — 2026-12-18 — S-014 fidelity fixes + fail-closed restore (LOCAL ONLY: authorship/push blockers)

- **Recovery verified:** remotes == S-014 close exactly (app `7b6f462` CI
  50379346922 all-jobs success; ledger `0e29775` docs-integrity
  50379351748 success); trees clean; toolchain persisted from S-014.
- **AUTHORSHIP BLOCKER (D-003, master prompt §10):** the environment's
  git identity is still `Z User <z@container>`; D-003 requires the
  owner's identity `hello-aditya-dev
  <299453785+hello-aditya-dev@users.noreply.github.com>` via repo-local
  config. Per §10.4 this session created NO commits and did NOT spoof
  authorship or rewrite published history. The S-014 narrative's claim
  that `Z User` commits matched remote history as D-003 compliance was
  WRONG — S-014's commits do NOT satisfy D-003; recorded here so the
  record is honest.
- **PUSH BLOCKER (master prompt §9):** no authorised push channel exists
  in this environment (no gh auth, no SSH agent, no stored credential);
  reusing the S-014 chat-shared token is forbidden. All S-015 work is
  verified locally and preserved UNPUSHED in the working tree; the owner
  must configure an approved channel outside chat, then a future session
  can commit/push (with the D-003 identity configured by the owner).
- **Baseline re-run before changes:** 276 tests / 0 failures across all
  five modules (matches S-014 exactly); ktlint + pinned detekt 1.23.8
  clean. Hardware re-probe: still no device/USB/KVM/system-images/AVDs —
  all connected/VLM gates OPEN; zero screenshots captured or reviewed.
- **P0-A fixed (CSV split-category fidelity):** schema v3 — `category` is
  now posting-grain (each row's own category; empty on counterpart
  rows). The S-014 v2 form repeated ONE txn-grain category on every row
  of a split, misstating multi-category splits; the defect was
  reproduced first, then fixed in exporter + contract + tests together
  (no silent schema change).
- **P0-B fixed (logical row count):** `CsvExport.Result(csv,
  dataRowCount)`; Settings and the new ledger export report the
  exporter's exact record count — never physical newlines (RFC-4180
  quoted fields may contain CR/LF; proven by a multiline-note test).
- **P0-C delivered (filtered export UX):** `BookViewModel.exportVisibleCsv`
  exports EXACTLY the visible filtered rows (no re-query/re-filter);
  LedgerScreen gains an 'Export view as CSV' SAF flow with busy state,
  exact rows/bytes completion and failure surfacing. The VM stays
  Context-free (the composable supplies the SAF write).
- **P1-D fixed (tag delimiter):** tag join separator is now U+001F UNIT
  SEPARATOR, and a single central validation seam
  (`requireTypeNameSafe`) rejects control characters in tag/category/
  payee names on every create/rename/post path — commas, quotes,
  semicolons and Unicode stay valid. ADR-0005 records the decision.
- **P1-E fixed (fail-closed restore):** `validateRestoreMetadata` runs
  FIRST inside the restore transaction, BEFORE the wipe; rejects
  duplicate names, missing/self/cyclic parents, unresolvable merge
  targets, tag/payee/link references outside the payload, journal link
  GUIDs that do not resolve, non-allowlisted settings keys (a crafted
  payload can no longer overwrite `app.*` state), and control
  characters in carried names. The S-014 permissive fallbacks are
  removed. Diagnostics are typed codes without names/values.
- **Tests:** +24 (app 126→133, database 54→59, backup 26→38) —
  `BackupValidationFailClosedTest` (12: every rejection leaves the live
  book unchanged), `TypeNameSafetyTest` (5), `FilteredCsvExportTest`
  (5: export==view, logical counts, empty set, failed write, dismiss),
  +2 CSV cases (multi-category split under different posting orders;
  hostile tag names round-trip). **Full suite: 300 tests / 0 failures.**
- **Gates (local):** 300/300; ktlint clean (after a `-F` pass over the
  session's scripted edits); pinned detekt 1.23.8 clean (the 10
  post-edit findings were formatting artifacts the ktlint pass
  resolved — no suppressions, no threshold changes); `lintDebug`
  clean; no-network posture green (APK permissions == approved matrix,
  merged manifests clean, no network API in source).
- **Not done / honest limits:** no commits, no push, no CI runs for
  S-015 within S-015 itself (both blocked above; delivered by S-017 —
  see the S-017 entry); no device/connected/VLM evidence (hardware
  absent); CSV import remains D-CSVIMPORT-1 (owner-pending); v2→v3 is a
  documented behavioral change (the app reads no CSV; no consumer
  migration exists).

### S-016 — 2026-12-19 — preserve, verify, audit S-015; JSON tags fix; void+repost slice

- **Sprint 0 preservation:** full git-state records for both repos;
  recovery snapshots OUTSIDE the repos at
  `richy-rich-s016-recovery-2026-12-19/` (staged/unstaged/tracked
  patches, untracked tars, manifests, SHA-256 checksums, README,
  reconstructed S015_OWNER_REPORT). Reconstruction TESTED in disposable
  worktrees at the exact S-014 SHAs: byte-identical to the dirty trees.
  Remotes re-verified equal to the baselines; secrets sweep clean.
- **Sprint 1 reproduction:** the FULL S-015 gate battery re-run as-is —
  300/300, ktlint 0, pinned detekt 1.23.8 exit 0 (jar SHA == CI pin),
  lintDebug 0, androidTest compiles, no-network green, docs-integrity
  green, accounting harness 46/0. The S-015 report reproduced exactly.
- **§5.1 audit:** P0-A/B/C and P1-E verified correct in source. TWO
  DEFECTS FOUND AND FIXED: (1) the S-015 U+001F tag join put a raw
  control byte inside CSV cells — outside RFC-4180 TEXTDATA — replaced
  with a JSON-array-of-strings encoding (tagsToJson/parseTags), fully
  printable and unambiguous for ANY tag value; contract + ADR-0005 +
  tests updated. (2) two S-014-legacy restore exception messages
  embedded payload-derived guid/account names — scrubbed to typed
  codes. Post-fix battery 300/300 all green; r2 snapshots taken.
- **Sprint 2 selection (per §6.1 rule):** recurring (3.5) audited
  complete at the confirm/pause/resume/rules level; refunds are
  D-REFUND-1-blocked (not touched). Selected 3.3's missing edit half:
  **void + repost**.
- **Sprint 2 implementation (isolated worktree at 7b6f462 + the
  S-015+audit changeset):** `BookService.entryForRepost(guid)` +
  `RepostDraft` (journal-truth prefill; EntryDraft conventions:
  primary = money place, secondary = category / transfer "To";
  multi-debit splits return null), `BookViewModel.draftForRepost`,
  `EntrySheet(prefill)`, `TxnDetailSheet(onVoidAndRepost)` with its own
  confirm title (reason still required), LedgerScreen hosting with
  process-death-safe saveable draft, `RepostDraftTest` (6). Worktree
  battery 306/306, all gates green.
- **Not done in S-016:** no commits/push (blockers), no
  device/connected/VLM evidence; a sandbox shell outage interrupted the
  final S-016 checksum regeneration (scripted for S-017).

### S-017 — 2026-12-19 — owner-directed commit & push delivery

- **Sandbox recycling survived:** between sessions the sandbox wiped
  BOTH repos' entire contents (not just .git) and the S-016 worktree.
  Phase 0 re-verified all five recovery snapshot sets against their
  SHA-256 checksums, confirmed both remotes still at the S-014
  baselines, and rebuilt everything from the snapshots. The toolchain
  was also re-provisioned (portable JDK 21 from Adoptium; android-37.2
  platform jar restored) before any gate ran.
- **Commits (app):** three on main with the D-003 owner identity
  (`hello-aditya-dev`, repo-local config only): b5a3067 (S-015),
  4bd905f (S-016 audit), 4be0f2d (S-016 void+repost). The committed
  final tree was byte-compared against the S-016 worktree
  reconstruction: 167 files, 0 mismatches. One aborted empty commit
  (a patch-application artifact) was reset before the real one.
- **Full local CI mirror before push:** 306/306 (66/59/38/4/139 incl.
  RepostDraftTest 6), ktlint 0, pinned detekt 0 (SHA == CI pin),
  lintDebug 0, androidTest compiles, assembleDebug OK, APK permissions
  == approved matrix, merged manifests clean, dependency graph clean of
  network/telemetry, main-source no-network audit clean (a local-only
  false positive from an over-broad grep was investigated and cleared
  by reproducing CI's exact command).
- **Push:** main advanced 7b6f462 → 4be0f2d (fast-forward, no history
  rewritten). Token discipline: one-shot use via a self-deleting
  GIT_ASKPASS helper — never in argv, files, config, or the remote URL.
  **Owner instruction remains: revoke this chat-pasted token.**
- **This ledger update:** planning r1 state + S-016 entries + this
  S-017 entry, committed and pushed with the same identity; docs
  integrity re-run before the push.
- **CI results (verified, both runs):** app run 50469164532 (push
  4be0f2d) — **ALL JOBS SUCCESS**: "Build + unit tests" (11 steps),
  "ktlint + detekt" (8 steps), "No-network posture (merged manifest +
  APK + deps)" (15 steps); every step succeeded. Ledger run 50469397477
  (push ac63eb6) — **SUCCESS** (docs integrity: 94 required / 98
  checked). Links:
  https://github.com/hello-aditya-dev/richy-rich-app/actions/runs/50469164532
  https://github.com/hello-aditya-dev/richy-rich-ledger/actions/runs/50469397477
- **Honest limits:** device/connected/VLM gates remain OPEN (no
  hardware); CSV import remains D-CSVIMPORT-1; refunds remain
  D-REFUND-1.
