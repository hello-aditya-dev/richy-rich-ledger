# PRICING_STRATEGY.md

> Pricing hypotheses, the researched landscape they sit in, and the
> validation plan. All competitor prices were published figures accessed
> 2026-12-17 (re-verify before final decisions — OQ-04).

## 1. Hypotheses (owner-provided; explicitly not final)

| Tier | Price (hypothesis) | Notes |
| --- | --- | --- |
| Free | ₹0 | Full core forever (D-010) |
| Pro | ₹499 / year | ~₹42/month equivalent |
| Lifetime Founder | ₹999 once | Launch-window only, capped; see `MONETISATION.md` § 4 |

## 2. The researched landscape (India, accessed 2026-12-17)

| Competitor | Published price | Source |
| --- | --- | --- |
| Money Manager (Realbyte) | ₹219/month, ₹1,799/year | SRC-011 |
| Fold (FoldPlus) | ₹999/year; lifetime ₹24,999 | SRC-011 |
| YNAB | $109/year (₹9,900/year-equivalent India listing) | SRC-007, SRC-011 |
| Goodbudget | $80/year | SRC-011 |
| Monavio | $36–84/year | SRC-011 |

Observations (clearly separated from the facts above):

- ₹499/year undercuts every serious competitor's subscription while
  offering a stronger privacy/correctness story — deliberate positioning,
  not a race to the bottom (the free tier already anchors value).
- Indian pricing sensitivity suggests annual-billing framing (₹499/year,
  "less than ₹10/week") over monthly plans at launch; monthly can be
  added later if users ask.
- The ₹999 lifetime is dramatically below Fold's ₹24,999 — it is a
  founder-loyalty gesture, not a comparable product decision.

## 3. Willingness-to-pay validation (the honest path)

The directive forbids inventing conversion rates; these are the methods to
actually learn them:

1. **Beta cohort interviews** (10–20 meticulous trackers from the target
   segments) — what would they pay, what for, what offends them.
2. **Launch-window A/B on the Pro surface** — copy/value framing, not
   price bait-and-switch.
3. **Measure, then decide:** activation, D30 retention, free→Pro
   conversion, refund rate (`../product/SUCCESS_METRICS.md`).
4. **Decision points:** if conversion is materially below expectation,
   test tier scope (more in Pro) before testing price.

## 4. Constraints on any future change

- Existing subscribers' terms are honoured (price rises apply to new
  subscriptions; grandfathering is the default policy).
- The guarantees (`MONETISATION.md` § 1) are never traded for revenue.
- Payment costs are mechanically verified: Razorpay 2% + 18% GST on the
  fee = **₹11.78 on ₹499 (₹487.22 net) and ₹23.58 on ₹999 (₹975.42 net),
  an effective 2.36%** — recomputed in
  `../../scripts/verification/business_economics.py` (Phase 0.1); any
  price change re-runs that arithmetic. The zero-server cost structure
  (static site + gateway + serverless licence signer) absorbs this
  without change: the fees do not alter the hypotheses' viability.

## 5. What this is not

This document does not claim ₹499 is validated — it is the hypothesis the
launch will test, with the validation plan above and the owner's
decision (pending decision 4) recorded before activation.
