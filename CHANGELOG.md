# Changelog

All notable changes to this repository's documentation are recorded here.
Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project's planning documentation tracks versions as
`major.minor.patch` where `minor` marks a completed planning milestone.

## [0.6.5] — 2026-12-19 (S-017: DELIVERY — app work committed & pushed; blockers resolved under owner instruction)

### Delivered

- **App repo pushed: `7b6f462 → 4be0f2d`** — three commits authored with
  the D-003 owner identity (repo-local config): S-015 (b5a3067), S-016
  audit fixes (4bd905f), S-016 void+repost (4be0f2d). Fast-forward; no
  history rewritten. Committed tree byte-verified against the recovery
  snapshots (167 files, 0 mismatches). Full local CI mirror green
  before the push (306/306; ktlint 0; pinned detekt 0; lintDebug 0;
  androidTest compiles; assembleDebug; no-network posture green).
- **Disaster recovery proven in production:** the sandbox recycled and
  wiped both repo trees between sessions; everything was rebuilt from
  the S-016 recovery snapshots (checksum-verified) and the toolchain
  re-provisioned, with no data loss.

### Security

- The chat-pasted token was used ONCE for the owner-instructed push via
  a self-deleting askpass helper (never in argv, files, config, or
  remote URL). **Owner action recorded: revoke it — chat exposure makes
  it compromised regardless.**

### Changed

- `SESSION_LOG.md`: S-016 and S-017 entries (preservation, audit,
  implementation, delivery details, honest limits).
- `HANDOFF.md`: S-017 state ladder (pushed/CI/device columns) and the
  S-018 next-task list.
- `CURRENT_PRIORITIES.md`: delivery status; remaining owner actions
  (token revocation, device gates).
- `docs/context/IMPLEMENTATION_BACKLOG.md`: 3.3 marked with the S-016
  void+repost addition (now pushed).

## [0.6.4] — 2026-12-19 (S-016: preserve + verify + audit S-015; JSON tags fix; void+repost slice — all LOCAL ONLY)

### Added

- **Recovery system for unpushed work:** `richy-rich-s016-recovery-2026-12-19/`
  — r1 (S-015) and r2 (post-audit) snapshots of both repos with
  patches/untracked tars/manifests/SHA-256 checksums, byte-identical
  reconstruction PROOF in disposable worktrees, README_RECOVERY.md and
  the reconstructed S015_OWNER_REPORT.
- **S-016 engineering (isolated worktree, unpushed at the time):** 3.3's
  missing edit half — void + repost: `entryForRepost`/`RepostDraft`
  (journal-truth prefill derivation), `EntrySheet(prefill)`,
  `TxnDetailSheet(onVoidAndRepost)`, death-safe LedgerScreen hosting,
  `RepostDraftTest` (6). Worktree battery 306/306, all static gates
  green.

### Fixed (audit findings in S-015's unreleased work)

- CSV `tags` encoding: the S-015 U+001F join violated RFC-4180
  `TEXTDATA` (raw control byte in a cell) — replaced with a JSON
  array-of-strings (`tagsToJson`/`parseTags`), printable and
  unambiguous for any tag value; contract + ADR-0005 + tests updated.
- Security: two S-014-legacy restore exception messages embedded
  payload-derived guid/account names — scrubbed to typed codes.

## [0.6.3] — 2026-12-18 (S-015: S-014 fidelity fixes verified locally; authorship/push blockers recorded)

### Added

- **S-015 evidence (LOCAL ONLY — unpushed working tree):** CSV schema v3
  (posting-grain categories — fixes multi-category split misstatement),
  logical row counts in every export summary, ledger filtered-view CSV
  export, fail-closed restore validation (ADR-0005), control-character
  name safety at a single central seam. +24 tests (300/0 total), ktlint,
  pinned detekt, lintDebug, no-network and docs-integrity all green
  locally.

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`, `CURRENT_PRIORITIES.md`,
  `SESSION_LOG.md`: S-015 status recorded; **D-003 authorship
  discrepancy made visible** (the S-014 closeout wrongly claimed
  compliance; S-014 commits are authored by the sandbox identity) and
  the push blocker documented. No S-015 commits exist; both working
  trees carry the verified work awaiting owner action.

## [0.6.2] — 2026-12-18 (Phase 1: S-014 backup/restore metadata parity + CSV contract)

### Added

- **S-014 evidence** (app commit `7b6f462`): payload v1.1 backup metadata
  (merge markers by NAME, hierarchy, archive, sort, payees, tags, joins,
  book-scoped settings) with one-transaction metadata restore; two real
  defects fixed (unstable merge-marker ids; repeated-restore trigger
  collision); 6-test round-trip suite incl. FTS parity, idempotency,
  failure atomicity and v1.0 compatibility. Table inventory at app
  `docs/backup/BACKUP_TABLE_INVENTORY.md`.
- **CSV export contract v2** (app `docs/features/CSV_EXPORT_CONTRACT.md`):
  16 posting-grain columns with category/payee/tags/reverses; Settings →
  Data export wiring (SAF + completion summary); 12-test regression
  suite incl. RFC-4180 hostile fields and the 10k-entry bound
  (1091 ms JVM). Import intentionally NOT implemented (D-CSVIMPORT-1).

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`, `CURRENT_PRIORITIES.md`, backlog
  3.9: S-014 state recorded; exact next task = S-015 owner device gates
  (connected tests, SQLCipher/FTS5 instrumented, SAF round-trip, CSV
  device timing, VLM capture) or JVM-possible Track 3.5 work.

