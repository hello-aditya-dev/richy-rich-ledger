# TESTING_STRATEGY.md

> The complete QA strategy per the owner directive § 14. Philosophy: a
> screen appearing to work is not proof the accounting works; acceptance
> criteria, not vibes, define "done".

## 1. The pyramid and the gate

```mermaid
flowchart TD
    E2E[E2E + journeys J1-J6] --> UI[UI tests - screens and components]
    UI --> INT[Integration - repos, DB, backup]
    INT --> UNIT[Unit - domain engine + worked examples]
```

- **Unit (fastest, most):** the accounting engine, validation, lifecycle,
  recurring materialisation, FX residual policy — pure JVM.
- **Integration:** schema/migrations, repositories, atomicity (E15),
  idempotency (E14), backup/restore round-trips.
- **UI:** component states (resting/pressed/error/empty/dark), TalkBack
  semantics, 60 fps ledger scrolling.
- **E2E:** the six user journeys on device.

## 2. Mandatory suites

| Suite | Content | Gate |
| --- | --- | --- |
| **Worked examples** | E1–E15 as named tests (`../architecture/ACCOUNTING_ENGINE.md` § 9) | 100% pass, every build |
| **Invariants** | Property tests: INV-1..INV-8 over random journals | Every build |
| **Backup/restore** | Round-trip identity; wrong passphrase; corrupted file; kill mid-restore | Every build |
| **Migrations** | Every prior schema version → current, with fixtures | Every build |
| **Offline** | Airplane-mode full product script on fresh install | Every release |
| **Device matrix** | Low/mid/high/tablet: install, update, performance budgets | Every release |
| **Accessibility** | Contrast audit, TalkBack flows, 1.3× type, colour-blind sim | Every release |
| **Security** | Lock bypass, tamper (DB/attachments), permission audit | Every release |
| **Performance** | Cold start ≤ 2 s; search ≤ 100 ms; 60 fps scroll; export ≤ 5 s/10k | Every release |

## 3. Feature acceptance

Every feature document in `../features/` ends with acceptance criteria;
each maps to at least one automated test and appears in the release
checklist. **A feature may not be marked complete until its criteria pass**
(release gates, `../product/MVP_SCOPE.md` § gates).

## 4. Exploratory and usability testing

- **5-user task tests** at each phase exit (entry speed, onboarding
  completion, ledger comprehension — "can a non-accountant read it?").
- **Regression battery:** the 30 most-used flows scripted for re-runs after
  any change to the engine.

## 5. Bug policy

- Reproduce → minimal test → fix → test stays forever (the suite grows).
- Accounting defects are severity-critical: no release ships with an open
  correctness issue, period.
- Crash reports (opt-in only) feed the crash-free ≥ 99.5% target
  (`../product/SUCCESS_METRICS.md`).

## 6. Release gates (order matters)

1. Worked examples + invariants green.
2. Full unit/integration/UI suites green.
3. Performance budgets met on low-end reference device.
4. Offline, device-matrix, accessibility and security passes green.
5. Round-trip export→import and backup→restore verified.
6. Update install over previous version verified on all matrix classes.
7. Release notes and checksums published (`RELEASE_ENGINEERING.md`).
