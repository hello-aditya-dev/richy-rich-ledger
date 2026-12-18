# APPLICATION_STRUCTURE.md

> How the codebase is organised once implementation begins (Phase 3+),
> for the recommended stack (D-007: Kotlin + Compose). Planning only.

## Module graph (Gradle, convention plugins)

```text
app                     → navigation shell, DI wiring, build variants
core:designsystem       → tokens + components (from DESIGN_SYSTEM_PLAN.md)
core:domain             → PURE KOTLIN: accounting engine, lifecycle, rules
core:database           → SQLDelight schema/queries + repositories impl
core:backup             → encrypted backup/restore + integrity
core:common             → time, money formatting, locale helpers
feature:ledger          → ledger screens, filters, running balances UI
feature:entry           → entry sheet, keypad, splits, suggestions
feature:accounts        → accounts hub/detail, opening balances
feature:insights        → analytics, budgets, goals (Pro surfaces)
feature:settings        → settings, backup UI, integrity check UI
feature:search          → global search
```

Rules:

- `core:domain` has **zero Android dependencies** — it compiles and tests
  on the JVM alone; this is where the accounting correctness lives.
- Features depend on `core:domain` interfaces and `core:designsystem`
  components; features never depend on each other.
- `app` is the only module that knows everything (wiring).

## Package structure (inside a feature)

```text
feature/ledger/
  LedgerScreen.kt         // Compose screen, stateless
  LedgerViewModel.kt      // StateFlow<LedgerUiState>, one-way data flow
  LedgerUiState.kt        // immutable UI state incl. filter state
  ledgerActions.kt        // user intents (typed events)
```

- Screens are stateless and preview-able; view models own state and survive
  configuration changes; process death restores state from saved handles +
  the database.

## Domain module contents (the heart)

```text
core/domain/
  model/        Account, TxnDraft, JournalEntry, Posting, Money, Currency
  engine/       posting rules, validation (E13), invariants
  lifecycle/    pending → posted → voided; recurring materialisation
  reports/      balances, net worth, period summaries (pure functions)
```

Every function here is pure and unit-tested; the worked examples
(`ACCOUNTING_ENGINE.md` § worked examples) are the acceptance suite.

## Dependency injection

- Hilt at the `app` level only; features receive interfaces via
  constructors (testable with fakes).
- The domain module uses constructor injection with no framework.

## Build variants

- `debug` (extra logging, test data), `release` (minified, signed —
  signing configured via CI secrets, never committed).
- A `benchmark` variant for the performance suite
  (`../engineering/PERFORMANCE_REQUIREMENTS.md`).

## Code ownership between modules

| Rule lives in | Example |
| --- | --- |
| `core:domain` | "sum of debits must equal sum of credits" (E1–E33) |
| `core:database` | transaction atomicity, migrations |
| `core:designsystem` | tokens, 48 dp targets, contrast |
| features | navigation-internal flows, UI state |

A rule is never duplicated; if two modules need it, it moves down a level.
