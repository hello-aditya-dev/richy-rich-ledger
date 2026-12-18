# TARGET_AUDIENCE.md

> Who Richy Rich is initially for, and why this audience is the right first
> market. See `USER_PERSONAS.md` for the concrete personas.

## Primary segments (initial focus, from the owner directive)

1. **Meticulous self-trackers** — individuals who record (or want to record)
   every rupee, and who are currently doing it in spreadsheets, dated apps
   or notebooks. They care about correctness, history and export.
2. **Multi-account money managers** — people with several bank accounts,
   cards and wallets who need transfers and per-account ledgers to make
   sense of their money.
3. **Freelancers and independent professionals** — irregular income, cash
   and digital payments mixed, a need to separate personal and business-ish
   flows with tags and clean reports.
4. **Cash + digital users** — India's reality: cash spending alongside UPI,
   cards and wallets. They need all of it in one ledger.
5. **Design-conscious users** — people who abandoned "powerful but ugly"
   trackers; for them, craft is a feature.

## Why these segments now

- **The gap is real (India, 2026).** The automatic SMS-reading trackers
  collapsed (Walnut folded into Axio, which pivoted to credit — SRC-017/018).
  What remains is either dated (Money Manager — powerful, dated UI),
  cloud-subscription-first (Wallet by BudgetBakers, YNAB, Goodbudget), or
  young apps still maturing (Fold, Monavio — see `COMPETITOR_ANALYSIS.md`).
- **They pay for tools that respect them.** The segment already shows
  willingness to pay abroad (YNAB ₹9,900/yr equivalent in India listings —
  SRC-011), so a polished ₹499/yr offering is credible.
- **Manual entry is the point.** This audience *wants* deliberate
  bookkeeping; automatic scraping is not the draw — privacy and control are.

## Geographic focus

- **Initial market: India.** INR base currency, ₹ pricing, Indian date and
  number formats, UPI-aware language in copy (without assuming any bank
  integration).
- **Long-term: international.** The architecture treats locale and currency
  as data, not assumptions; no feature may encode India-specific behaviour in
  the core.

## Explicitly not the initial audience

- Passive users wanting "automatic everything" with no data entry.
- Day-traders and crypto portfolio trackers (the design references
  pump.fun/fomo are visual/interaction inspiration, not product direction).
- Businesses needing invoicing, inventory or GST filing — Richy Rich is a
  personal ledger.

## Related

- `USER_PERSONAS.md` — the four personas derived from these segments.
- `COMPETITOR_ANALYSIS.md` — the market they are choosing Richy Rich from.
- `../business/GO_TO_MARKET.md` — how to reach them.
