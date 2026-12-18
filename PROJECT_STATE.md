# PROJECT_STATE.md

> Authoritative snapshot of the current project state. Updated after every
> checkpoint (see `docs/context/CONTEXT_RECOVERY.md`). If this file
> conflicts with reality, **reality wins** — verify against the repository
> and fix this file.

- **Snapshot date:** 2026-12-18 (session S-005 close-out — recovered by
  S-006; Track 2.1 app shell complete; Track 2.2 is the exact next task)
- **Planning repository:** https://github.com/hello-aditya-dev/richy-rich-ledger
  (public, branch `main`)
- **Development repository:** https://github.com/hello-aditya-dev/richy-rich-app
  (public, branch `main`) — holds all application code, tests, CI and ADRs
- **Overall phase:** Phase 1 implementation. **Track 0** complete except
  two hardware-only measurements; **Track 1 complete** (1.1–1.8, evidence
  in `docs/audits/TRACK_1_ENGINEERING_AUDIT.md`); **Gate 1 passed**;
  **Track 2.1 complete** (app shell + navigation + hero-add + Hilt wiring).

## Session S-005 progress

| Milestone | Scope | Status |
| --- | --- | --- |
| Baseline recovery | Remote HEADs == S-004 SHAs; Python harness 46/46 reproduced; local toolchain rebuilt (JDK 21 + Android SDK in sandbox user space) | Complete |
| Repo hygiene | Removed 4 tracked `.kotlin/` compiler-session artifacts; ignore rule added | Complete (`da5e258`, CI run 50221185510 green) |
| Track 2.1 app shell | Four-tab nav, central hero-add, entry sheet, Hilt wiring, tests | Complete (`cb50104`, CI run 50227238229 green — all three jobs) |

## Verified facts (S-005)

- CI run `50227238229` on `cb50104`: **success** — build + unit tests,
  ktlint + detekt, no-INTERNET permission audit all green.
- Track 2.1 toolchain findings (recorded in the dev repo's version
  catalog + gradle.properties): kapt is **incompatible with AGP 9
  built-in Kotlin** — Hilt runs via **KSP 2.2.10-2.0.2**; repository
  Kotlin unified at **2.2.10** (AGP 9.5.3's built-in version; a 2.5.0 mix
  breaks `hiltJavaCompileDebug` with kotlin-metadata version errors);
  `android.disallowKotlinSourceSets=false` enables KSP source
  registration; detekt CI invocation now passes explicit source inputs so
  SQLDelight generated code is never linted.
- App tests at `cb50104`: 89 prior tests (56 domain + 30 database + 3
  prototype) + 3 new shell tests (RRTabTest) = **92 unit tests green**;
  one instrumented navigation smoke test added (device-pending).
- The S-005 session ended mid-loop after the Track 2.1 push; the planning
  checkpoint above was closed by S-006 (this update).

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

1. **Track 2.2 — THE EXACT NEXT TASK (S-006):** app lock per
   `docs/architecture/SECURITY_ARCHITECTURE.md` +
   `docs/features/SECURITY_AND_PRIVACY.md`: PIN lock, BiometricPrompt,
   FLAG_SECURE, failed-attempt lockout, no plaintext secrets, Keystore
   integration, lock-state machine across backgrounding/process death,
   lock-bypass tests, accessibility.
2. Then Tracks 2.3 (encryption ADR + Argon2id calibration), 2.4
   (RICHY-BACKUP + integrity self-check), 2.5 (settings + base currency),
   2.6 (no-network hardening), then Track 3 P0 journeys (accounts →
   entry flow → ledger → search → dashboard → recurring → CSV export).
3. Keep CI green on every push; keep the E1–E33 suite green on every
   commit; update this repository's state files at every milestone.
