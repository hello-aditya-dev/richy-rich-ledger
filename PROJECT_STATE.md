# PROJECT_STATE.md

> Authoritative snapshot of the current project state. Updated after every
> checkpoint (see `docs/context/CONTEXT_RECOVERY.md`). If this file
> conflicts with reality, **reality wins** — verify against the repository
> and fix this file.

- **Snapshot date:** 2026-12-18 (session S-006 in progress — Track 2.2
  app lock complete; Track 2.3 encryption spike is the exact next task)
- **Planning repository:** https://github.com/hello-aditya-dev/richy-rich-ledger
  (public, branch `main`)
- **Development repository:** https://github.com/hello-aditya-dev/richy-rich-app
  (public, branch `main`) — holds all application code, tests, CI and ADRs
- **Overall phase:** Phase 1 implementation. **Track 0** complete except
  two hardware-only measurements; **Track 1 complete** (Gate 1 passed);
  **Track 2.1 complete** (app shell); **Track 2.2 complete** (app lock).

## Session S-006 progress

| Milestone | Scope | Status |
| --- | --- | --- |
| Recovery | SHAs + CI re-verified via authenticated API | Complete |
| S-005 close-out | State files + backlog + changelog written, pushed (`3850063`), docs-integrity run 50230060118 green | Complete |
| Track 2.2 app lock | State machine, Keystore-backed PIN verification (ADR-0002), lock screen, BiometricPrompt, FLAG_SECURE, lockout policy, 13 unit + 7 instrumented tests | Complete (`3135ccd`, CI run 50233954909 green) |
| Track 2.3 encryption spike | ADR-0003 with MEASUREED baselines (AES-GCM 133/66 ms, Argon2id 411/97 ms @ 10k entries) + committed harness; provisional = Keystore-wrapped file; on-device OPEN | Complete (`f2d66d6`, CI run 50235564224 green after 429 rerun) |
| Track 2.4 backup + integrity | RICHY-BACKUP v1 container (Argon2id+AES-GCM+key_check) + 8-check integrity self-check, 12/12 tests | Complete (`75a06bd`, CI run 50240447566 green) |

## Verified facts (S-006, so far)

- Track 2.2 CI run `50233954909` on `3135ccd`: **success** — build +
  unit tests, ktlint + detekt, no-INTERNET audit all green.
- App unit tests at `3135ccd`: **19/19 green** (3 prototype + 3 shell
  tab model + 13 lock tests). Instrumented lock tests compile and run
  on-device only (connected-test infrastructure green in CI's build
  job; hardware execution remains device-bound).
- Full local `./gradlew build` green; ktlint + detekt clean.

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
   identity (PENDING-1); formal ratification of D-007/D-014.
2. **Hardware-only measurements open** (P-06 60 fps / zero jank >32 ms on
   the 10k-row scroll; P-01 cold start ≤2 s) — methodology in dev-repo
   ADR-0001; close only with real measurements.
3. Design-system tokens remain PROPOSALS until the owner reviews the
   visual direction (per the design plan) — implementation proceeds with
   the tokens marked as such.

## Exact next actions

1. **Track 2.5 — THE EXACT NEXT TASK:** settings surfaces + base-currency setup per SETTINGS.md (profile of the ledger: base currency with live previews; appearance: theme/haptics; security: lock + biometric + status card wiring the Track 2.2 engine; data: backup/restore/integrity UI over the Track 2.4 container). Persistence across restart; no fake data. THEN 2.4 note: the original 2.4 RICHY-BACKUP
 container is DONE at the engine level (see milestone table); its UI surfaces with 2.5.
2. Then 2.6
   (settings + base currency), 2.6 (no-network hardening), then Track 3
   P0 journeys (accounts → entry flow → ledger → search → dashboard →
   recurring → CSV export).
3. Keep CI green on every push; keep the E1–E33 suite green on every
   commit; update this repository's state files at every milestone.
