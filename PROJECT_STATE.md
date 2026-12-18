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

1. **Track 2.3 — THE EXACT NEXT TASK (S-006, continuing):** encryption
   spike decision per SECURITY_ARCHITECTURE.md § 3: SQLCipher-style
   full-file encryption vs Keystore-wrapped file encryption of the
   SQLite database; AES-256-GCM; Argon2id calibration for backup
   passphrases (≤ 500 ms derivation target on the low-end reference —
   on-device measurements are the owner's to run; the ADR must record
   the methodology and leave the numbers honestly open otherwise).
2. Then Tracks 2.4 (RICHY-BACKUP + integrity self-check), 2.5
   (settings + base currency), 2.6 (no-network hardening), then Track 3
   P0 journeys (accounts → entry flow → ledger → search → dashboard →
   recurring → CSV export).
3. Keep CI green on every push; keep the E1–E33 suite green on every
   commit; update this repository's state files at every milestone.
