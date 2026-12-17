# PROJECT_STATE.md

> Authoritative snapshot of the current project state. Updated after every
> checkpoint (see `docs/context/CONTEXT_RECOVERY.md`). If this file
> conflicts with reality, **reality wins** — verify against the repository
> and fix this file.

- **Snapshot date:** 2026-12-17 (session S-003 — implementation start,
  Track 0 validation spike, in progress)
- **Planning repository:** https://github.com/hello-aditya-dev/richy-rich-ledger
  (public, branch `main`)
- **Development repository:** https://github.com/hello-aditya-dev/richy-rich-app
  (public, branch `main`) — created this session (D-017); the planning
  repository remains the permanent project memory and never holds
  application code.
- **Overall phase:** Phase 1 (implementation) — **authorised by the owner
  in chat on 2026-12-17** (pending decision 7 resolved by explicit owner
  instruction). Track 0 of the implementation backlog is complete except
  two device-bound measurements; Track 1 is next.

## Session S-003 progress (implementation start)

| Milestone | Scope | Status |
| --- | --- | --- |
| Step 1 | Context recovery, harness reproduction (46/46), environment build-out | Complete |
| 0.1 | Development repository + CI from first commit | Complete (`df18274`) |
| 0.3 | E1–E33 + P01–P12 ported to core:domain (pure Kotlin) | Complete — output byte-identical to the Python harness (`a5e3a8f`) |
| 0.2 | Compose ledger prototype scrolling 10k rows | Prototype complete (`98281da`); frame-budget measurement (P-06) pending reference hardware |
| 0.4 | APK size + cold start | Size PASS: release-unsigned 0.94 MB (≤ 25 MB); cold start (P-01 ≤ 2 s) pending reference hardware |
| CI | build+tests, ktlint+detekt (pinned), Option A audit | Active; intermediate failures fixed in-session (`3bd8fa3`, `a4204e2`) |

## Implementation facts (established this session)

- **Toolchain:** Gradle 9.9.4 · AGP 9.5.3 with **built-in Kotlin** (the
  `org.jetbrains.kotlin.android` plugin is gone; KGP 2.5.0 pinned once at
  the root build) · SQLDelight 2.4.1 (catalog-pinned, not yet applied —
  Track 1.6) · Compose BOM 2026.12.00 · **compileSdk 37.2** /
  targetSdk 37 / minSdk 26 (the Compose BOM artifacts require ≥ 37.1;
  platform `android-37.2` from the stable channel).
- **The acceptance baseline is live in CI:** `:core:domain:test` asserts
  the harness output against a golden file generated from the Python
  harness, and the property tests run on a bit-exact MT19937 port of
  CPython's `random.Random` — 48 tests, 0 failures.
- **Option A verified on the artifact:** the merged debug and release
  manifests declare zero network permissions (aapt2 audit); the CI
  no-network job guards the sources.
- Full details and honest measurement status: `ADR-0001` in the
  development repository (`docs/adr/0001-validation-spike.md`).

## Push status

All session commits in both repositories are pushed and remote-verified
(`git ls-remote` == local HEAD at each checkpoint). The working
credential was supplied by the owner in chat and is used only as a
one-time push credential (never stored in remote URLs, git config,
files or commits, never echoed in output). Because it was shared in
plaintext chat, it must be **revoked/rotated once the session's pushes
are complete** — the same rule the S-002 credential followed.

## Approved decisions

D-001, D-002 (amended S-002), D-003, D-013 — see `DECISIONS.md`.

## Decisions directed by the owner this session (recorded, ratification invited)

D-017 (implementation start + development repository naming). The owner's
chat directive also instructed following the starter prompt verbatim,
which fixes the stack (D-007: Kotlin + Compose, SQLDelight, minSdk 26)
and the Option A network posture (D-014) for implementation purposes;
`DECISIONS.md` records these as owner-directed with formal register
ratification still invited.

## Known problems and blockers

1. **Device measurements pending** (not blockers for Track 1): 60 fps
   scroll (P-06) and cold start ≤ 2 s (P-01) need reference hardware;
   methodology documented in ADR-0001.
2. Two CI iterations were needed for hosted-runner specifics
   (sdkmanager path; detekt CLI flags) — resolved; watch the next runs
   to confirm green.

## Exact next actions

1. **Next session:** continue Track 1 in strict order
   (`docs/context/IMPLEMENTATION_BACKLOG.md`): 1.1 Money type
   (per-currency exponent, JPY=0/BHD=3, overflow guards) → 1.2/1.3/1.4/1.5
   (largely satisfied by the ported engine — formalise against the
   backlog's criteria) → 1.6 SQLDelight schema v0.2 + migrations →
   1.7 atomic repository (idempotency, posting immutability,
   kill-mid-write tests) → 1.8 derived queries parity. Gate 1: the full
   E1–E33 suite green in core:domain CI (already green — keep it so).
2. **Owner (housekeeping):** revoke/rotate the chat-shared credential;
   confirm the FOMO identity (PENDING-1); ratify D-007/D-014 formally in
   `DECISIONS.md` when convenient.
3. Keep updating this repository's state files at every milestone — the
   repository, not any chat, is the memory.
