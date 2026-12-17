# PENDING_DECISIONS.md

> Decisions that require the **owner's explicit authorisation**. No agent may
> resolve these unilaterally. After the owner answers, record the outcome in
> `DECISIONS.md` (change status from *proposed* to *approved* or *rejected*)
> and remove or update the entry here.

| # | Question | Options | Why it matters | How to resolve |
| --- | --- | --- | --- | --- |
| 1 | Is **FOMO** (the design reference) the app at `fomo.family`? | Confirm `fomo.family`; or name the exact product/URL | The design reference audit is written against this candidate; the wrong product would misdirect the design system. Evidence strengthened by live re-verification on 2026-12-17 (SRC-019) | Reply in chat or edit this file |
| 2 | Approve the framework recommendation? (D-007/PENDING-3) — **implemented as Kotlin + Jetpack Compose per the owner's begin-implementation directive** (S-003); formal ratification invited | Kotlin + Jetpack Compose (recommended); Flutter (runner-up); React Native | Gates Phase 1 closure, the entire application structure and the implementation sequence | Review `docs/architecture/TECHNOLOGY_DECISIONS.md`, then approve one |
| 3 | **Ratify the network architecture? (D-014/PENDING-1)** — **Option A implemented as directed** (S-003: the manifest declares no network permission, CI audits it); formal ratification invited | Option A: no INTERNET permission, browser checkout + offline licence keys (recommended); Option B: declared, controlled network | The Phase 0.1 audit found the v1 posture impossible; this decision shapes the permission set, payment flow, backup UX and update path | Review `docs/architecture/OFFLINE_FIRST_ARCHITECTURE.md` § 2, then ratify |
| 4 | Loan accounts in the MVP or P1? (D-016/PENDING-2) | P1 (audit recommendation — MVP already exercises liabilities via credit cards); or promote to MVP | Resolves the v1 P0/P1 contradiction; the engine and schema already support loans either way | Review `docs/product/PRODUCT_REQUIREMENTS.md` ACC-07 |
| 5 | Licensing position? (D-004) | Remain all rights reserved (recommended); or a specific licence | A public commercial repo; adding any licence changes legal rights to the material | Review `LICENSE_DECISION.md`, then decide |
| 6 | Pricing hypotheses to pursue validation? (D-010) | ₹499/year Pro, ₹999 lifetime founder, free core; or adjusted numbers | Free/pro split shapes the feature catalogue's free-vs-paid labels and the MVP scope | Review `docs/business/PRICING_STRATEGY.md`, then confirm or adjust |
| 7 | ~~When to start implementation?~~ **RESOLVED 2026-12-17** (owner chat directive; D-017) | — | Implementation began (session S-003; dev repo `richy-rich-app`) | Moved to `DECISIONS.md` D-017 |
| 8 | Cloud sync posture? (D-011) | Confirm sync stays future/optional; or prioritise earlier | Affects data architecture constraints and cost model; would also force the Option B question | Review `docs/architecture/SYNCHRONISATION_PLAN.md` |
| 9 | Professional legal review before launch? | Engage a professional (CA/lawyer) for DPDP, GST, consumer-law specifics | The repository separates researched obligations from recommendations; commercial launch decisions need professional advice. The DPDP operating duties commence mid-May 2027 — schedule accordingly | Owner statement |

## Rules

1. A proposal is never "approved" by silence, inference or repeated
   discussion — only by an explicit owner statement (chat instruction or a
   commit/issue comment by the owner).
2. If an owner instruction conflicts with an approved decision, explain
   the conflict first, then update `DECISIONS.md` after authorisation.
3. Keep this file short: resolved items move out into `DECISIONS.md` entries.

## Note on the Phase 0.1 push (resolved — housekeeping remains)

The Phase 0.1 session initially closed without pushing (no authenticated
GitHub access in the sandbox; the directive forbids requesting tokens in
chat). The owner subsequently supplied a reauthorised credential in
chat; the commits were pushed with it **once** — never stored anywhere —
and the remote was verified (`git ls-remote` == local HEAD at `d821a2a`).
Because the credential was shared in plaintext chat, it should now be
revoked or rotated; no future session may reuse it. Exact state:
`HANDOFF.md` § 10.
