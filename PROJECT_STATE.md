# PROJECT_STATE.md

> Authoritative snapshot of the current project state. Updated after every
> checkpoint (see `docs/context/CONTEXT_RECOVERY.md`). If this file
> conflicts with reality, **reality wins** — verify against the repository
> and fix this file.

- **Snapshot date:** 2026-12-18 (session S-004 — CI repair, Track 1
  complete, Gate 1 passed, UI/UX research + design system landed; closed
  out before Track 2)
- **Planning repository:** https://github.com/hello-aditya-dev/richy-rich-ledger
  (public, branch `main`)
- **Development repository:** https://github.com/hello-aditya-dev/richy-rich-app
  (public, branch `main`) — holds all application code, tests, CI and ADRs
- **Overall phase:** Phase 1 implementation. **Track 0** complete except
  two hardware-only measurements; **Track 1 complete** (1.1–1.8, evidence
  in `docs/audits/TRACK_1_ENGINEERING_AUDIT.md`); **Gate 1 passed**.

## Session S-004 progress

| Milestone | Scope | Status |
| --- | --- | --- |
| Baseline recovery | Live remote HEADs verified, Python 46/46 reproduced, CI failure diagnosed | Complete |
| CI repair | SQLDelight migration-verification baseline (`generateSchemaSnapshot` task + committed `1.db`) | Complete (`275ceaf`, CI run 50157413378 green) |
| 1.2–1.5 audit | Requirement→code→test mapping + 8 gap-closer tests | Complete (`2779b12`) |
| 1.7 atomic repository | Atomic writes, idempotency, typed errors, crash/restart tests | Complete (`40ecdaf`) |
| 1.8 derived-query parity | Balances/net worth/flows/running vs domain engine | Complete (`40ecdaf`) |
| Gate 1 | All criteria green; device measures stay open | **Passed** |
| UI/UX reference audit | 37 scanned, 6 deep at pinned SHAs | Complete (dev docs/research + `7d8f0f5`) |
| Design system | core:designsystem tokens/theme/components, 4 tests | Complete (`1c387c9`) |
| Track 2 app shell/lock/backup | not started | Next session (HANDOFF §5) |

## Verified facts (S-004)

- CI: all three jobs green on `275ceaf` and `2779b12`
  (`https://github.com/hello-aditya-dev/richy-rich-app/actions/runs/50157413378`);
  later commits follow the same pipeline — check the Actions page for the
  newest run.
- Dev-repo tests at `40ecdaf`: 56 domain (48 harness + 8 gap-closers) +
  30 database (11 schema + 2 migration baseline + 12 repository + 5
  parity) + 3 app = **89 tests, 0 failures**.
- Full local `./gradlew build` green (includes
  `verifyMainRichyRichDatabaseMigration`), ktlint + detekt clean.
- Merged-manifest Option A audit clean (no network permissions).

## Push status

All commits in both repositories pushed and remote-verified at each
checkpoint. Working credential: one-time push use only, chmod-600
gitignored sandbox file, never in remote URLs/config/commits/logs —
**exposed in chat during S-003; the owner must rotate it** (owner action
required; not claimable by an agent).

## Approved decisions

D-001, D-002 (amended), D-003, D-013, and D-017 (owner-directed, S-003).
D-007/D-014 are implemented as the starter prompt directs; formal
ratification invited (unchanged).

## Known problems and blockers

1. **Owner actions:** rotate the chat-exposed credential; confirm FOMO
   identity (PENDING-1); formal ratification of D-007/D-014.
2. **Hardware-only measurements open** (P-06 60 fps / zero jank >32 ms on
   the 10k-row scroll; P-01 cold start ≤2 s) — methodology in dev-repo
   ADR-0001; close only with real measurements.
3. Design-system tokens remain PROPOSALS until the owner reviews the
   visual direction (per the design plan) — implementation proceeds with
   the tokens marked as such.

## Exact next actions

1. **Continuation of S-004:** the UI/UX reference audit
   (`docs/research/UI_UX_REFERENCE_AUDIT.md`) and the Richy Rich design
   system (core:designsystem: tokens, typography, motion, component
   catalogue with previews), then Track 2 app shell/navigation, app lock,
   backup, settings — per the continuation directive's §7/§8 sequence.
2. Keep CI green on every push; keep the E1–E33 suite green on every
   commit; update this repository's state files at every milestone.
