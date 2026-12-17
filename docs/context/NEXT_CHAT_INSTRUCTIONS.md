# NEXT_CHAT_INSTRUCTIONS.md

> Exact first steps for the next chat session. Assumes no memory of any
> previous conversation. For the full protocol see
> `docs/context/CONTEXT_RECOVERY.md`; for a paste-ready prompt see
> `docs/context/CHAT_STARTER_PROMPT.md`.

## Session S-002 (Phase 0.1 critical audit) is complete

Session S-002 (2026-12-17) audited and corrected the foundation: the
accounting model is now mechanically verified (harness in
`scripts/verification/`, 46/46 deterministic checks), the schema is v0.2
with a full traceability matrix, the offline/network contradiction is
resolved (Option A: no INTERNET permission), the Pro entitlement design
exists (offline-verified licence keys), the UI has screen-level
specifications, the legal timeline is re-verified, and the audit set
(`docs/audits/`) records 30 findings (27 resolved, 3 owner-routed), an
independent review, a 9.0/10 readiness report, an implementation backlog
and an implementation starter prompt.

**⚠ First check — were the Phase 0.1 commits pushed?** They were local
at session end. Verify:

```sh
git ls-remote https://github.com/hello-aditya-dev/richy-rich-ledger.git main
```

If the remote does not match `HANDOFF.md` § 10's latest commit, ask the
owner to push (the session had no authenticated GitHub access) — do not
rebuild anything; the work exists locally on this machine's `main`.

## First steps of the next session

1. Execute the recovery protocol (`docs/context/CONTEXT_RECOVERY.md`,
   steps 1–15): verify the repository, read the state files, compare the
   handoff with reality.
2. Read `docs/audits/IMPLEMENTATION_READINESS.md` — the single best
   entry point: what is approved, proposed, verified, unverified and
   blocking.
3. Confirm the owner's answers to `docs/context/PENDING_DECISIONS.md`,
   in impact order: the network architecture (D-014), the framework
   (D-007), loans (D-016), then the pre-existing items (FOMO identity,
   licence, pricing, implementation start, sync, legal review).
4. Record the answers in `DECISIONS.md` (proposed → approved/rejected),
   update `PROJECT_STATE.md` and `HANDOFF.md`, commit, push, verify —
   Phase 1 closes.
5. Proceed per `docs/context/CURRENT_PRIORITIES.md` § 2 (Phase 2 design
   mockups; Phase 3 via `docs/context/IMPLEMENTATION_STARTER_PROMPT.md`
   in a fresh chat when authorised).

## Always

- Commits authored with the owner's identity configured in the local git
  config — never override it (D-003).
- Conventional commit messages; small, logically grouped commits; never
  force-push.
- No secrets, no private personal information, no application code in this
  repository (D-002, amended for verification utilities only —
  `scripts/verification/`).
- `python3 scripts/verification/run_all.py` must stay green whenever
  accounting or data-model documents change; the docs checker
  (`python scripts/check_docs.py`) must stay green whenever any
  documentation changes.
- Update `PROJECT_STATE.md`, `HANDOFF.md` and
  `docs/context/SESSION_LOG.md` at every checkpoint.
- Report only verified progress; never claim a push that was not
  verified against the remote.
