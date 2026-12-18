# PRODUCT_VISION.md

> Part of the Richy Rich planning repository. See `README.md` for the
> documentation index. Status: approved product direction (owner directive).

## 1. Vision statement

Richy Rich is a premium personal accounting, bookkeeping and financial
record-keeping application for people who genuinely care about their
finances and want meticulous, accurate records of their money — delivered
with the design quality of an exceptional consumer product.

**Your money. Every entry. Accounted for.**

## 2. What Richy Rich must be

- **A real ledger, not a list of expenses.** Every entry lands in a balanced
  journal; running balances, account statements and reports are derived, not
  hand-maintained. The ledger is a central product feature — chronological,
  filterable, exportable, and understandable to an ordinary person without
  sacrificing sound accounting.
- **Beautiful enough to enjoy.** The experience should feel like a
  sophisticated, engineered product that people genuinely enjoy using —
  premium fintech aesthetics, exceptional typography, generous whitespace,
  dark and light themes, refined motion.
- **Private by default.** All data lives on the user's device first. No
  account required, no bank credentials, no silent cloud dependency. Export
  is a permanent right.
- **Fast to use every day.** Recording an entry takes seconds, works offline,
  and never fights the user. The everyday loop — add, glance, done — is the
  most important interaction in the product.

## 3. What Richy Rich is not (non-goals)

| Non-goal | Rationale |
| --- | --- |
| Automatic bank/SMS scraping tracker | Privacy, reliability and regulatory risk; the SMS-tracker category has collapsed in India (Walnut → Axio, SRC-017/018) |
| Investment portfolio tracker | Out of initial scope; may be revisited post-MVP |
| Tax filing tool | Out of initial scope; export formats keep the door open |
| A bank, lending or payments product | No money movement, ever, without a separate regulatory review |
| Social network for finances | Sharing is not a goal; references (pump.fun, fomo) are for interaction and visual craft only |
| Free-for-all feature buffet | Depth over breadth: bookkeeping, clarity and craft first |

## 4. Product principles (commitments)

1. **Accounting correctness** — the books always balance; authoritative money
   values are never floating-point; every mutation preserves accounting
   invariants.
2. **Exceptional UI/UX** — design that respects the user's intelligence and
   their data; beautiful, but never at the cost of accuracy or readability of
   numbers.
3. **Financial clarity** — the dashboard answers questions first; hierarchy
   serves comprehension.
4. **User privacy and control** — local-first storage, no required cloud
   account, no data hostage-taking: the ledger and export stay free forever.
5. **An effortless everyday experience** — the fastest path from event to
   recorded entry wins.

## 5. Market thesis (initial)

India-first. The popular automatic expense trackers built on reading
transaction SMS have withered (Walnut folded into Axio, which now focuses on
credit — SRC-017/018). What remains for meticulous manual trackers is largely
dated, cluttered, or cloud-dependent software (full landscape:
`COMPETITOR_ANALYSIS.md`). Richy Rich targets the underserved audience that
*wants* to record everything deliberately and deserves beautiful tools for it.

Long-term ambition is international: architecture and design support multiple
currencies, localised dates and number formats, and translation-ready copy
from day one. The product must never assume India-specific behaviour in its
core.

## 6. Long-term picture

1. **MVP (Phases 3–6):** a complete, gorgeous, offline-first personal ledger
   for Android (direct APK), with accounts, transactions, categories, tags,
   recurring entries, search, CSV/PDF export and encrypted backup.
2. **Growth (Phases 7–9):** analytics, budgets, savings goals, multi-currency
   depth, and a Pro subscription — while the free core ledger stays free.
3. **Distribution maturity (Phase 10–11):** signed, checksummed releases from
   the product website; optional Play Store presence later if the owner
   approves.
4. **Eventually (Phase 12+):** optional, paid, end-to-end-encrypted cloud
   synchronisation and multi-device support — assessed separately for cost
   and privacy before commitment.

## 7. Related documents

- `TARGET_AUDIENCE.md` and `USER_PERSONAS.md` — who we build for.
- `PRODUCT_REQUIREMENTS.md` — requirement-level statements.
- `../design/DESIGN_PHILOSOPHY.md` — the design interpretation of this vision.
- `../architecture/ACCOUNTING_ENGINE.md` — the correctness foundation.
- `../business/BUSINESS_MODEL.md` — how the product sustains itself.
