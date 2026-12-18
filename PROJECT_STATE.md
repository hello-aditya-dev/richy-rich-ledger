# PROJECT_STATE.md

> Authoritative snapshot of the current project state. Updated after every
> checkpoint (see `docs/context/CONTEXT_RECOVERY.md`). If this file
> conflicts with reality, **reality wins** — verify against the repository
> and fix this file.

- **Snapshot date:** 2026-12-18 (session S-013 start — both repos
  remote-verified at the S-012 close SHAs: app `1c1cac8` CI run
  50348111463 all three jobs success (the `7d4a8d6` onboarding commit
  failed two lint findings, repaired in `1c1cac8` — that is the final
  green commit); ledger `3c39dc8` docs-integrity run 50349861664
  success. S-012 delivered the guided onboarding/security-setup
  vertical slice with 237 tests / 0 failures. This session implements
  the S-012 Sprint 2 scope: categories/subcategories, tags, minimum
  payee capture — as complete vertical slices.)
- **Planning repository:** https://github.com/hello-aditya-dev/richy-rich-ledger
  (public, branch `main`)
- **Development repository:** https://github.com/hello-aditya-dev/richy-rich-app
  (public, branch `main`) — holds all application code, tests, CI and ADRs
- **Overall phase:** Phase 1 implementation. **Track 0** complete except
  two hardware-only measurements; **Track 1 complete** (Gate 1 passed);
  **Tracks 2.1–2.7 complete** (incl. SQLCipher 4.22.0 at-rest encryption
  with S-009 audit fixes; on-device execution of the instrumented
  security suite remains OPEN — hardware gate).
- **S-009 P0 surfaces shipped** (CI-verified): BookService posting
  paths, AmountParser, CSV export, dashboard/ledger/accounts/entry-sheet
  screens, splits, transaction detail + void, recurring rules,
  per-account history. **S-010 shipped FTS5 search population** (atomic
  journal-linked insert, sanitized MATCH, contentless-FTS5 semantics;
  CI initially failed on three `core:backup` test call sites — repaired
  in S-011 `afcb3b6`, all-jobs success). **S-011 shipped FTS5 upgrade
  backfill** (`ensureSearchIndexBackfilled` at open, divergence self-heal),
  lifecycle suite, `Fts5AvailabilityInstrumentedTest` (compiles; device
  run OPEN), 10k JVM benchmark (~13 ms first-100, ~97–114 ms rebuild —
  JVM numbers, not device claims). **S-012 shipped the guided onboarding
  journey** (`7d4a8d6`): persisted step cursor (process-death-safe),
  welcome→currency→appearance→first-account→PIN→biometric→auto-lock→
  dashboard, real PinVerifierStore/LockGateViewModel wiring through a
  `PinStore` interface seam, 10 VM tests. Suite now 237 unit tests /
  0 failures; ktlint + detekt clean.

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
3. **Category/tag/payee management UI missing (S-012 Sprint 2 next):**
   schema and payee table exist; category seeding exists from the
   first-account path; no CRUD/assignment/filter journeys yet.
4. **Onboarding landed S-012 but unverified on device:** the guided
   journey + PIN/biometric/auto-lock steps are implemented with VM tests
   (237/0) — Compose UI tests, TalkBack checks and device execution
   remain open (sandbox has no emulator).
5. **Design-system tokens remain PROPOSALS** until the owner reviews the
   visual direction (per the design plan) — implementation proceeds with
   the tokens marked as such.
6. **No Compose screenshot/golden suite; no TalkBack test suite** (S-012
   Sprint 3/4 scope; capture path absent in this sandbox — see
   `docs/qa/VLM_VISUAL_QA_S011.md`).

## Exact next actions

1. **S-012 Sprint 1 (landed `7d4a8d6`):** guided onboarding — DONE;
   verify CI on the push, then Compose UI tests for each step remain
   follow-up when a UI-test environment is available.
2. **S-012 Sprint 2 — THE EXACT NEXT TASK:** category/tag/payee journeys
   (D-012: categories are accounts; tags many-to-many; payees minimum
   capture only, directory stays P1) wired end-to-end through
   repository/SQLCipher with CRUD + assignment + search/filter tests.
3. **S-012 Sprint 3:** screen-by-screen polish of all touched flows.
4. **S-012 Sprint 4:** VLM screenshot/motion QA when capture hardware
   exists; protocol ready in `docs/qa/VLM_VISUAL_QA_S011.md`.
5. Keep CI green on every push; keep the E1–E33 suite green on every
   commit; update this repository's state files at every milestone.
