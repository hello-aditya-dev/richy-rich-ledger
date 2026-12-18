# LEGAL_AND_COMPLIANCE.md

> India-focused legal and compliance research for Richy Rich. **This is
> researched orientation, not legal advice** — commercial decisions require
> a qualified professional (pending decision 7). Sources cited by SRC ID;
> Phase 0.1 re-verification performed 2026-12-17 (sources SRC-020..024).
> The directive requires separating **confirmed requirements**, **good
> practices**, **assumptions** and **questions for professionals** — that
> separation is § 1 of this document.

## 1. Status separation (what is confirmed vs what needs a professional)

| Category | Item | Basis |
| --- | --- | --- |
| **Confirmed (official sources)** | DPDP Act 2023 governs digital personal data processed in India | The Act itself |
| **Confirmed** | DPDP Rules 2025 notified mid-November 2025 (gazette date 13 Nov 2025 per LiveLaw; MeitY/PIB publication dated 14 Nov 2025 — a one-day discrepancy across sources; exact date to be confirmed with counsel) | SRC-012/013, SRC-020 |
| **Confirmed (multiple legal analyses; consistent)** | Commencement is **phased**: (a) commencement provisions + Rules 1, 2, 17–21 immediate at notification; (b) **Rule 4 (Consent Manager registration) at 12 months — 13 November 2026, already in force today**; (c) the main operating duties (Rules 3, 5–16, 22, 23 — notice, consent, security safeguards, breach reporting, retention) at 18 months — **mid-May 2027** (sources split between 13 and 14 May 2027) | SRC-021, SRC-022, SRC-020 |
| **Confirmed (reporting, Aug 2026)** | The Data Protection Board is established in law but was **not yet operational** as of August 2026 | SRC-020 |
| **Confirmed (published rate schedules)** | GST on software/SaaS-type digital services is commonly 18% | SRC-023, SRC-024 |
| **Good practice** | Privacy-by-design, local-first processing, plain-language notices, honest refund policy, published guarantees | Industry practice + DPDP philosophy |
| **Assumption** | Richy Rich's MVP app (local-only, no account, no telemetry, no INTERNET permission) processes personal data only on-device, keeping it outside most DPDP operating duties until the website/payments go live | Architecture (Option A) + legal readings; **confirm with counsel** |
| **Assumption** | Direct-APK distribution itself triggers no licensing requirement in India | Commonly accepted; **confirm with counsel** |
| **Question for a Chartered Accountant** | GST registration thresholds and composition for the owner's entity; treatment of app-subscription revenue (place of supply, export treatment if any); invoicing obligations; income-tax treatment by entity type | Before the first rupee is collected |
| **Question for a lawyer** | Exact DPDP commencement dates for the compliance calendar; whether the future website + payment flow makes Richy Rich a Data Fiduciary with notice/consent/breach duties and by which date; consumer-protection review of the website and refund disclosures (Consumer Protection Act 2019 + e-commerce rules apply to the future website); terms-of-use drafting | Before Phase 11 (website + payments) |

## 2. Privacy — DPDP Act 2023 and DPDP Rules 2025 (re-verified)

- **Timeline (corrected in Phase 0.1):** Rules notified mid-November 2025;
  commencement is **phased** — Rule 4 (Consent Managers) already applies
  since 13 November 2026; the operating duties (notice, security
  safeguards, breach reporting, retention, DPO-related obligations)
  commence mid-May 2027. The v1 claim of a single "14 May 2027" switch-on
  was an over-simplification (finding F-020): the compliance calendar
  must use the phased dates, and the exact day (13 vs 14) is flagged for
  counsel confirmation.
- **Richy Rich's position (by design):** the MVP app processes personal
  data **locally on the user's device** — no accounts, no cloud, no
  telemetry, and no INTERNET permission at all (Option A). Local-only
  processing dramatically narrows the compliance surface. The future
  website and payment flow (Phase 11) **will** make the business a Data
  Fiduciary for whatever it collects there (emails if volunteered, order
  records) — notice, purpose limitation, breach readiness and data
  deletion paths must exist before that launch, i.e. before mid-May 2027
  at the latest.
- **Concrete commitments (built into plans):** privacy-by-design (the
  offline architecture is the privacy architecture), purpose limitation
  on anything collected, breach-readiness runbook for the website,
  clear consent language on the website at Phase 11, data export and
  deletion paths (free export is the right to leave; the website's
  deletion path for any collected data is defined at Phase 11).
- **Rule for every phase:** when the website, payments or (if ever)
  sync/cloud features go live, DPDP obligations are re-reviewed with
  counsel **before** launch (D-011 gate;
  `../architecture/SYNCHRONISATION_PLAN.md` § 4).

## 3. Consumer protection

- Honest marketing claims (no fake reviews — self-imposed; no misleading
  pricing), a clear refund policy (14-day pro-rated,
  `MONETISATION.md` § 3), and the guarantees (free core, export forever)
  stated publicly — both ethics and consumer-protection hygiene.
- Terms of use and a plain-language privacy notice for the website and
  app are Phase 11 deliverables (drafted, then counsel-reviewed).
- The future website's checkout must meet standard e-commerce disclosure
  expectations (pricing, renewal terms, cancellation path) — flagged
  for the lawyer review above; the licence-key model's renewal terms
  are part of checkout UX (`../architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`).

## 4. Tax and business obligations (India — professional advice required)

- Selling a paid app creates GST considerations for the owner's business
  entity; software/SaaS-type digital services are commonly taxed at 18%
  (SRC-023/024) — **the applicable classification, registration
  thresholds and composition options depend on the owner's aggregate
  turnover and entity structure: a CA must set this up before the first
  rupee is collected** (Phase L2 prerequisite).
- Income from the product is taxable per the owner's entity type
  (individual/sole proprietorship/company).
- Razorpay, as the payment processor, applies GST on its fees (SRC-006)
  and issues compliant invoices for those fees.

## 5. Payment processing

- Razorpay KYC/business verification is required at Phase L2; the
  owner's business documentation must be ready.
- The browser-checkout + signed-licence design
  (`../architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`) keeps all
  gateway secrets server-side; nothing payment-related ships in the APK.
- Renewal-billing disclosures (what the buyer gets, for how long, how to
  cancel/refund) are part of checkout UX and consumer-law hygiene.

## 6. Software distribution (direct APK)

- No app-store policies bind the direct channel, but Google's sideload
  friction (restricted settings on Android 13+ — SRC-004) shapes user
  guidance, and the app must still respect Android security norms to keep
  trust.
- Third-party licences of any libraries ship with the app
  (`../features/SETTINGS.md` about screen) — an attribution file is a
  licence-compliance requirement, not a courtesy.

## 7. International (deferred)

If/when international distribution begins: local consumer law, VAT/GST
variants, and privacy regimes per market get their own review — the
architecture is i18n-ready by design, but **legal readiness is deliberate
work, not a side effect** (OQ-07).

## 8. Standing disclaimer

This document maps the terrain from official and credible sources
(cited); it is **not legal advice**. Engage a qualified professional
(pending decision 7) before Phase L2 commercial launch. Unverified items
are labelled; nothing here should be treated as professional
confirmation.
