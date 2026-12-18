# MONETISATION.md

> The free/pro feature split, payment processing and the guarantees that
> make the paywall trustworthy. Pricing validation lives in
> `PRICING_STRATEGY.md`; the tier hypotheses are owner-provided, not
> validated market numbers (pending decision 4).

## 1. The non-negotiable guarantees (product law, D-010)

1. The ledger is free forever — every account, every entry, full history.
2. Export is free forever — CSV of everything, always.
3. Local encrypted backup and restore are free forever.
4. Pro adds **power and convenience, never access to one's own data**.
5. No ads, no data selling, no "anonymous" telemetry without opt-in.

These guarantees are stated in onboarding, on the website and in the
app's Pro surface — trust is the conversion strategy.

## 2. Feature split

| Capability | Free | Pro (₹499/yr hypothesis) |
| --- | --- | --- |
| Accounts, transactions, splits, transfers, void/refund | Full | Full |
| Ledger, filters, search | Full | Full + saved filters |
| CSV export, local backup/restore | Full | Full |
| Dashboard, month summary, basic trends | Full | Full |
| Advanced analytics (YoY, custom periods, heatmaps) | — | Yes |
| PDF reports and statements | — | Yes |
| Premium customisation (themes, icons) | — | Yes |
| E2EE cloud backup/sync (post-assessment) | — | Yes (if built) |

## 3. Payment processing (researched + designed)

- **Razorpay** (India-appropriate): flat 2% platform fee per successful
  transaction (UPI carries zero MDR; fee is platform-level), + **18% GST
  on the fee**, T+2 settlement (SRC-006, accessed 2026-12-17). On ₹499:
  ≈ ₹11.78 in fees (net ≈ ₹487.22); on ₹999: ≈ ₹23.58 (net ≈ ₹975.42).
- **Checkout happens in the browser, not in the app.** The app declares
  no INTERNET permission (Option A,
  `../architecture/OFFLINE_FIRST_ARCHITECTURE.md`); the website runs the
  UPI-first checkout, and proof of payment returns as an
  **offline-verified, Ed25519-signed licence key** the user types or
  scans in — the full lifecycle design (renewal, restore, device
  change, refund, revocation, key rotation, clock tolerance):
  `../architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`.
- **Renewals:** the MVP model is an **annual pass** with a local renewal
  reminder (auto-renewing mandates are deferred — they need network in
  the app). A Pro lapse **pauses Pro views, never data** (journey J7).
- **Refund policy:** honest and boring — pro-rated within 14 days;
  refunded order ids are published on the signed revocation list
  (`PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md` § 6).

## 4. Lifetime Founder plan — the caution

₹999 once (hypothesis) buys Pro forever. The danger: if E2EE cloud sync
later ships with per-user recurring server costs, lifetime members consume
those costs forever. Policy:

- Lifetime is offered **only while the product has zero server costs**
  (a founder gesture), is explicitly capped (e.g. first 500), and is
  labelled as founding-era.
- If sync ships later, lifetime members receive it only if the unit
  economics are proven sustainable; otherwise lifetime covers the local
  app, and sync is a separate add-on. This is stated plainly at
  purchase time — no asterisks later.

## 5. Conversion surfaces (design law)

- One calm Pro surface per feature boundary; a single screen explaining
  value + the guarantees; no modal walls, no navigation traps, no
  countdown timers (`../design/INTERACTION_SPECIFICATION.md` § 8).
- A free user's experience must be complete bookkeeping — the upgrade
  buys *more*, never *less pain removed*.

## 6. What would invalidate this model

- Measured willingness to pay near zero → reconsider Pro scope/pricing
  with real data (OQ-04).
- Server-cost reality after a sync decision → re-model tiers
  (D-011 gate).
