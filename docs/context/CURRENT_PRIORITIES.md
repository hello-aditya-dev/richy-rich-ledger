# CURRENT_PRIORITIES.md

> Ordered priorities right now. Updated at every checkpoint. Pair with
> `docs/context/PENDING_DECISIONS.md` — nothing listed as "owner decision"
> there may be decided by an agent.

## 0 — Push the Phase 0.1 commits (logistics, before anything)

The Phase 0.1 session could not push from its sandbox (no authenticated
GitHub access; tokens may not be pasted into chat). All commits are
local on `main`, verified by the harness and the docs checker. **The
owner runs `git push origin main` from this machine** (or re-runs with an
authenticated integration) — then verify the remote HEAD matches
`HANDOFF.md` § 10.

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
