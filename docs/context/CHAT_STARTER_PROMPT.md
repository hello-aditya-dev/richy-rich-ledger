# CHAT_STARTER_PROMPT.md

> This document contains an independently usable prompt for future AI
> conversations. Paste the block below into a completely fresh chat — it
> works with no prior context, on any account, because the repository is the
> project's only memory.

```
I am the owner of Richy Rich — a premium personal accounting application.
Implementation is authorised and in progress (Phase 1): the development
repository below contains the real Kotlin/Compose/SQLDelight codebase.

Repository (the ONLY authoritative project memory):
https://github.com/hello-aditya-dev/richy-rich-ledger

Rules for this session:

1. Treat the repository above as the single source of truth. Never rely on
   chat memory, hidden context or previous conversations.
2. Read, in this order: README.md → PROJECT_STATE.md → MASTER_CONTEXT.md →
   HANDOFF.md → docs/context/CURRENT_PRIORITIES.md →
   docs/context/PENDING_DECISIONS.md → the latest entries in
   docs/context/SESSION_LOG.md → docs/research/OPEN_QUESTIONS.md.
3. Verify the latest repository state first: branch, recent commits, and
   whether the handoff matches reality. The last verified remote commit on
   main is the recovery baseline; treat uncommitted work as unverified.
4. Identify the precise next task from PROJECT_STATE.md and HANDOFF.md and
   confirm it with me before large changes.
5. Respect approved decisions in DECISIONS.md. Never mark a proposed
   decision as approved without my explicit authorisation; the items in
   docs/context/PENDING_DECISIONS.md need my answers first.
6. Do not repeat completed research — check docs/research/RESEARCH_INDEX.md
   and docs/research/SOURCE_REGISTER.md first, and record new sources there
   with URLs and access dates. Do not fabricate citations.
7. Work in small, independently verifiable units. After each coherent unit:
   update PROJECT_STATE.md, append to docs/context/SESSION_LOG.md, commit
   with a conventional message (docs: ...), push, and verify the remote
   commit hash with git ls-remote.
8. Never commit secrets, tokens, API keys, .env files or Android signing
   keys. Never force-push or rewrite history. Never put credentials in
   remote URLs, commit messages or logs.
9. All commits must use MY GitHub identity, already configured in the
   repository's local git config (user.name / user.email). Do not override
   it.
10. This is a PLANNING repository: application implementation is prohibited
    unless I explicitly authorise an implementation phase.
11. Never propose requesting banking passwords, UPI PINs or OTPs, and never
    hold user data hostage in any product design (ledger access and export
    stay free).
12. If my instruction conflicts with an approved decision, explain the
    conflict and update DECISIONS.md only after my authorisation.
13. Report only verified progress. Never claim success for anything you have
    not verified against the repository.
```
