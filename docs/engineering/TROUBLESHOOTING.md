# TROUBLESHOOTING.md

> Known problem patterns for the development phase and for support —
> seeded now, extended as issues occur. Support-facing variants live in
  `../business/SUPPORT_STRATEGY.md`.

## Development

| Symptom | Likely cause | Resolution |
| --- | --- | --- |
| Ledger balances differ from dashboard | A derived query drifted from engine computation (cache invalidation bug) | Fail the property test; fix derivation; caches are never truth (`../architecture/DATA_ARCHITECTURE.md`) |
| Test passes locally, fails in CI | Device/SDK version difference or time-zone leak | Pin CI emulators to matrix; all tests timezone-explicit (UTC storage) |
| E2E entry flaky | Idempotency key collided or retry double-tapped | Check the idempotency test (E14); keys must include payload hash |
| Migration test fails after schema edit | Migration not added for the schema change | Every schema change pairs with a forward migration + fixture test (`../architecture/DATABASE_SCHEMA.md`) |
| Backup restores then integrity check fails | Attachment blob missing from container | Container manifest must be complete; round-trip test should have caught it — extend fixture |
| 60 fps budget regressed | Ledger row recomposition storm | Windowed queries + stable keys; profile before optimising (`PERFORMANCE_REQUIREMENTS.md`) |
| Push rejected: secret scanning | A token-shaped string entered a file | Push protection did its job; rotate if real; never bypass |

## Git and repository

| Symptom | Resolution |
| --- | --- |
| Commit author wrong | Do not amend blindly; the repo's local git config sets the owner identity (D-003) — fix config, then `git commit --amend --no-edit --reset-author` for the unpushed commit only |
| Push fails, non-fast-forward | Someone/something pushed first: fetch, rebase, resolve; never force-push (repository safety rules) |
| CI docs-integrity red | `python scripts/check_docs.py` locally; the message names the file and problem (missing file, broken link, placeholder marker) |

## Product-side (support seeds)

| User symptom | First response |
| --- | --- |
| "My cash balance doesn't match my pocket" | Journey J3: create an adjustment entry with reason; history shows adjustments |
| "Install blocked by Play Protect" | Expected for sideloaded APKs; verify checksum on our download page; help article walks it |
| "Backup won't open" | Passphrase is the only key (no escrow by design); help article is honest about it |
| "Numbers don't match my bank SMS" | Richy Rich records what the user enters (manual, private by design); reconciliation is a feature, not a promise of automatic matching |

## Escalation rule

Any accounting-correctness symptom (balances, invariants, integrity) is
**severity-critical**: stop feature work, reproduce, fix, and add the
regression test before anything else ships
(`../engineering/TESTING_STRATEGY.md` § 5).
