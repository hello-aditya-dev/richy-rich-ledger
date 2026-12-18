# PROJECT_STATE.md

> Authoritative snapshot of the current project state. Updated after every
> checkpoint (see `docs/context/CONTEXT_RECOVERY.md`). If this file
> conflicts with reality, **reality wins** — verify against the repository
> and fix this file.

- **Snapshot date:** 2026-12-18 (session S-010 start — both repos
  re-recovered and remote-verified at the S-009 close SHAs: app `affbb4f`
  CI run 50300018106 all three jobs success; ledger `e691285` docs
  integrity run 50301514318 success; no newer commits on either remote.
  This session first reconciles this file and `HANDOFF.md` with the
  S-009 reality recorded in `docs/context/SESSION_LOG.md`, then continues
  implementation: FTS5 search population, first-run onboarding with PIN/
  biometric setup, category/tag/payee journeys, UX/accessibility QA.)
- **Planning repository:** https://github.com/hello-aditya-dev/richy-rich-ledger
  (public, branch `main`)
- **Development repository:** https://github.com/hello-aditya-dev/richy-rich-app
  (public, branch `main`) — holds all application code, tests, CI and ADRs
- **Overall phase:** Phase 1 implementation. **Track 0** complete except
  two hardware-only measurements; **Track 1 complete** (Gate 1 passed);
  **Tracks 2.1–2.7 complete**: app shell (2.1), app lock engine (2.2),
  encryption spike (2.3), RICHY-BACKUP v1 + integrity self-check (2.4),
  settings + base currency (2.5), no-network hardening (2.6), and **live-DB
  at-rest encryption (2.7): SQLCipher 4.22.0 page-level encryption landed
  S-008 (`ab1528e`, ADR-0003 Rev.1 demoted Candidate B) with the S-009
  audit fixes to the legacy-plaintext migration and wrong-key test
  (`68a9b57`)**. On-device execution of the instrumented security suite
  remains OPEN (hardware gate — see "Known problems" 2).
- **S-009 P0 surfaces shipped** (all pushed, CI-verified): BookService
  posting paths (opening balances → Equity, income/expense/transfer, void
  as linked reversal, deterministic idempotency), AmountParser, CSV export,
  dashboard/ledger/accounts/entry-sheet/first-account-setup screens, splits
  (exact-sum enforcement + UI), transaction detail + void-with-reason,
  recurring rules (confirm-before-post, pause/resume, per-occurrence
  idempotency), per-account history, search UI over the LIKE query path.
  Suite at close: 219 unit tests / 0 failures; ktlint + detekt clean;
  Android lintDebug clean; unsigned release APK 10,973,747 bytes
  SHA-256 `c4d89c24a5585ccbeba2dbf62485fc0e8c53ee0b578489f690b7944853558a94`.

## Verified facts (S-010 start)

- Remote HEADs at session start equalled the S-009 baseline exactly (app
  `affbb4f`, ledger `e691285`; clone + `git ls-remote` match); trees clean.
- App CI run 50300018106 on `affbb4f`: Build+unit tests, No-network
  posture, ktlint+detekt — **all success**. Planning docs-integrity run
  50301514318 on `e691285`: **success**.
- The full local baseline (build + tests + ktlint + detekt + lintDebug)
  is re-run before any change this session; results recorded in the
  S-010 session log entry.
- Database security state (verified against source, not summaries):
  SQLCipher 4.22.0 page-level encryption is wired through SQLDelight via
  `SupportOpenHelperFactory` (`di/DatabaseModule.kt`); keys are unique
  256-bit CSPRNG per book, wrapped by an Android Keystore key
  (StrongBox where available) in `app/security/DatabaseKeyManager.kt`;
  the backup passphrase key stays separate and portable. Instrumented
  tests exist for ciphertext/canary/wrapped-key/round-trip/wrong-key;
  **none have run on a real device yet** — that gate stays OPEN.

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
   identity (PENDING-1); formal ratification of D-007/D-014; resolve
   D-REFUND-1 and D-CSVIMPORT-1; provide the release signing key through
   a secure channel when ready.
2. **Hardware-only gates OPEN** (cannot be closed from a JVM sandbox):
   instrumented SQLCipher/lock/SAF-backup suites on a real device; P-06
   10k-row scroll and P-01 cold-start measurements (methodology in
   dev-repo ADR-0001); airplane-mode install journey.
3. **FTS5 not yet populated:** the `search_index` FTS5 virtual table
   exists in the schema but the repository never inserts into it —
   search currently uses a LIKE query path. S-010 Sprint 1 implements
   population/update/delete/rebuild with tests.
4. **Onboarding incomplete:** first-run base-currency and first-account
   gates exist, but there is no welcome flow, no user-facing PIN setup,
   and no biometric enrollment surface. S-010 Sprint 2 wires these to
   the existing Track 2.2 lock engine.
5. **Category/tag/payee management UI missing:** schema and payee table
   exist; no CRUD/assignment journeys. S-010 Sprint 3.
6. **Design-system tokens remain PROPOSALS** until the owner reviews the
   visual direction (per the design plan) — implementation proceeds with
   the tokens marked as such.
7. **No Compose screenshot/golden suite; no TalkBack test suite** (S-010
   Sprint 5/6 scope).

## Exact next actions

1. **S-010 Sprint 1 — THE EXACT NEXT TASK:** FTS5 population strategy
   for `search_index` (atomic journal-linked insert/update/delete/rebuild)
   + repository tests incl. restore/rebuild parity and edge cases.
2. **S-010 Sprint 2:** first-run onboarding (welcome, base currency,
   first account via BookService, PIN setup wired to
   `PinVerifierStore`/`LockGateViewModel`, biometric enrollment states,
   process-death-safe, truthfully-worded security education).
3. **S-010 Sprint 3:** category/tag/payee P0 management journeys wired
   to real data.
4. Then: screen-by-screen UX/accessibility polish, automated QA suites,
   release-prep audit; keep CI green on every push; keep the E1–E33
   suite green on every commit; update this repository's state files at
   every milestone.
