# NEXT_CHAT_INSTRUCTIONS.md

> Exact first steps for the next chat session. Assumes no memory of any
> previous conversation. For the full protocol see
> `docs/context/CONTEXT_RECOVERY.md`; for a paste-ready prompt see
> `docs/context/CHAT_STARTER_PROMPT.md`.

## Session S-001 is complete

Session S-001 (2026-12-17) executed all six stages (A–F) of the Master
Project Foundation Directive: the repository, the complete planning
blueprint (product, design, architecture, features, engineering, business)
and the context-preservation system are in place. 89 files, 9 commits,
all verified. Full audit: `docs/context/FINAL_AUDIT.md`.

## First steps of the next session

1. Execute the recovery protocol (`docs/context/CONTEXT_RECOVERY.md`,
   steps 1–15): verify the repository, read the state files, compare the
   handoff with reality.
2. Confirm the owner's answers to `docs/context/PENDING_DECISIONS.md`:
   - FOMO identity (`fomo.family`?)
   - Framework (D-007 — Kotlin + Compose recommended)
   - Licence (D-004)
   - Pricing validation (D-010)
   - Implementation start (pending decision 5)
3. Record the answers in `DECISIONS.md` (proposed → approved/rejected),
   update `PROJECT_STATE.md` and `HANDOFF.md`, commit, push, verify —
   Phase 1 closes.
4. Proceed per `docs/context/CURRENT_PRIORITIES.md` § 2 (Phase 2 design
   mockups; Phase 3 preparation in a new development repository).

## Always

- Commits authored with the owner's identity configured in the local git
  config — never override it (D-003).
- Conventional commit messages; small, logically grouped commits; never
  force-push.
- No secrets, no private personal information, no application code in this
  repository (D-002 — implementation needs explicit authorisation and a
  separate development repository).
- Update `PROJECT_STATE.md`, `HANDOFF.md` and
  `docs/context/SESSION_LOG.md` at every checkpoint.
- Report only verified progress.