## [0.5.5] — 2026-12-18 (Phase 1: Track 2.6 no-network hardening complete — S-007)

### Added

- **Track 2.6 evidence** (dev repo `b1ab1a5`, CI run 50254994590 green —
  all three jobs): the CI no-network audit now gates the BUILT
  artifacts — merged debug+release manifests, the real APK permission
  set (aapt2) against the approved matrix, full dependency-graph scans
  for network/telemetry artifacts, plus the main-source backstop;
  NoEgressTest (3 unit tests) enforces the posture structurally.

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`, backlog: Track 2.6 complete; exact
  next task is Track 2.7 (live-DB at-rest encryption, the explicit gap).

## [0.5.4] — 2026-12-18 (Phase 1: Track 2.5 settings + base-currency setup complete — S-007)

### Added

- **Track 2.5 evidence** (dev repo `f71a824`): the settings product
  surface — SettingsRepository (book prefs in the DB settings table,
  carried by backup/restore), first-run base-currency choice gated to
  zero accounts and immutable afterwards, BackupService with the atomic
  one-transaction restore (failure rolls the live book back untouched),
  the six-group SettingsScreen (live format previews, theme applying
  immediately, security status card on the Track 2.2 engine, SAF
  backup/restore with explicit destructive confirmation, integrity
  self-check results) and the FirstRunBaseCurrencyScreen onboarding
  step. 11 new tests on real SQLite; repo total 143, 0 failures.
- Session-log S-007 record with full recovery + CI evidence.
- Backlog: task 2.5 marked DONE with evidence; explicit task 2.7 added
  for the live-database at-rest encryption gap (ADR-0003 remains
  spike-only; customer beta gated on it).

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`: Track 2.5 complete; exact next task
  is Track 2.6 (no-network hardening), then 2.7, then Track 3 P0.

## [0.5.3] — 2026-12-18 (Phase 1: Track 2.4 backup container + integrity self-check complete — S-006)

### Added

- **Track 2.4 evidence** (dev repo `75a06bd`, CI run 50240447566 green):
  new pure-Kotlin `core:backup` module — the RICHY-BACKUP v1 container
  (Argon2id per-backup parameters, AES-256-GCM, key_check millisecond
  wrong-passphrase rejection, verify-then-apply restore, counts/
  base-currency restore preview, format-version refusal) with 8 container
  tests including round-trip identity over a real journal; the integrity
  self-check (8 SET-03 checks over the real database, 4 tests incl.
  tamper detection). Repo unit total: 117 tests, 0 failures.
- Session-log S-006 records for Track 2.2 (app lock) and Track 2.3
  (encryption spike) with full CI evidence.

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`: Tracks 2.2/2.3/2.4 complete; exact
  next task is Track 2.5 (settings + base currency).
- `docs/context/IMPLEMENTATION_BACKLOG.md`: tasks 2.2, 2.3, 2.4 marked
  done with SHAs, test evidence and open on-device caveats.

## [0.5.2] — 2026-12-18 (Phase 1: Track 2.3 encryption spike landed — S-006)

### Added

- **Track 2.3 evidence** (dev repo `f2d66d6`, CI run 50235564224 green):
  dev ADR-0003 (at-rest encryption: SQLCipher-style vs Keystore-wrapped
  file; provisional = wrapped file, native-free; fallback rule) with
  MEASUREED baselines from the committed `EncryptionSpikeTest` harness —
  AES-256-GCM whole-file seal/open 133/66 ms @ 10k entries (4.79 MB),
  Argon2id 411 ms (m=64 MiB t=3) / 97 ms (m=32 MiB t=2, the provisional
  backup KDF calibration, recorded per-backup in the header). On-device
  reference numbers stay OPEN (owner; methodology in the ADR).
- Bouncy Castle pinned as the Argon2id provider (maintained, audited).

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`: Track 2.3 spike complete; exact next
  task is Track 2.4 (RICHY-BACKUP v1 + integrity self-check).
