# SAVINGS_GOALS.md

> Feature specification: savings goals. Priority P2 (post-MVP, Free basic).
> Personas: Divya, Dev.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Saving needs a visible target or it dissolves |
| Value proposition | Named goals with real progress, derived from actual money |
| Complexity | Low |
| Risks | Goals that "eat" money visually (misleading ring-fencing) |
| Dependencies | Accounts, net worth, progress components |
| Testing | Goal progress derivation; milestone state transitions |

## Model

- A goal = name, target amount, target date (optional), linked account
  (optional), starting balance snapshot.
- **Progress = the linked account's (or a goal-specific tracked amount's)
  current balance relative to the target** — derived from the journal, not
  stored.
- **No virtual ring-fencing:** money in a goal is the user's real money in
  their real account; Richy Rich shows a lens, it does not quarantine
  rupees. If no account is linked, the user logs goal contributions as
  tagged transfers to the linked account.

## UI/UX requirements

- Goal cards with elegant progress arcs; target-date pacing shown as a
  gentle reference line, never as failure messaging.
- Reaching a goal is a designed positive moment (restrained animation,
  haptic) consistent with the animation guidelines.

## Acceptance criteria

1. Goal progress always equals the linked account's derived balance minus
   the starting snapshot (automated check).
2. Goals never create journal entries by themselves (a goal is a lens).
3. Deleting a goal never affects any account balance.
