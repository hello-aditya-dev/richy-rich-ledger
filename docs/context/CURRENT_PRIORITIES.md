# CURRENT_PRIORITIES.md

> Ordered priorities right now. Updated at every checkpoint. Pair with
> `docs/context/PENDING_DECISIONS.md` — nothing listed as "owner decision"
> there may be decided by an agent.

## 1 — Owner decisions (unlock Phase 1)

From `docs/context/PENDING_DECISIONS.md`, in impact order:

1. Confirm the FOMO reference identity (`fomo.family`?) — affects the
   design audit's final wording.
2. Approve or reject the framework recommendation: Kotlin + Jetpack
   Compose (D-007) — gates the entire implementation sequence.
3. Licence position (D-004) — recommended: remain all-rights-reserved.
4. Pricing validation approach (D-010).
5. Authorise when implementation starts (pending decision 5).

## 2 — Next session work (once decisions are recorded)

1. Execute `docs/context/CONTEXT_RECOVERY.md`; record the owner's answers
   in `DECISIONS.md`; update this file, `PROJECT_STATE.md` and
   `HANDOFF.md`; commit, push, verify. Phase 1 closes.
2. Phase 2 (design): high-fidelity mockups of the five key screens in
   both themes from `../design/VISUAL_IDENTITY.md`; contrast audit; owner
   sign-off on tokens (OQ-08).
3. Phase 3 preparation: create the development repository (separate from
   this planning repository) and seed it per
   `../engineering/DEVELOPMENT_PREREQUISITES.md` and
   `../engineering/IMPLEMENTATION_SEQUENCE.md` — the worked-example test
   suite (`../architecture/ACCOUNTING_ENGINE.md` § 9) comes first.

## 3 — Post-beta (later, in order)

1. Willingness-to-pay validation with real users (no invented numbers —
   `../business/PRICING_STRATEGY.md` § 3).
2. Professional legal review before any commercial launch (OQ-07).
3. Cloud-sync feasibility assessment if demand appears (D-011 gate).

## Not priorities now (do not start)

- Any application implementation — requires explicit owner authorisation
  and a development repository (D-002).
- Domain purchase, paid services, Play Store registration — explicit
  owner permission and budget required.
- Cloud synchronisation infrastructure — future capability, separate
  assessment.
