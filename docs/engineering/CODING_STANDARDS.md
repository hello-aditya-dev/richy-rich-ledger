# CODING_STANDARDS.md

> Standards for the future codebase. Decided now so the first commit of
> implementation already complies. Stack per D-007 (Kotlin; adjust style
> tooling if the owner chooses Flutter).

## Absolute rules

1. **No floating-point for money, ever.** Authoritative amounts are
   Int64 minor units (`../architecture/ACCOUNTING_ENGINE.md` § 3). A
   `Float`/`Double` touching an amount field fails review by rule.
2. **The journal is immutable.** No code path updates or deletes posted
   entries or postings; corrections go through void/repost.
3. **Balances are derived.** No stored balance columns; caches are
   optimisations with explicit invalidation.
4. **`core:domain` stays pure** — no Android imports; JVM-only tests.
5. **All user strings externalised** (i18n from day one, NFR-09).

## Kotlin style

- Official Kotlin style guide via ktlint; detekt with a committed,
  documented rule set; CI fails on violations.
- Immutability by default (`val`, immutable collections); state holders
  expose immutable UI state only.
- Coroutines + Flow for async; no GlobalScope; structured concurrency.
- Errors: typed sealed hierarchies, not exceptions for control flow, not
  string codes.
- Naming: domain vocabulary (`Posting`, `JournalEntry`, `VoidReason`) —
  the code reads like the spec.

## Testing discipline

| Level | What | Runs |
| --- | --- | --- |
| Unit (domain) | Worked examples, invariants, property tests | Every commit, milliseconds |
| Unit (repos) | Schema, migrations, queries against in-memory/temp DB | Every commit |
| UI | Compose component + screen tests (states, semantics) | Every commit |
| E2E | Flows J1–J6 on device/emulator | Nightly + pre-release |
| Performance | Macrobenchmark budgets | Pre-release |
| Security/integrity | Bypass, tamper, round-trip | Pre-release |

Full matrix: `TESTING_STRATEGY.md`. A feature is complete only when its
acceptance criteria (per-feature docs) pass — a screen appearing to work
is not evidence the accounting works.

## Commits and reviews

- Conventional commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`).
- Small, reviewable diffs; one logical change per commit.
- Every commit authored with the owner's identity (D-003) — agents must
  not override the repository's git config.
- No secrets anywhere, ever — secret scanning with push protection is
  already enabled on the planning repository and will be on the
  development repository.

## Dependencies

- Minimal count; every dependency justified in review; lockfile committed;
  automated update PRs with CI (no silent major bumps); hash-pinning for
  anything security-sensitive (supply-chain rule,
  `../architecture/SECURITY_ARCHITECTURE.md` § 6).
