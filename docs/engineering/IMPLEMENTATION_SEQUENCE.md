# IMPLEMENTATION_SEQUENCE.md

> The exact, ordered build sequence from an empty development environment
> to MVP — the bridge from `../product/PRODUCT_ROADMAP.md` (phases) to daily
> work. Every task has a verification criterion; a task is done only when
> its verification passes. Accounting and database work is strictly
> sequential; nothing downstream starts before the engine is green.

## Track 1 — Accounting engine and database (Phases 3–4, sequential)

| # | Task | Verification |
| --- | --- | --- |
| 1 | `Money` type: minor units + per-currency exponent; formatting | Unit tests incl. JPY=0, BHD=3, overflow guards |
| 2 | Journal model: entries, postings, links | Property tests: INV-1/2/3 on random journals |
| 3 | Validation gate (E13 rules) | Unit tests: every invalid shape rejected with typed errors |
| 4 | Void/reversal/refund mechanics (E6, E9–E11) | Worked examples as tests |
| 5 | Multi-currency posting + FX residual policy (E12) | Worked example + property: residuals balance |
| 6 | SQLite schema + migrations (SQLDelight) | Migration tests from every prior version |
| 7 | Repository: atomic writes, idempotency (E14/E15) | Crash-injection tests; kill-mid-write leaves journal unchanged |
| 8 | Derived queries: balances, running balances, net worth | Query tests equal domain-computed values |

**Gate:** all 15 worked examples pass as a named test suite; property tests
green. Nothing in Track 2 may begin before this gate.

## Track 2 — Application infrastructure (Phase 4)

| # | Task | Verification |
| --- | --- | --- |
| 9 | App shell: navigation, theming from tokens, DI wiring | Navigation smoke test; light/dark render |
| 10 | App lock + Keystore setup (P0 security) | Lock bypass attempt test |
| 11 | Backup/restore service + integrity check | Round-trip gate; wrong-passphrase; corrupted-file tests |
| 12 | Settings surfaces | Persistence across restart |

## Track 3 — Features (Phases 5–6)

| # | Task | Verification |
| --- | --- | --- |
| 13 | Accounts hub: create, opening balances, archive | E2E: onboarding journey J1 completes |
| 14 | Entry sheet: income/expense/transfer + keypad | Time-to-entry task test ≤ 3 taps (NFR-02) |
| 15 | Splits, edit (void+repost), void with reason | E2E mirrors worked examples E7/E10/E11 |
| 16 | Payees, categories, tags + suggestions | Merge/rename history tests |
| 17 | Recurring rules + pending confirmations | Month-edge materialisation tests |
| 18 | Ledger views + running balances + filters | 60 fps scroll with 10k rows; property: balances match engine |
| 19 | Global search (FTS) | ≤ 100 ms first results (NFR-03) |
| 20 | Dashboard (balances, net worth, month summary) | Snapshot equals ledger-derived values |
| 21 | CSV export + share | Export→import round-trip gate |

## Track 4 — Hardening and release (Phases 8–10)

| # | Task | Verification |
| --- | --- | --- |
| 22 | Security pass (threat-model tests) | `../architecture/SECURITY_ARCHITECTURE.md` § 8 suite |
| 23 | Performance pass on device matrix | All NFR budgets met on low-end reference |
| 24 | Full QA matrix | Release gates 1–8 (`../product/MVP_SCOPE.md`) |
| 25 | Signing + checksums + beta channel | `RELEASE_ENGINEERING.md` checklist |
| 26 | Update test: install over previous version | Data intact; versionCode monotonic |

## Ordering rationale

- Money and journal correctness first (Track 1) — every other surface is a
  lens over them.
- Security primitives early (Track 2) so features never bolt locks on late.
- Ledger before dashboard (18 before 20) — the dashboard is derived views.
- No parallelism inside Tracks 1–3 for a single developer; Track 4 items
  22–23 may interleave.
