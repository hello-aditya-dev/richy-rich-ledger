# NEXT_CHAT_INSTRUCTIONS.md

> Exact first steps for the next chat session. Assumes no memory of any
> previous conversation. For the full protocol see
> `docs/context/CONTEXT_RECOVERY.md`; for a paste-ready prompt see
> `docs/context/CHAT_STARTER_PROMPT.md`.

## If session S-001 completed all stages (A–F)

1. Execute the recovery protocol (`docs/context/CONTEXT_RECOVERY.md`,
   steps 1–15).
2. Read `HANDOFF.md` — verify it matches the actual repository state.
3. Present `docs/context/PENDING_DECISIONS.md` to the owner and collect
   answers.
4. Record the answers in `DECISIONS.md` (approve/reject per item), update
   `PROJECT_STATE.md` and `HANDOFF.md`, commit, push, verify.
5. With decisions recorded, the next work item is closing Phase 1
   (technology approval) and preparing the Phase 2/3 plan from
   `docs/engineering/IMPLEMENTATION_SEQUENCE.md`.
6. Do not start application implementation without explicit owner
   authorisation (decision D-002 / pending decision 5).

## If session S-001 was interrupted (stages incomplete)

1. Execute the recovery protocol.
2. Read `PROJECT_STATE.md` → the stage table shows the first incomplete
   stage.
3. Read `HANDOFF.md` § "Next exact actions" — resume from the first
   uncompleted action, not from scratch.
4. Verify the last verified commit matches remote `main` HEAD
   (`git ls-remote`); any uncommitted work found locally is treated as
   unverified and re-checked before reuse.
5. Continue executing the remaining stages, checkpointing after each
   (`docs: …` commit → push → verify → update state files).

## Always

- Commits authored with the owner's identity configured in the local git
  config — never override it.
- Conventional commit messages; small, logically grouped commits; never
  force-push.
- No secrets, no private personal information, no application code.
- Update `PROJECT_STATE.md`, `HANDOFF.md` and
  `docs/context/SESSION_LOG.md` at every checkpoint.
- Report only verified progress.
