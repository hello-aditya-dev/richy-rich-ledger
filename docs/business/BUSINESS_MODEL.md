# BUSINESS_MODEL.md

> How Richy Rich sustains itself as a legitimate commercial product.
> Everything here separates **researched figures** (cited) from
> **assumptions** (labelled) from **aspirations**. No growth or conversion
> numbers are invented — the initial objective is to validate demand,
> acquire real users and secure the first paying customers (owner
> directive § 11).

## 1. Model: freemium with a free core that is never hostage

- **Free forever:** complete bookkeeping — accounts, entries, ledger,
  search, CSV export, local encrypted backup. This is both an ethical
  stance (D-010: never hold financial records hostage) and the growth
  engine.
- **Pro (subscription, ₹499/year hypothesis):** advanced analytics, custom
  report periods, saved filters, PDF reports, premium customisation, and
  — post-assessment — optional E2EE cloud backup and sync.
- **Lifetime Founder (₹999 hypothesis):** offered only at launch while the
  product is young; see the lifetime caution in `MONETISATION.md`.

## 2. Value proposition and positioning

**For whom:** meticulous money-trackers in India underserved by dated
trackers and expensive imports (`../product/COMPETITOR_ANALYSIS.md`).
**What:** a private, offline-first, gorgeous, accounting-grade ledger.
**Why us:** correct by construction; cash + digital parity; data freedom.

## 3. Cost structure (current, planning phase)

| Cost | Status |
| --- | --- |
| Development time | Owner/agent time; no cash outlay |
| Repository, CI, beta distribution | Free (GitHub: releases free with 2 GiB assets — SRC-005) |
| Website (Phase 11) | Static hosting at near-zero cost; custom domain deferred until owner approves spend |
| Payments | Razorpay: 2% platform fee + 18% GST on the fee per transaction (SRC-006) |
| Support | GitHub issues + email; scales with community |
| Future sync infrastructure (if approved) | **The** recurring cost that gates lifetime plans (D-011 assessment) |

The MVP has **zero server infrastructure** — the free product's marginal
cost is ~zero, which is what makes the free core honest.

## 4. Revenue scenarios (assumptions clearly labelled)

Three scenarios to validate, not promises. Inputs are explicitly
unmeasured: installs, activation, and free→Pro conversion are **unknown
until launch**; the table exists to show the *shape* of the business.

| Scenario | Story | Sensitive assumptions (to measure) |
| --- | --- | --- |
| Floor | Organic niche growth; Pro converts a small honest share | Activation ≥ 60% (hypothesis); conversion measured, not assumed |
| Base | Community-led growth via design/product quality evangelists | Retention D30 ≥ 25% (hypothesis) |
| Upside | A public endorsement moment (indie/product communities) | Treat as luck, not plan |

At ₹499/year: 200 Pro subscribers ≈ ₹99,800/year gross, **≈ ₹97,444/year
net of payment costs** (2% + 18% GST on the fee — mechanically verified in
`../../scripts/verification/business_economics.py`, SRC-006). The first
milestone per the directive is **the first paying customers**, not scale.

## 5. Retention and conversion principles

- Conversion surfaces are honest: Pro adds power, never un-locks the
  user's own data (`../design/INTERACTION_SPECIFICATION.md` § 8).
- Retention comes from the everyday loop (entry speed) and trust
  (integrity surfaces), measured by the habit metrics in
  `../product/SUCCESS_METRICS.md`.

## 6. Competitive strategy

- Price anchored below the serious competition in India (Money Manager
  ₹1,799/yr; YNAB ₹9,900/yr-equivalent; Fold ₹999/yr — SRC-011), with a
  stronger privacy story than any of them.
- Defensibility: depth (accounting-grade correctness), craft, and trust —
  not lock-in (export is free, by design).

## 7. Related

`MONETISATION.md` (tiers and payments), `PRICING_STRATEGY.md` (validation
plan), `LAUNCH_PLAN.md` and `CUSTOMER_ACQUISITION.md` (go-to-market),
`../research/SOURCE_REGISTER.md` (all cited figures).
