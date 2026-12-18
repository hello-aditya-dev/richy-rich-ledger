# CONTEXT_RECOVERY.md

> Mandatory recovery process for **every** new session (human or AI). Never
> blindly trust a handoff document — it may be outdated or may describe work
> that never reached GitHub. The repository's actual state is the truth.

## The 15-step protocol

1. **Verify GitHub access.** Confirm you can read (and, when the session
   requires, push to) `hello-aditya-dev/richy-rich-ledger`. Use the
   authenticated GitHub access available in your environment. Never put
   tokens in remote URLs, files or commit messages.
2. **Locate the correct repository.**
   `https://github.com/hello-aditya-dev/richy-rich-ledger` — public,
   branch `main`.
3. **Verify the repository identity and branch.** Check you are on `main`
   and know the remote URL:
   ```sh
   git clone https://github.com/hello-aditya-dev/richy-rich-ledger.git
   cd richy-rich-ledger && git branch --show-current && git remote -v
   ```
4. **Read `README.md`** — what the project and repository are.
5. **Read `PROJECT_STATE.md`** — the authoritative current snapshot (phase,
   stage table, completed/incomplete tasks).
6. **Read `MASTER_CONTEXT.md`** — the complete durable context (vision,
   constraints, decisions, rejected approaches).
7. **Read `HANDOFF.md`** — last session's record and the exact next actions.
8. **Read `docs/context/CURRENT_PRIORITIES.md`** — the ordered task list.
9. **Read `docs/context/PENDING_DECISIONS.md`** — what must not be decided
   without the owner.
10. **Read `docs/context/CHAT_STARTER_PROMPT.md`** — the standing rules for
    every session.
11. **Inspect recent entries in `docs/context/SESSION_LOG.md`.**
12. **Inspect recent commits:**
    ```sh
    git log --oneline -15
    git ls-remote https://github.com/hello-aditya-dev/richy-rich-ledger.git main
    ```
13. **Check for uncommitted or unfinished work.** Look for working-tree
    changes and for session-log entries whose commits never reached the
    remote. Treat any uncommitted work as potentially lost — never assume a
    previous agent saved its latest changes.
14. **Compare the actual repository with the written project state.** Do the
    files that `PROJECT_STATE.md` claims exist actually exist? Do the
    session-log entries correspond to real commits?
15. **Identify discrepancies before continuing.** If the handoff is stale,
    wrong or missing, record the discrepancy in `PROJECT_STATE.md` (or fix
    the file) and continue from the verified reality, not from the stale
    claim.

## Checkpoint protocol (every coherent unit of work)

1. Save the completed documents.
2. Verify their contents (run `python scripts/check_docs.py`).
3. Update `PROJECT_STATE.md`.
4. Update `HANDOFF.md` when the next-session state changes.
5. Append to `docs/context/SESSION_LOG.md`.
6. Commit with a conventional message (`docs: …`).
7. Push to `main`.
8. Verify the remote commit (`git ls-remote` == local HEAD).

## Authorship rule

The repository's local git config sets `user.name`/`user.email` to the
owner's identity (D-003). **Do not override it.** Commits must be authored
by `hello-aditya-dev`, never by a tool or agent identity.

## Context-exhaustion procedure

If you sense you are approaching your context limit: stop starting new
tasks; finish or safely isolate the current work unit; save everything;
update `PROJECT_STATE.md`; write the exact handoff; commit, push and verify;
leave the next task clearly documented. Never keep essential project
information exclusively in your context window.

## Interruption recovery

If a conversation ends unexpectedly: the next session inspects the
repository, establishes which work actually reached GitHub, treats
uncommitted work as potentially lost, and never invents missing work.
**The last verified remote commit on `main` is the recovery baseline.**
