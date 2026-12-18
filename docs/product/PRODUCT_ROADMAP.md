# PRODUCT_ROADMAP.md

> Implementation-ready roadmap from an empty development environment to a
> stable, signed, distributable Android APK and beyond. Phases follow the
> owner directive. Effort estimates are rough, single-developer ranges
> (working days) and clearly labelled as estimates; they assume the
> recommended stack (D-007, pending approval). The dependency graph at the
> end shows what can and cannot be parallelised — tightly coupled accounting
> and database work is strictly sequential.

## Phase 0 — Repository and planning infrastructure

- **Objective:** the planning repository as permanent project memory.
- **Status:** complete (session S-001).
- **Deliverables:** this repository, its documentation set and the context
  system.

## Phase 1 — Technology and architecture approval

- **Objective:** owner approves the framework and key architecture decisions.
- **Tasks:** owner reviews `../architecture/TECHNOLOGY_DECISIONS.md` and
  `docs/context/PENDING_DECISIONS.md`; decisions D-004..D-012 resolved to
  approved/rejected; development repository created when Phase 3 begins.
- **Exit criteria:** decision register updated; framework decision recorded.
- **Effort:** owner review; ~0 development days.

## Phase 2 — Design system and interaction specification

- **Objective:** the design language of Richy Rich, validated in mockups.
- **Scope:** tokens (colour, type, spacing), components (transaction rows,
  account cards, keypads, charts), navigation and screen architecture,
  motion and haptics spec, accessibility checks.
- **Deliverables:** high-fidelity static mockups of the MVP screens;
  validated against `../design/DESIGN_SYSTEM_PLAN.md`.
- **Testing:** contrast audits, TalkBack pass-through on mockup flows.
- **Exit criteria:** owner sign-off on visual identity (OQ-08) and the MVP
  screen set.
- **Effort:** 10–20 days. **Can partially overlap Phase 3 foundation work.**

## Phase 3 — Accounting engine and database foundation

- **Objective:** a provably correct double-entry core.
- **Scope:** pure-Kotlin domain module — journal, postings, validation,
  invariants, void/reversal, multi-currency amounts — plus the SQLite schema
  and migrations. No UI.
- **Deliverables:** tested engine library; schema; the worked-example test
  suite passing (see `../architecture/ACCOUNTING_ENGINE.md`).
- **Acceptance:** 100% of the worked-example tests plus property-based
  balance invariants (every generated transaction balances).
- **Risks:** multi-currency rounding policy; scope creep into UI.
- **Effort:** 15–25 days. **Strictly sequential — nothing downstream may
  start before the engine is green.**

## Phase 4 — Core application infrastructure

- **Objective:** the app skeleton the features hang on.
- **Scope:** navigation, theme/token wiring, DI, local database layer and
  migrations, backup/restore service, app lock, settings, crash-free
  release pipeline.
- **Deliverables:** installable debug build with empty surfaces.
- **Exit criteria:** CI builds and tests pass; backup/restore round-trip
  works with an empty journal.
- **Effort:** 10–15 days. **Overlaps Phase 3 only if separate engineers;
  single developer: sequential.**

## Phase 5 — Accounts and transactions

- **Objective:** the everyday entry loop.
- **Scope:** account CRUD and opening balances; entry screens (income,
  expense, transfer, split); edit/void; payees; categories/tags; recurring
  rules; duplicate detection.
- **Acceptance:** per-feature criteria in `../features/`; NFR-02 time-to-
  entry met.
- **Effort:** 20–30 days. **Sequential after Phase 4.**

## Phase 6 — Ledger and dashboard

- **Objective:** the product's soul — the ledger — and the at-a-glance
  truth.
- **Scope:** running-balance ledger, filters, global search, plain-language
  journal detail, dashboard (balances, net worth, month summary), CSV
  export.
- **Acceptance:** MVP_SCOPE gates 1–8.
- **Effort:** 15–25 days. **Sequential after Phase 5.**

## Phase 7 — Analytics, reports and advanced functionality

- **Scope:** trends, MoM comparisons, custom periods, saved filters (Pro),
  PDF reports (Pro), budgeting and savings goals (P2 set).
- **Effort:** 15–25 days. **Partially parallelisable with Phase 8 if split
  by module.**

## Phase 8 — Security and backup hardening

- **Scope:** attachment encryption, scheduled backups, integrity self-check
  automation, security test pass (see `../architecture/SECURITY_ARCHITECTURE.md`).
- **Effort:** 5–10 days.

## Phase 9 — Testing, performance and QA

- **Scope:** the full matrix in `../engineering/TESTING_STRATEGY.md` —
  engine, database, UI, E2E, accessibility, offline, backup/restore,
  migration, device matrix, update tests.
- **Exit criteria:** all release gates green on the reference device set.
- **Effort:** 10–15 days.

## Phase 10 — APK signing and distribution

- **Scope:** release signing, GitHub Releases beta channel, website
  distribution, checksums, update-check mechanism
  (`../engineering/APK_DISTRIBUTION.md`).
- **Effort:** 5–10 days.

## Phase 11 — Website, commercial infrastructure and launch

- **Scope:** product website, payment integration (Razorpay),
  Pro-subscription activation, support channels, launch execution
  (`../business/LAUNCH_PLAN.md`).
- **Effort:** 10–20 days. **Overlaps Phase 10 planning.**

## Phase 12 — Post-launch development and growth

- **Scope:** feedback-driven iteration, P3 evaluation (OCR, AI insights —
  only after privacy/cost/reliability assessment), optional cloud sync
  assessment, internationalisation beyond en-IN, Play Store evaluation.
- **Effort:** continuous.

## Dependency graph

```mermaid
flowchart TD
    P0[Phase 0 — planning repo] --> P1[Phase 1 — approvals]
    P1 --> P2[Phase 2 — design system]
    P1 --> P3[Phase 3 — accounting engine + DB]
    P2 -. can overlap .-> P3
    P3 --> P4[Phase 4 — app infrastructure]
    P4 --> P5[Phase 5 — accounts & transactions]
    P5 --> P6[Phase 6 — ledger & dashboard]
    P6 --> P7[Phase 7 — analytics & budgets]
    P6 --> P8[Phase 8 — security & backup]
    P7 --> P9[Phase 9 — QA & performance]
    P8 --> P9
    P9 --> P10[Phase 10 — signing & distribution]
    P10 --> P11[Phase 11 — website & commercial launch]
    P11 --> P12[Phase 12 — growth & iteration]
```

Note on parallelism: Phases 3→4→5→6 form the critical path and must not be
parallelised (accounting and database work are tightly coupled); Phases 2
and 11 preparation can overlap; 7 and 8 can swap or interleave.

## Sequencing summary

`IMPLEMENTATION_SEQUENCE.md` (engineering) breaks Phases 3–6 into the exact
ordered task list with verification criteria — the bridge from this roadmap
to daily work.
