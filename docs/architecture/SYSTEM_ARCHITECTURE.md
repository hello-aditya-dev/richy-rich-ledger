# SYSTEM_ARCHITECTURE.md

> The overall architecture of the Richy Rich Android application. Design
> level only — no implementation in this phase. Underpins the recommended
> stack (Kotlin + Jetpack Compose, D-007, pending owner approval) but the
> layering is framework-agnostic.

## 1. Architectural drivers

1. **Accounting correctness above everything** — the journal is the single
   source of truth; every balance is derived; invariants enforced at write
   time (`ACCOUNTING_ENGINE.md`).
2. **Offline-first** — no core feature depends on the network
   (`OFFLINE_FIRST_ARCHITECTURE.md`).
3. **Privacy** — data lives on-device; no account, no default telemetry.
4. **Everyday speed** — entry in ≤ 3 taps, ≤ 10 s; 60 fps lists
   (`../engineering/PERFORMANCE_REQUIREMENTS.md`).
5. **Testability** — the accounting core is a pure-Kotlin module testable
   on the JVM in milliseconds, with no Android dependencies.

## 2. Layered architecture

```mermaid
flowchart TD
    UI[UI layer - Jetpack Compose<br/>screens + design system components]
    PRES[Presentation logic<br/>view models - state holders - one-way data flow]
    DOMAIN[Domain layer - pure Kotlin<br/>accounting engine - entry lifecycle<br/>recurring rules - validation - reports]
    DATA[Data layer<br/>SQLite via SQLDelight - repositories<br/>backup service - file exports]
    PLAT[Platform - Android<br/>Keystore - biometrics - scheduler<br/>share sheet - file picker]

    UI --> PRES --> DOMAIN
    PRES --> DATA
    DATA --> DOMAIN
    DOMAIN --> DATA
    PLAT --> DATA
    PLAT --> UI
```

Rules:

- **Dependencies point inward.** UI knows the domain, never the database;
  the domain knows neither.
- **One-way data flow:** state down, events up; every screen state is a
  single immutable value restored on process death.
- **The domain layer owns the rules.** Validation, invariants, void/reversal
  semantics and recurring materialisation live in pure Kotlin, exercised by
  the fastest possible tests (`../engineering/TESTING_STRATEGY.md`).

## 3. Key modules (see APPLICATION_STRUCTURE.md)

| Module | Responsibility |
| --- | --- |
| `core:accounting` | Journal, postings, validation, invariants, worked-example suite |
| `core:database` | SQLDelight schema, migrations, queries, repositories |
| `core:designsystem` | Tokens + components from the design system plan |
| `feature:*` | Screens grouped by product area (ledger, entry, accounts, …) |
| `core:backup` | Encrypted backup/restore, integrity verification |
| `app` | Navigation shell, DI wiring, build variants |

## 4. Data flow: recording an entry

1. Entry sheet emits an `EntryDraft` event to the view model.
2. View model calls the domain `PostEntryUseCase` with the draft.
3. The domain validates (E13 rules), computes the journal entry, and hands
   the repository an atomic write (header + postings + idempotency key).
4. The repository commits within one database transaction (E15 rule); the
   reactive query stream invalidates and the ledger updates.
5. The UI renders the new state; there is no separate "sync" step to fail.

## 5. Error handling

- **Domain errors are typed** (`ValidationError`, `DuplicateEntryError`,
  `IntegrityError`), never strings or exceptions-as-control-flow.
- **UI maps each typed error to a designed state** — plain language, next
  action, never a dead end (`../design/INTERACTION_SPECIFICATION.md` § 7).
- **Crash-safety:** process death at any point loses at most the draft
  (drafts are persisted); the journal is never partial (E15).

## 6. Logging and diagnostics

- No logs leave the device. Local, ring-buffered diagnostics aid
  user-initiated bug reports (share-sheet export; the export previews its
  contents — no amounts by default).
- **Crash reporting is not in the MVP**: the app declares no INTERNET
  permission (Option A, `OFFLINE_FIRST_ARCHITECTURE.md`), so no silent
  upload path exists. Users can attach a diagnostics export to a support
  issue manually. Crash reporting may be revisited only under an Option B
  decision.
- **Performance monitoring is local:** frame metrics and query timings are
  visible to developers via debug builds only, never shipped silently.

## 7. Future extension points

- Cloud synchronisation (post-MVP, separate assessment —
  `SYNCHRONISATION_PLAN.md`) attaches behind the repository layer; nothing
  above it changes.
- Statement import (P1) enters through the domain validation pipeline —
  imported rows face the same rules as typed entries.

## Related

`DATA_ARCHITECTURE.md` (data principles), `APPLICATION_STRUCTURE.md`
(modules), `../engineering/IMPLEMENTATION_SEQUENCE.md` (build order).
