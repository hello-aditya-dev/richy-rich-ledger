# CURRENT_PRIORITIES.md

> Ordered priorities right now. Updated at every checkpoint. Pair with
> `docs/context/PENDING_DECISIONS.md` — nothing listed as "owner decision"
> there may be decided by an agent.

## 1 — Complete the foundation directive (session S-001)

Ordered by stage; each stage ends with a verified commit:

1. **Stage B:** product specification — `docs/product/` (vision,
   requirements, audience, personas, journeys, competitor analysis), then
   feature catalogue, MVP scope, roadmap, success metrics and the 16
   per-feature documents in `docs/features/`.
2. **Stage C:** design research and design system — `docs/design/`
   (reference audit of Pump.fun and FOMO, philosophy, visual identity,
   design system plan, information architecture, navigation, interaction,
   accessibility, animation).
3. **Stage D:** architecture — `docs/architecture/` (system, technology
   decisions, data architecture, database schema, accounting engine with the
   mandatory worked examples, transaction lifecycle, offline-first, backup,
   security, synchronisation, API, application structure).
4. **Stage E:** engineering and business — `docs/engineering/` and
   `docs/business/`.
5. **Stage F:** full audit — run `python scripts/check_docs.py`, fix every
   issue, verify internal links and consistency, update the context files,
   final verified commit.

## 2 — Owner decisions that unlock the next phase

Answer the questions in `docs/context/PENDING_DECISIONS.md`:

1. Confirm the FOMO reference identity (`fomo.family`?).
2. Approve or reject the framework recommendation (D-007).
3. Licence position (D-004).
4. Pricing validation approach (D-010).

## 3 — After approvals (Phase 1 → Phase 2 preview)

- Convert `docs/engineering/IMPLEMENTATION_SEQUENCE.md` into the concrete
  build plan for the accounting engine core.
- Validate the design direction with static mockups before writing UI code.
- Set up the future development repository and CI (separate from this
  planning repository).

## Not priorities now (do not start)

- Any application implementation — prohibited until the owner authorises
  the implementation phase (D-002).
- Domain purchase, paid services, Play Store registration — all require
  explicit owner permission and budget.
- Cloud synchronisation infrastructure — future capability, separate
  assessment.
