# CURRENT_PRIORITIES.md

> Ordered priorities right now. Updated at every checkpoint. Pair with
> `docs/context/PENDING_DECISIONS.md` — nothing listed as "owner decision"
> there may be decided by an agent.

## S-008 (2026-12-18) — one-day launch-candidate sprint priorities

Order of work per the S-008 master directive (repo work, not prose):

1. **Track 2.7 closure (security hard gate):** threat-model Candidate B
   under force-stop/process-kill (plaintext DB + WAL/SHM residue);
   evaluate SQLCipher page-level encryption; Keystore key wrapping;
   migration from plaintext DB; harden test claims to byte equality.
2. **Track 3 P0 vertical slices:** accounts hub + opening balances,
   entry flow (income/expense/transfer + splits), ledger + detail +
   void, dashboard from real journal, search, CSV export.
3. **UX hardening:** empty/loading/error/first-run states, real
   accessibility checks, no placeholder surfaces.
4. **Release engineering:** reproducible release APK, SHA-256, release
   notes, install/rollback docs, airplane-mode verification plan.
5. **Honest launch verdict** against Gates A–E at session end.

## 0 — Housekeeping: revoke/rotate the chat-shared credential

The Phase 0.1 commits are **pushed and verified** (remote `main` ==
local `main`; see `PROJECT_STATE.md`'s push status). The credential the
owner supplied in chat was used only as a one-time push credential and
never stored; because it was shared in plaintext, it should now be
revoked/rotated, and no future session may reuse it.

## 1 — Owner decisions (unlock Phase 1)

From `docs/context/PENDING_DECISIONS.md`, in impact order:

1. **Ratify the network architecture (D-014, Option A: no INTERNET
   permission; browser checkout + offline licence keys)** — the
   highest-impact Phase 0.1 outcome; shapes the permission set, payments,
   backup UX and updates.
2. Approve or reject the framework recommendation: Kotlin + Jetpack
   Compose (D-007).
3. Loans in MVP or P1 (D-016 — P1 recommended).
4. Confirm the FOMO reference identity (`fomo.family`? — evidence
   strengthened by live re-verification, SRC-019).
5. Licence position (D-004), pricing validation approach (D-010).
6. Authorise when implementation starts (PENDING-7) — the blueprint is
   ready; the starter prompt is
   `docs/context/IMPLEMENTATION_STARTER_PROMPT.md`.

## 2 — Next session work (once decisions are recorded)

1. Execute `docs/context/CONTEXT_RECOVERY.md`; record the owner's answers
   in `DECISIONS.md`; update this file, `PROJECT_STATE.md` and
   `HANDOFF.md`; commit, push, verify. Phase 1 closes.
2. Phase 2 (design): high-fidelity mockups of the five key screens in
   both themes from `../design/VISUAL_IDENTITY.md`, built against the new
   screen-level specifications (`../design/SCREEN_SPECIFICATIONS.md`);
   contrast audit; owner sign-off on tokens (OQ-08).
3. Phase 3 preparation: use the implementation starter prompt in a fresh
   chat; the task order is `IMPLEMENTATION_BACKLOG.md` — Track 0 is the
   three-day validation spike, and porting the E1–E33 suite to
   `core:domain` comes before any UI.

## 3 — Post-beta (later, in order)

1. Willingness-to-pay validation with real users (no invented numbers —
   `../business/PRICING_STRATEGY.md` § 3).
2. Professional legal review before any commercial launch (OQ-07) — note
   the DPDP operating duties commence mid-May 2027
   (`../business/LEGAL_AND_COMPLIANCE.md`).
3. Cloud-sync feasibility assessment if demand appears (D-011 gate —
   would also reopen the Option B network question).

## Not priorities now (do not start)

- Any application implementation — requires explicit owner authorisation
  and a development repository (D-002, amended).
- Domain purchase, paid services, Play Store registration — explicit
  owner permission and budget required.
- Cloud synchronisation infrastructure — future capability, separate
  assessment.
