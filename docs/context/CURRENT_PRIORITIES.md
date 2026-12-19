# CURRENT_PRIORITIES.md

> Ordered priorities right now. Updated at every checkpoint. Pair with
> `docs/context/PENDING_DECISIONS.md` — nothing listed as "owner decision"
> there may be decided by an agent.

## S-017 (2026-12-19) — DELIVERED TO REMOTE; NEXT = CI CHECK + DEVICE GATES

App main pushed `7b6f462 → 4be0f2d` (S-015 b5a3067, S-016 audit 4bd905f,
S-016 void+repost 4be0f2d; owner identity per D-003; fast-forward, no
history rewritten). Full local CI mirror was green on the pushed tree
(306/306, ktlint 0, pinned detekt 0, lintDebug 0, androidTest compiles,
assembleDebug, no-network posture fully green). Planned next:

1. **Confirm CI run `50469164532` (push 4be0f2d)** — job-by-job; if the
   session ended before completion, check it first thing in S-018. On
   failure: fix-forward with a NEW commit; never rewrite pushed history.
2. **Owner action — REVOKE the S-016/S-017 chat-pasted token.** It was
   used once for the owner-instructed push (self-deleting askpass, never
   stored), but it remains chat-exposed and therefore compromised. Also
   rotate the S-014 token (standing rule). Provision an out-of-band
   push mechanism for future sessions.
3. **Owner device gates (all OPEN, hardware required):** connected
   Compose tests incl. the void+repost journey, SQLCipher/FTS5
   instrumented, SAF round-trip, P-01/P-06 measurements, VLM captures.
4. **JVM-testable next candidates:** refunds stay D-REFUND-1-blocked;
   payee directory (P1) surface; reports/views track — per the backlog.

## 0 — Housekeeping (standing)

- Rotate/revoke ALL chat-exposed credentials (S-014 AND S-016/S-017
  tokens).
- Hardware gates OPEN: instrumented SQLCipher/lock/SAF suites,
  P-06/P-01 measurements, Compose connected tests, VLM capture.
- Verify repo-local git identity survived any sandbox recycling before
  committing in a new session (D-003).