- `docs/context/IMPLEMENTATION_BACKLOG.md`: task 2.3 marked done at
  spike-scope with measurements and the OPEN on-device caveat.

## [0.5.1] — 2026-12-18 (Phase 1: Track 2.2 app lock complete — S-006)

### Added

- **Track 2.2 evidence** (dev repo `3135ccd`, CI run 50233954909 green):
  app lock — pure lock-state machine (cold-start locked, wrong-PIN
  lockout ladder with persisted deadlines, relock timeouts, biometric
  unlock), Keystore-backed PIN verification with no stored PIN material
  (dev ADR-0002), platform BiometricPrompt, FLAG_SECURE app-switcher
  privacy, lock screen in the design system. 13 unit + 7 instrumented
  Keystore tests; app unit total 19/19 green.
- **S-006 session-start record** (SESSION_LOG): recovery re-verified,
  S-005 checkpoint closed factually.

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`: Track 2.2 complete; exact next task
  is Track 2.3 (encryption spike ADR + Argon2id calibration).
- `docs/context/IMPLEMENTATION_BACKLOG.md`: task 2.2 marked done with
  commit SHA and test evidence (PIN-setup UI lands with 2.5/3.1).

## [0.5.0] — 2026-12-18 (Phase 1: Track 2.1 app shell complete — S-005 closed out by S-006)

### Added

- **S-005 close-out record** (SESSION_LOG): the S-005 session ended
  mid-loop after the Track 2.1 push; this checkpoint was written by S-006
  per the owner's continuation directive, with every fact re-verified
  against the live repositories.
- **Track 2.1 evidence** (dev repo `cb50104`): four-tab app shell with
  per-tab saveable state, central hero-add entry sheet, Hilt wiring via
  KSP (kapt is incompatible with AGP 9 built-in Kotlin), repo-wide Kotlin
  unified at 2.2.10; CI run 50227238229 green (all three jobs).
- **Repo hygiene record** (dev `da5e258`): tracked `.kotlin/` compiler
  artifacts removed; ignore rule added.

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`: S-005 close-out snapshot — Track 2.1
  complete; **exact next task = Track 2.2 app lock** (PIN, BiometricPrompt,
  FLAG_SECURE, lockout, Keystore).
- `docs/context/IMPLEMENTATION_BACKLOG.md`: task 2.1 marked done with
  commit SHA and test evidence.

## [0.4.0] — 2026-12-18 (Phase 1: Track 1 complete — Gate 1 passed, S-004)

### Added

- **CI repair record** (dev repo ADR-0001 S-004 addendum + SESSION_LOG):
  SQLDelight migration verification now runs on a committed schema
  baseline (`generateSchemaSnapshot` + `1.db`); CI run 50157413378 green.
- **`docs/audits/TRACK_1_ENGINEERING_AUDIT.md`**: the backlog 1.2–1.5
  requirement→code→test mapping with gap-closure evidence.
- **Session S-004 log**: baseline recovery, CI repair root cause, Track
  1.7/1.8 completion evidence, Gate 1 assessment (passed; two
  hardware-only measurements honestly open).

### Added (S-004 close-out)

- `docs/research/UI_UX_REFERENCE_AUDIT.md`: 37 repositories scanned, 6
  deep-inspected at pinned SHAs — transferable patterns vs privacy
  rejections, FOMO/pump.fun quality translation, licence notes.
