# HANDOFF.md

> The handoff from the most recent work session. A completely fresh agent
> must be able to continue immediately from this file. It is updated at
> the end of every session and whenever the next-session state changes.
> Never write vague instructions like "continue developing the project" —
> this file names exact files and tasks.

## Session S-004 — 2026-12-18 — CI repair, Track 1 complete, Gate 1

### 1. Session objective

Execute the owner's continuation directive: recover the live state, repair
the failing CI (SQLDelight migration verification), audit and complete
Track 1, verify Gate 1, then continue into the design system and Track 2
with everything recorded in both repositories.

### 2. Actual accomplishments

- **Baseline recorded** (see SESSION_LOG S-004): both repos at the
  documented SHAs, Python harness 46/46 reproduced, CI run 50149923673
  failure diagnosed (missing schema snapshot for verifyMigrations).
- **CI repaired** (`275ceaf`): added
  `:core:database:generateSchemaSnapshot` (JavaExec over the test
  classpath; writes `<version>.db` from SQLDelight's own generated Schema
  object), committed `core/database/src/main/sqldelight/1.db`,
  `MigrationBaselineTest` (committed catalog == fresh generation;
  version pinned). Verification stayed fully enabled. CI green:
  run `50157413378` (all three jobs).
- **Track 1.2–1.5 audited** (`docs/audits/TRACK_1_ENGINEERING_AUDIT.md`
  in this repository; gap-closers in dev `2779b12`): 8 new named tests —
  wrong-currency rejection, user-category/equity on transfer rejected,
  reserved-FX allowed, refund-of-reversal/refund rejected, empty entry,
  rate validation, reversal-target existence.
- **Track 1.7 atomic repository** (dev `40ecdaf`): `JournalRepository`
  with one transaction per entry (header+postings+event), typed
  `RepositoryError` hierarchy, idempotent replay + duplicate-key
  semantics with the UNIQUE constraint as the cross-connection backstop,
  no update/delete path, insert+rowid pinned inside transactions. 12
  tests on real file-backed SQLite: atomicity, rollback on both failure
  paths, crash-mid-write (connection dropped in an open transaction →
  journal rollback), restart recovery, two-connection duplicate and
  conflicting submissions.
- **Track 1.8 parity** (same commit): accountTotals / netWorthAtBookValue
  / flowTotals / ledger-with-running-positions; 5 property tests compare
  every derived value with the pure domain engine over a 120+ entry
  seeded journal (same-date tie-breaks, transfers, card expenses, void
  mirror pairs, FX entries) — all equal.
- **Gate 1: passed** (all criteria green; the two hardware-only Track 0
  measurements remain explicitly open in dev ADR-0001).

### 3. Engineering findings worth keeping

- SQLDelight 2.4.1 registers no snapshot generator for `verifyMigrations`
  — the committed `generateSchemaSnapshot` task is now the project's
  generator; every schema change ships a `.sqm` + a regenerated
  `<version>.db`.
- File-backed SQLDelight JDBC drivers pool non-transactional statements
  across connections: `last_insert_rowid()` outside a transaction
  returned 0 and produced `account_id=0` postings (SQLite FKs are off by
  default, so nothing failed loudly). Rule: insert+rowid always inside
  `transactionWithResult`. Caught by the parity tests, fixed in the
  repository.
- LEFT-JOIN aggregate queries widen SQLDelight's inferred column types to
  Double — money columns must never be inferred as Double; the
  accountTotals query uses inner joins + a Kotlin merge for zero-activity
  accounts.

### 4. Files created/modified

**Development repository:** `core/database/.../repo/JournalRepository.kt`,
`repo/RepositoryErrors.kt`, `GenerateSchemaSnapshot.kt`,
`MigrationBaselineTest.kt`, `JournalRepositoryTest.kt`,
`DerivedQueryParityTest.kt`, `1.db`, posting.sq (postingsLedger,
accountTotals, postingFlowBetween), domain
`ValidationGateRulesTest.kt`, build files, ADR-0001 addenda.
**Planning repository:** `docs/audits/TRACK_1_ENGINEERING_AUDIT.md`,
this file, `PROJECT_STATE.md`, `SESSION_LOG.md` (S-004),
`docs/context/IMPLEMENTATION_BACKLOG.md` (status evidence),
`CHANGELOG.md`.

### 5. Unfinished tasks (exact next actions)

**DONE since the section above was first written** (S-004 continued):
the UI/UX reference audit is complete
(`docs/research/UI_UX_REFERENCE_AUDIT.md`, `7d8f0f5`) and the design
system's first increment is live (dev `1c387c9`: core:designsystem
tokens + theme + RR components, 4 token tests, app shell themed).

1. **Track 2, task 2.1 — THE EXACT NEXT TASK:** app shell + navigation
   in the dev repo's `app` module: the documented four-tab structure +
   central hero add action, Hilt wiring at the app level only,
   view-model state survival, design tokens applied to the shell
   (bottom bar, FAB, tab transitions inside the ≤350 ms motion
   envelope). Acceptance: navigation smoke test, light/dark render,
   CI green.
2. **Track 2.2+:** app lock (PIN/pattern + BiometricPrompt +
   FLAG_SECURE), encryption-spike ADR + Argon2id calibration,
   RICHY-BACKUP v1 container + round-trip tests, settings +
   base-currency setup (E8), the no-network enforcement is already
   active in CI.
3. **Track 3 P0 journeys** after Track 2 (accounts → entry flow →
   ledger → search → dashboard → recurring → CSV export).

### 6. Owner actions outstanding

Rotate the chat-exposed credential (S-003 token; only the owner can);
confirm the FOMO reference identity (PENDING-1); formal ratification of
D-007/D-014; supply reference-hardware measurements for P-06/P-01 when
available (methodology in dev ADR-0001).

### 7. Last verified commits

**Development repository** (all pushed, remote-verified):
`275ceaf` (CI repair) → `2779b12` (gap-closers) → `40ecdaf` (1.7+1.8,
Gate 1) → `db3df93` (ADR CI confirmation) → `1c387c9` (design system).
CI green on ALL FIVE: runs 50157413378, 50157798620, 50159380762,
50159419313, 50162153079.
**Planning repository:** this session's checkpoint commit (this push).
