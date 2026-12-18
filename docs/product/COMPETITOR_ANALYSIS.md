# COMPETITOR_ANALYSIS.md

> Competitive landscape for Richy Rich's initial market (India, late 2026).
> Sources are cited by SRC ID (see `../research/SOURCE_REGISTER.md`);
> pricing facts are as published on the stated access date (2026-12-17) and
> should be re-verified before strategy decisions.

## Market thesis

Automatic SMS-reading trackers collapsed in India (Walnut folded into Axio,
which pivoted to credit — SRC-017/018). Meanwhile serious budgeting tools
imported from the US/EU are priced for those markets (YNAB's India listing is
₹9,900/year-equivalent — SRC-011). Meticulous manual trackers are left with
dated UIs or expensive imports. Richy Rich enters as the **premium, private,
offline-first manual ledger** with pricing anchored to the Indian market.

## India-focused landscape

| Competitor | Model & pricing (accessed 2026-12-17) | Strengths | Weaknesses → our opening |
| --- | --- | --- | --- |
| **axio** (ex-Walnut) | Free app; credit-focused (SRC-011/017/018) | Brand recognition from the Walnut era | The tracking experience users loved is no longer the focus → serve abandoned meticulous trackers |
| **Money Manager** (Realbyte) | ₹219/mo, ₹1,799/yr India listing (SRC-011) | Deep manual bookkeeping; multi-currency; battle-tested | Dated UI/UX; corrections and audit trail weak → craft + correctable history |
| **Fold** | FoldPlus ₹349/mo, ₹799/qtr, ₹999/yr; lifetime ₹24,999 (SRC-011) | Account Aggregator framework for bank data | Depends on AA coverage; not for cash-first users; heavy lifetime price → cash+manual depth |
| **Jupiter** | Free with account features (SRC-011) | Federal Bank integration, UPI flows | A banking app, not a bookkeeping system for cash/wallets → be the ledger banks won't build |
| **Goodbudget** | Free tier; premium $80/yr (SRC-011) | Envelope budgeting discipline | US-bank sync; USD pricing; dated design → local pricing and modern craft |
| **YNAB** | $109/yr ($14.99/mo) — SRC-007; ₹9,900/yr-equivalent India listing (SRC-011) | Best-in-class method and education | Expensive for India; no Indian bank support; methodology overhead → simplicity-first |
| **Monavio** | $36–84/yr tiers (SRC-011) | Statement-import (PDF/CSV) with AI categorisation | Requires statements; USD pricing; new | 

## International references (pattern sources)

- **Wallet by BudgetBakers, Spendee, Money Lover, Toshl Finance** —
  cloud-subscription personal finance apps; establish that users pay for
  premium trackers; frequently weak on cash-first, offline-first use and on
  audit-grade history.
- **Actual Budget, Cashew (open source), Firefly III** — prove demand for
  local-first/self-hosted ledgers, but are enthusiast tools (setup burden),
  not consumer products.
- **1Money** — simple, fast, ad-supported tracker; shows demand for a clean
  single-purpose app, but shallow bookkeeping (no real ledger).

## Where Richy Rich differentiates

1. **Correct by construction** — double-entry core (D-005) with an
   immutable, correctable history; competitors typically mutate rows and
   lose the story.
2. **Cash + digital parity** — cash accounts, wallets, UPI-aware language,
   offline-first.
3. **Premium craft** — design quality as a feature (references audited in
   `../design/DESIGN_REFERENCE_AUDIT.md`), not a coat of paint.
4. **Privacy and ownership** — local-first, no account, export free forever
   (D-010); most competitors gate export or push cloud accounts.
5. **Indian-market pricing** — ₹499/yr hypothesis undercuts Money Manager's
   India listing and YNAB by an order of magnitude (pricing analysis:
   `../business/PRICING_STRATEGY.md`).

## Threats to respect

- Fold/AA-based apps improving manual entry alongside automated flows.
- A big Indian fintech shipping a beautiful manual ledger inside its app.
- Open-source tools becoming consumer-friendly.
- Response: depth and trust — an accounting-grade, gorgeous, private
  ledger is a defensible niche the mass players have ignored.

## Verification honesty

- Pricing figures come from the cited pages as of 2026-12-17; India store
  prices fluctuate and should be re-checked before final pricing decisions
  (tracked in `../research/OPEN_QUESTIONS.md` OQ-04).
- Feature characterisations rely on public listings and the cited market
  overview (SRC-011, published by a competitor — market-snapshot reliability,
  not endorsement).