- Design system first increment in the dev repo (`1c387c9`):
  core:designsystem proposal tokens (light/dark), tabular money
  typography, motion envelope, RR components with previews, 4 token
  tests; the app shell now themed with it.

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`: S-004 close-out snapshot — next task
  is Track 2.1 (app shell + navigation + Hilt).
- `docs/context/IMPLEMENTATION_BACKLOG.md`: Track 1 tasks marked done
  with commit SHAs and test evidence.

## [0.3.0] — 2026-12-17 (Phase 1: implementation start — session S-003)

### Added

- **D-017** (owner-directed): implementation start + the development
  repository `richy-rich-app`; pending decision 7 resolved by explicit
  owner chat instruction. The stack (D-007) and Option A network
  posture (D-014) are implemented as the starter prompt directs, with
  formal ratification invited.
- **Session S-003 log** (`docs/context/SESSION_LOG.md`): Track 0
  validation-spike record — context recovery, environment build-out,
  the harness port (byte-identical 46/46), the Compose prototype,
  ADR-0001, toolchain findings (AGP 9 built-in Kotlin, compileSdk 37.2).

### Changed

- `PROJECT_STATE.md`, `HANDOFF.md`: S-003 snapshot — the development
  repository now exists and carries the implementation; the planning
  repository remains the permanent project memory.
- `docs/context/PENDING_DECISIONS.md`: item 7 resolved; items 2 and 3
  note the owner-directed implementation posture.

## [0.2.0] — 2026-12-17 (Phase 0.1: critical audit & implementation readiness)

### Added

- **Independent verification harness** (`scripts/verification/`): a
  self-contained double-entry reference model, the E1–E33 worked-example
  suite, P01–P12 property/invariant tests over seeded random journals,
  and the business-economics arithmetic — deterministic, 46/46 green,
  reproducible with `python3 scripts/verification/run_all.py`.
- **Audit set** (`docs/audits/`): the Phase 0.1 findings register (30
  findings — 4 Critical, 9 High, 14 Medium, 3 Low; 27 resolved, 3 routed
  to the owner), accounting/data-model verification evidence, the
  security and network review, the independent adversarial review (6
  further findings, all resolved), the implementation-readiness report
  (scored 9.0/10), the implementation backlog (Tracks 0–4) and the
  fresh-chat implementation starter prompt.
- **Payment and entitlement architecture**
  (`docs/architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`):
  browser checkout + offline-verified Ed25519 licence keys, the
  entitlement state machine, key rotation, clock tolerance,
  refund/revocation policy and the no-secrets guarantee.
- **Screen-level UI specifications** (`docs/design/SCREEN_SPECIFICATIONS.md`):
  the full template for every MVP screen plus the component-to-screen
  matrix and an honest assessment of the 17-screen architecture.
- Research: live re-verification of fomo.family (SRC-019); DPDP phased
  commencement (SRC-020..022); Data Protection Board status (SRC-020);
  GST digital-services rate (SRC-023/024).
- Decisions D-013..D-016 recorded; D-002 amended (verification utilities
  authorised by the Phase 0.1 directive).

### Changed (corrected defects — all harness-proven)

- **E4 credit-card/net-worth error fixed (F-001):** a card purchase
  reduces net worth by its amount; repayment is net-worth neutral.
- **Void/reversal model corrected (F-002):** append-only journal —
  voided entries stay in the journal with their mirror entries ("voided"
  is a derived display state, never a balance filter); postings exist
  only for committed entries; an entry is reversible exactly once.
- **FX policy unified (F-007/F-008):** weighted-average-cost carrying
  with explicit realised gains/losses; net worth at book value; the
  market view disclosed, never journalled; E12's numbers corrected.
- **Worked examples extended from 15 to 33** (E16–E33: partial/multiple
  refunds, refund after repayment, cashback, fees/interest, loans/EMI,
  cross-currency conversions both ways, JPY exponent, FX refunds,
  reconciliation both ways, negative balances, account closing, date
  corrections across periods, rounding residuals).
- **Database schema v0.2:** `txn_events`, `recurring_instance` run-book,
  `settings` base-currency, local-date semantics with separate UTC
  timestamps, `payload_json` shells, unique-reversal constraint, rate
  PKs, closable accounts, FTS fix — plus the feature-to-schema
  traceability matrix.
- **Network architecture decided (F-009/F-010, D-014):** Option A — the
  app declares no INTERNET permission; payments in the browser;
  share-sheet cloud backup; browser update hand-off; crash reporting
  dropped; permission and egress matrices documented.
- **Security/backup depth (F-013/F-025):** key classes, nonce
  discipline, Argon2id calibration on named low-end hardware, the full
  RICHY-BACKUP v1 container format and its test gates.
- **Product consistency (F-011/F-016):** loans P1 with owner-override
  path; MVP accounts INR (engine multi-currency-ready); P0 traceability
  matrix; MVP gates reference the 33-example suite.
- **Stack finalised (F-019):** SQLDelight justified, minSdk 26, testing
  frameworks, CI, reproducibility.
- **Legal re-verified (F-020):** phased DPDP commencement — Rule 4
  (Consent Managers) in force since 13 Nov 2026, main operating duties
  mid-May 2027; confirmed/good-practice/assumption/professional
  separation.
- Exact payment-fee arithmetic in the business documents (₹487.22 net on
  ₹499; ₹975.42 net on ₹999; 2.36% effective).

### Fixed

- Idempotency-key semantics (E14): keys identify creation attempts, not
  payloads — deliberate duplicates remain possible (IR-1).
- Pending/draft shells now carry `payload_json` (IR-2).
- Single-book scope stated explicitly (IR-3).
- Journey J7 rewritten to the browser-licence flow (IR-4).
- Success-metrics crash-reporting target re-scoped; update mechanism and
  release-engineering wording aligned with Option A (F-021/F-030).

### Notes

- The 0.2.0 commits were pushed and remote-verified after the owner
  supplied a reauthorised credential in chat (used once as a one-time
  push credential, never stored; to be revoked/rotated because of the
  plaintext exposure). See `HANDOFF.md` § 7 and `PROJECT_STATE.md`'s
  push status.

## [0.1.0] — 2026-12-17

### Added

- Public repository `richy-rich-ledger` created, configured and verified;
  secret scanning, push protection and private vulnerability reporting
  enabled; topics and labels configured.
- Project foundation: `README.md`, `MASTER_CONTEXT.md`, `PROJECT_STATE.md`,
  `HANDOFF.md`, `DECISIONS.md`, `CONTRIBUTING.md`, `SECURITY.md`,
  `CHANGELOG.md`, `LICENSE_DECISION.md`.
- Context-preservation system under `docs/context/`: session log, context
  recovery protocol, current priorities, pending decisions, next-chat
  instructions, chat starter prompt.
- Research register under `docs/research/`: research index, source register
  (17 sources, all accessed 2026-12-17), open questions.
- GitHub infrastructure: issue templates (bug, feature), issue-template
  config, pull-request template, declarative label registry, and a
  `docs-integrity` CI workflow with `scripts/check_docs.py`.
- Product specification: vision, functional and non-functional
  requirements, target audience, personas, user journeys, competitor
  analysis (India, sourced), feature catalogue, MVP scope with release
  gates, 13-phase roadmap with a Mermaid dependency graph, and success
  metrics with clearly labelled hypotheses.
- Feature specifications: 16 documents under `docs/features/` covering
  dashboard, accounts, transactions, ledger, categories and tags,
  transfers, recurring entries, analytics, budgeting, reports and exports,
  multi-currency, net worth, savings goals, search and filters, security
  and privacy, and settings.
- UI/UX research and design direction: reference audit of Pump.fun and the
  FOMO app (public surfaces only, honesty log for the inaccessible ones),
  design philosophy, proposed visual identity tokens, design system plan,
  information architecture with sitemap, navigation specification
  (4 tabs + central add), interaction specification, accessibility
  commitments and animation guidelines.
- Technical architecture: system architecture (layered, journal-first),
  framework comparison across 14 criteria with a Kotlin + Jetpack Compose
  recommendation (proposed, pending approval), data architecture, SQLite
  database schema, application structure, internal API contracts, and the
  offline-first, backup/restoration, synchronisation-assessment and
  security-architecture plans.
- Accounting engine specification: double-entry core, integer minor units,
  invariants INV-1..INV-8, validation rules, editing/voiding policies, and
  all 15 mandatory worked examples (income, expense, transfer, credit-card
  purchase and repayment, refund, split, opening balance, reversal, edit,
  void, multi-currency with FX residuals, invalid-entry rejection,
  duplicate prevention, interrupted-write atomicity) — each mechanically
  verified by simulation during documentation.
- Engineering delivery plan: development prerequisites and device matrix,
  exact implementation sequence with verification gates, coding standards
  (no floats for money; journal immutability), complete testing strategy
  with release gates, 13 measurable performance budgets, release
  engineering pipeline, direct-APK distribution plan (sideloading
  guidance, signing, checksums, update mechanism, rollback), and a
  troubleshooting playbook.
- Business and legal planning: freemium business model with guarantees,
  monetisation and payment processing (Razorpay 2% + GST research),
  pricing strategy against the sourced competitor landscape, go-to-market
  channels, phased launch plan, customer acquisition funnel, support
  strategy, and India legal/compliance research (DPDP Act 2023 and
  DPDP Rules 2025, notified 14 Nov 2025, enforcement 14 May 2027).
- Stage F audit: final audit report (`docs/context/FINAL_AUDIT.md`)
  verifying the directive's quality checklist against actual contents;
  full-history secret scan; GitHub API verification of every commit's
  authorship; final state, handoff, session log and priorities updated.
