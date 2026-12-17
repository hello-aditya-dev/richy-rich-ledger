# PENDING_DECISIONS.md

> Decisions that require the **owner's explicit authorisation**. No agent may
> resolve these unilaterally. After the owner answers, record the outcome in
> `DECISIONS.md` (change status from *proposed* to *approved* or *rejected*)
> and remove or update the entry here.

| # | Question | Options | Why it matters | How to resolve |
| --- | --- | --- | --- | --- |
| 1 | Is **FOMO** (the design reference) the app at `fomo.family`? | Confirm `fomo.family`; or name the exact product/URL | The design reference audit (Stage C) is written against this candidate; the wrong product would misdirect the design system | Reply in chat or edit this file |
| 2 | Approve the framework recommendation? (D-007) | Kotlin + Jetpack Compose (recommended); Flutter (runner-up); React Native | Gates Phase 1 closure, the entire application structure and the implementation sequence | Review `docs/architecture/TECHNOLOGY_DECISIONS.md`, then approve one |
| 3 | Licensing position? (D-004) | Remain all rights reserved (recommended); or a specific licence | A public commercial repo; adding any licence changes legal rights to the material | Review `LICENSE_DECISION.md`, then decide |
| 4 | Pricing hypotheses to pursue validation? (D-010) | ₹499/year Pro, ₹999 lifetime founder, free core; or adjusted numbers | Free/pro split shapes the feature catalogue's free-vs-paid labels and the MVP scope | Review `docs/business/PRICING_STRATEGY.md`, then confirm or adjust |
| 5 | When to start implementation? | Authorise Phase 3 (accounting engine foundation) or keep planning | The planning phase is complete as a blueprint; implementation needs explicit authorisation and a development repository | Owner statement |
| 6 | Cloud sync posture? (D-011) | Confirm sync stays future/optional; or prioritise earlier | Affects data architecture constraints and cost model | Review `docs/architecture/SYNCHRONISATION_PLAN.md` |
| 7 | Professional legal review before launch? | Engage a professional (CA/lawyer) for DPDP, GST, consumer-law specifics | The repository distinguishes researched obligations from recommendations; commercial launch decisions need professional advice | Owner statement |

## Rules

1. A proposal is never "approved" by silence, inference or repeated
   discussion — only by an explicit owner statement (chat instruction or a
   commit/issue comment by the owner).
2. If an owner instruction conflicts with an approved decision, explain the
   conflict first, then update `DECISIONS.md` after authorisation.
3. Keep this file short: resolved items move out into `DECISIONS.md` entries.
