# OPEN_QUESTIONS.md

> Questions that cannot be resolved from research alone. Each entry explains
> the question, why it matters, and the path to resolution. Items that need
> the owner's answer are mirrored in `docs/context/PENDING_DECISIONS.md`.

| # | Question | Why it matters | Path to resolution | Status |
| --- | --- | --- | --- | --- |
| OQ-01 | Is the FOMO design reference the app at `fomo.family`? | The entire design-reference audit is calibrated to this candidate; a wrong identification would misdirect the design system | Owner confirms (pending decision 1) | Open — evidence strengthened: re-verified live 2026-12-17 (SRC-003/015/016/019); only the owner's formal confirmation remains |
| OQ-02 | Which framework? Kotlin + Compose (recommended) vs Flutter vs React Native | Determines the entire application structure, testing strategy and implementation sequence | Owner approves D-007 after reviewing `docs/architecture/TECHNOLOGY_DECISIONS.md` | Open |
| OQ-03 | Licence for the public repository? | Legal reuse rights to the published material | Owner decides D-004 after reviewing `LICENSE_DECISION.md` | Open — recommendation: remain all-rights-reserved |
| OQ-04 | Are the pricing hypotheses (₹499/yr Pro, ₹999 lifetime) worth testing as-is? | Shapes free/pro feature labels and revenue scenarios | Owner decision + willingness-to-pay validation with real users (survey/beta) — no invented conversion numbers | Open |
| OQ-05 | Will cloud sync be a paid Pro feature, and what infrastructure would it require? | Lifetime plans vs recurring costs; data architecture constraints | Separate cost + security assessment after MVP (per D-011); framework: `docs/architecture/SYNCHRONISATION_PLAN.md` | Deferred |
| OQ-06 | How should Richy Rich be discovered in India pre-Play-Store? | Direct-APK distribution has no store search; acquisition needs channels | Go-to-market plan experiments: `docs/business/GO_TO_MARKET.md` | Open — hypotheses defined, untested |
| OQ-07 | Professional legal review (DPDP obligations, GST registration/treatment, consumer protection, refund policy)? | The repository documents researched obligations and good practice; commercial commitments need a qualified professional | Owner engages a professional before commercial launch (pending decision 7) | Open |
| OQ-08 | What exact brand palette and typography will ship? | `docs/design/VISUAL_IDENTITY.md` proposes tokens; final identity deserves high-fidelity mockups and owner sign-off | Design phase (Phase 2) mockups | Open |
| OQ-09 | Should an in-app update-check mechanism call the website, GitHub Releases, or both? | Direct APK distribution needs a safe update path | Decide during `docs/engineering/APK_DISTRIBUTION.md` implementation planning | Open — options documented |
| OQ-10 | Data migration: import from Money Manager/Walnut exports? | Reduces switching cost for the target audience of meticulous trackers | Evaluate CSV shapes of the main competitors during Phase 5 planning | Deferred |

## Resolved questions

| # | Question | Resolution |
| --- | --- | --- |
| — | Is GitHub Releases viable for beta APK distribution? | Yes — files up to 2 GiB, 1000 assets per release, no bandwidth cap (SRC-005) |
| — | Do sideloaded apps face Android security restrictions? | Yes — Android 13+ restricted settings block accessibility etc. until explicitly allowed (SRC-004) |
