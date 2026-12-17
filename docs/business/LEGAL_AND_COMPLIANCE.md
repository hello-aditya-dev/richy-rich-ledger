# LEGAL_AND_COMPLIANCE.md

> India-focused legal and compliance research for Richy Rich. **This is
> researched orientation, not legal advice** — commercial decisions
> require a qualified professional (pending decision 7). Sources cited by
> SRC ID; access dates 2026-12-17.

## 1. Privacy — DPDP Act 2023 and DPDP Rules 2025

- **What applies:** the Digital Personal Data Protection Act, 2023 governs
  digital personal data processed in India. The **DPDP Rules, 2025 were
  notified on 14 November 2025** (SRC-012 MeitY page, SRC-013 PIB), and per
  legal analysis the substantive provisions of the Act and Rules come into
  force **18 months later, on 14 May 2027** (SRC-014 — snippet-verified,
  re-confirm with counsel).
- **Richy Rich's position (by design):** the MVP processes personal data
  **locally on the user's device** — no accounts, no cloud, no telemetry
  by default. Local-only processing dramatically narrows the compliance
  surface, but does not zero it (e.g. consent for optional opt-in crash
  reporting; support emails; the future website/payments).
- **Concrete commitments (built into plans):** privacy-by-design (the
  offline-first architecture is the privacy architecture), purpose
  limitation on any collected data, breach-readiness, clear consent
  language on the website at Phase 11, data export and deletion paths
  (free export = the right to leave).
- **Rule for every phase:** when the sync/cloud assessment or payments go
  live, DPDP obligations are re-reviewed with counsel **before** launch
  (D-011 gate; `../architecture/SYNCHRONISATION_PLAN.md` § 4).

## 2. Consumer protection

- Honest marketing claims (no fake reviews — self-imposed; no misleading
  pricing), a clear refund policy (14-day pro-rated, `MONETISATION.md`),
  and the guarantees (free core, export forever) stated publicly — these
  are both ethics and consumer-protection hygiene.
- Terms of use and a plain-language privacy notice for the website and
  the app are Phase 11 deliverables (drafted, then counsel-reviewed).

## 3. Tax and business obligations (India — professional advice required)

- Selling a paid app creates GST considerations for the owner's business
  entity (software services are generally 18% GST — this is common
  knowledge to **verify with a CA**); registration thresholds and
  composition options depend on the owner's aggregate turnover and
  entity structure.
- Income from the product is taxable per the owner's entity type
  (individual/sole proprietorship/company) — a CA should set this up
  before the first rupee is collected (Phase L2 prerequisite).
- Razorpay, as the payment processor, applies GST on its fees (SRC-006)
  and issues compliant invoices for those fees.

## 4. Payment processing

- Razorpay KYC/business verification will be required at Phase L2; the
  owner's business documentation must be ready.
- Subscription billing disclosures (renewal terms, cancel path) are part
  of checkout UX and consumer-law hygiene.

## 5. Software distribution (direct APK)

- No app-store policies bind the direct channel, but Google's sideload
  friction (restricted settings on Android 13+ — SRC-004) shapes user
  guidance, and the app must still respect Android security norms to keep
  trust.
- Third-party licences of any libraries must be shipped with the app
  (`../features/SETTINGS.md` about screen) — an attribution file is a
  licence-compliance requirement, not a courtesy.

## 6. International (deferred)

If/when international distribution begins: local consumer law, VAT/GST
variants, and privacy regimes per market get their own review — the
architecture is i18n-ready by design, but **legal readiness is deliberate
work, not a side effect** (OQ-07).

## 7. Standing disclaimer

This document maps the terrain from official and credible sources
(cited); it is **not legal advice**. Engage a qualified professional
(pending decision 7) before Phase L2 commercial launch. Unverified items
are labelled above; nothing here should be treated as professional
confirmation.
