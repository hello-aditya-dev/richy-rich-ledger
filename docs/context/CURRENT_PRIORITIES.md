# CURRENT_PRIORITIES.md

> Ordered priorities right now. Updated at every checkpoint. Pair with
> `docs/context/PENDING_DECISIONS.md` — nothing listed as "owner decision"
> there may be decided by an agent.

## S-013 (2026-12-18) — categories, tags, payee capture

Per the S-013 master directive (implementation has long started; this
supersedes the obsolete S-008 sprint list above):

1. **Credential hygiene (hard rule):** the GitHub token exposed twice in
   chat is treated as compromised. S-013 stopped using it (removed from
   the sandbox credential helper and disk) and does NOT wait for a
   replacement in chat. Local commits accumulate; push happens only via
   a secure mechanism the owner provides (new token in the sandbox
   secrets path, gh auth, or SSH). CI verification resumes at push.
2. **Phase B — data/domain:** category CRUD as chart-of-accounts
   accounts (D-012) with rename/archive/reorder/hierarchy validation and
   idempotent seeding; merge via view-level folding (ADR-0004 in the
   dev repo decision log); `PostMetadata` on the atomic post path for
   payee get-or-create + tag assignment; FTS5 reindex on rename.
3. **Phase C — UI:** category management under More/Settings,
   type-aware recent-first searchable entry picker (≤ 2 levels), tag
   chips with local autocomplete, payee field with local autocomplete,
   ledger category/tag filters.
4. **Gates:** all five modules' tests, ktlint, detekt, lintDebug,
   no-network manifest check, docs integrity; Compose UI tests compiled
   (execution needs a device — OPEN); honest VLM gate.
5. **Still owner-pending:** D-REFUND-1, D-CSVIMPORT-1, FOMO identity,
   D-007/D-014 ratification, signing key, capture hardware, and
   credential rotation/issuance.

## 0 — Housekeeping (standing)

- Rotate the chat-exposed credential (owner). S-013 no longer uses it.
- Hardware gates OPEN: instrumented SQLCipher/lock/SAF suites, P-06/P-01
  measurements, Compose UI tests, VLM capture.
