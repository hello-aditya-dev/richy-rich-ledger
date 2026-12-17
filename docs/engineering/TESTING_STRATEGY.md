# TESTING_STRATEGY.md

> The complete QA strategy per the owner directive § 14. Philosophy: a
> screen appearing to work is not proof the accounting works; acceptance
> criteria, not vibes, define "done". Phase 0.1: the accounting
> specification is now **reproducibly verified in this repository** —
> that command is part of every release checklist below.

## 0. The reproducible specification check (run first, always)

```sh
python3 scripts/verification/run_all.py
```

Deterministic (fixed seed), stdlib-only, exits non-zero on failure. It
must print `ALL CHECKS PASSED` (46 checks: E1–E33 worked examples +
global invariants + P01–P12 property tests) before any commit that
touches accounting or data-model documents, and before any release.
Evidence and scope: `../audits/ACCOUNTING_VERIFICATION.md`. The ported
`core:domain` unit suite (implementation phase) must reproduce these
exact results — same example names, same outcomes — before any UI work
begins (`IMPLEMENTATION_SEQUENCE.md` Track 1 gate).

## 1. The pyramid and the gate

```mermaid
flowchart TD
    E2E[E2E + journeys J1-J6] --> UI[UI tests - screens and components]
    UI --> INT[Integration - repos, DB, backup]
    INT --> UNIT[Unit - domain engine + worked examples]
```

- **Unit (fastest, most):** the accounting engine, validation, lifecycle,
  recurring materialisation, FX average-cost policy — pure JVM. Source of
  truth for expected results: the verification harness output.
- **Integration:** schema/migrations, repositories, atomicity (E15),
  idempotency (E14), recurring exactly-once materialisation (P10
  semantics against real SQLite), backup/restore round-trips, crash
  injection (kill mid-write, kill mid-restore — journal must remain
  byte-identical).
- **UI:** component states (resting/pressed/error/empty/dark), TalkBack
  semantics, 60 fps ledger scrolling.
- **E2E:** the six user journeys on device.

## 2. Mandatory suites

| Suite | Content | Gate |
| --- | --- | --- |
| **Specification harness** | `python3 scripts/verification/run_all.py` — E1–E33 + P01–P12 | 100% pass, every build and every doc change |
| **Worked examples (ported)** | E1–E33 as named `core:domain` tests reproducing the harness output | 100% pass, every build |
| **Invariants** | Property tests: INV-1..INV-9 over random journals | Every build |
| **Backup/restore** | Round-trip identity; wrong passphrase; corrupted file (bit-flip); kill mid-restore | Every build |
| **Migrations** | Every prior schema version → current, with fixtures | Every build |
| **Offline + permission audit** | Airplane-mode full product script on fresh install; manifest diff against the permission matrix; egress audit (no socket ever opened) | Every release |
| **Device matrix** | Low/mid/high/tablet (named classes): install, update, performance budgets | Every release |
| **Accessibility** | Contrast audit, TalkBack flows, 1.3× type, colour-blind sim | Every release |
| **Security** | Lock bypass, tamper (DB/attachments/backups), licence forgery, GCM nonce discipline | Every release |
| **Performance** | Cold start ≤ 2 s; search ≤ 100 ms; 60 fps scroll; export ≤ 5 s/10k — on the named low-end reference class | Every release |

## 3. Feature acceptance

Every feature document in `../features/` ends with acceptance criteria;
each maps to at least one automated test and appears in the release
checklist. **A feature may not be marked complete until its criteria pass**
(release gates, `../product/MVP_SCOPE.md` § gates). The P0 requirement →
test mapping is the traceability matrix in `../product/MVP_SCOPE.md`.

## 4. Exploratory and usability testing

- **5-user task tests** at each phase exit (entry speed, onboarding
  completion, ledger comprehension — "can a non-accountant read it?").
- **Regression battery:** the 30 most-used flows scripted for re-runs after
  any change to the engine.

## 5. Bug policy

- Reproduce → minimal test → fix → test stays forever (the suite grows).
- Accounting defects are severity-critical: no release ships with an open
  correctness issue, period.
- Crash-free ≥ 99.5% remains a target only if/when crash reporting is ever
  added (it is not in the MVP under Option A —
  `../architecture/OFFLINE_FIRST_ARCHITECTURE.md`); support diagnostics
  exports and beta feedback stand in.

## 6. Release gates (order matters)

1. Specification harness green (`scripts/verification/run_all.py`).
2. Worked examples + invariants + full unit/integration/UI suites green.
3. Performance budgets met on the named low-end reference device.
4. Offline, permission-audit, device-matrix, accessibility and security
   passes green.
5. Round-trip export→import and backup→restore verified.
6. Update install over previous version verified on all matrix classes.
7. Release notes and checksums published (`RELEASE_ENGINEERING.md`).
