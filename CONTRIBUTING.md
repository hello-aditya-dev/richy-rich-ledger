# Contributing to Richy Rich

Thank you for contributing to the Richy Rich planning repository. This document
explains how documentation and plans are produced, reviewed and recorded.

## Scope reminder

This repository is in the **planning phase**. Contributions are expected to be
documentation, research, diagrams, decision records and project-management
templates. Application implementation (screens, accounting engine code,
database code, production components) does **not** belong in this repository
during this phase — see `DECISIONS.md` (D-002) and the Master Project
Foundation Directive.

## How to propose a change

1. Open an issue first for anything substantial, using the
   [bug](https://github.com/hello-aditya-dev/richy-rich-ledger/issues/new?template=bug_report.md) or
   [feature](https://github.com/hello-aditya-dev/richy-rich-ledger/issues/new?template=feature_request.md) templates.
2. For documentation changes, create a branch from `main`, make focused
   changes, and open a pull request using the PR template.
3. Ensure `python scripts/check_docs.py` passes locally before opening the PR
   (it verifies required documents, internal links and the absence of secret
   patterns).

## Commit convention

Use meaningful, conventional commit messages:

```text
docs: initialize project foundation
docs: define product requirements
docs: document UI UX research
docs: design accounting architecture
docs: define implementation roadmap
docs: update project handoff
chore: update issue templates
```

## Documentation quality standard

All documentation in this repository must be:

- **Professional** — written for readers who will act on it.
- **Specific** — concrete names, numbers, dates and sources; no generic filler.
- **Technically meaningful** — every recommendation explains *why*, including
  trade-offs and rejected alternatives.
- **Consistent** — the same requirement must not contradict another document;
  cross-reference instead of duplicating (one source of truth per decision).
- **Actionable** — a reader or AI agent can execute the next step from the
  document alone.
- **Honest** — incomplete work is marked as incomplete; research is marked as
  verified or unverified; nothing is presented as done before it is verified.

Use tables where they clarify, Mermaid diagrams where they improve
understanding, and maintain a clear heading hierarchy. British-English
spelling is used throughout (for example "monetisation", "synchronisation").

## Decision discipline

Every important decision must be recorded in `DECISIONS.md` with a unique
decision ID, status (`proposed`, `approved`, `rejected` or `superseded`),
context, options considered, reasoning and consequences. A proposed decision
must not be marked approved without explicit authorisation from the project
owner.

## AI session protocol

Much of this repository is produced by AI agents working in short, independent
sessions. If you are an AI agent:

1. Follow `docs/context/CONTEXT_RECOVERY.md` before doing anything else.
2. Work in small, independently verifiable units; commit and push after each
   coherent unit of work.
3. Update `PROJECT_STATE.md` and append to
   `docs/context/SESSION_LOG.md` at every checkpoint.
4. Update `HANDOFF.md` whenever the next-session state changes.
5. Verify the remote commit after every push; report only verified progress.
6. Never commit secrets, never force-push, never rewrite history, never
   discard uncommitted work without recording it.

## Repository safety rules

1. Inspect the current branch before making modifications.
2. Never force-push. Never rewrite history.
3. Never overwrite unrelated work; check the working tree before committing.
4. Review changed files before pushing.
5. Never commit credentials of any kind.

## Licensing

No open-source licence applies to this repository's content. Contributions
are accepted on the understanding that the project owner retains full
commercial ownership of the planning material. Do not add licence files or
licensing headers.
