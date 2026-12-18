# USER_PERSONAS.md

> Four personas derived from the target segments (`TARGET_AUDIENCE.md`).
> Names and details are archetypes, not real people; every design decision
> should name which persona it serves.

## Persona 1 — Mihir, the meticulous tracker

- **Archetype:** 32, product manager in Bengaluru; salary + RSUs; savings,
  salary, credit card and a UPI-linked wallet; Excel power user.
- **Goals:** every rupee recorded within a day of spending; knows his true
  monthly burn; year-over-year comparisons; clean CSV exports for his
  spreadsheets.
- **Pain points today:** spreadsheet discipline breaks on mobile; existing
  apps "lose" edits or make corrections painful; no proper handling of
  credit-card cycles; cluttered, dated UIs.
- **Needs from Richy Rich:** fast entry, editable history with an audit
  trail, credit-card handling done right, per-account ledgers, trustworthy
  exports.
- **Success looks like:** "I closed my books for the month in five minutes."
- **Primary features:** ledger, transactions, search/filters, export,
  recurring salary/rent.

## Persona 2 — Fatima, the freelancer

- **Archetype:** 27, freelance designer in Jaipur; irregular income across
  three payment methods; mixes personal and client-project expenses.
- **Goals:** know exactly how much she earned vs spent per project; keep
  personal money and project costs separable without two apps; never lose a
  receipt.
- **Pain points:** client reimbursements (refunds) are painful to model;
  business apps are built for GST-filers, not her.
- **Needs from Richy Rich:** tags for projects, refunds and reversals,
  attachments for receipts, split payments, per-client payee history.
- **Success looks like:** "Project bill and reimbursement proof, one screen."
- **Primary features:** tags, refunds, attachments, reports.

## Persona 3 — Divya, the cash-and-digital organiser

- **Archetype:** 38, teacher in Pune; salary in bank; significant cash
  spending alongside UPI; keeps a small cash "float".
- **Goals:** know how much cash is in hand at any moment; see where digital
  vs cash money goes; plan household budgets with her partner.
- **Pain points:** most apps treat cash as an afterthought; transfers
  between her own accounts inflate "expenses" in other apps.
- **Needs from Richy Rich:** cash account as a first-class citizen,
  transfers that don't count as spending, simple budgeting, household
  sharing without a cloud account (export/import).
- **Success looks like:** "Cash in hand matches the app, always."
- **Primary features:** accounts, transfers, budgeting, dashboard.

## Persona 4 — Dev, the design-first adopter

- **Archetype:** 22, final-year student in Mumbai; limited income, but a
  keen eye for software; tries every new app; evangelises the good ones.
- **Goals:** one beautiful place for allowance, freelance gigs and spend;
  dark mode; feels good to open.
- **Pain points:** ugly trackers kill his habit; subscription walls before
  he sees value; ads.
- **Needs from Richy Rich:** exceptional UI, instant onboarding, free core
  that respects him, data export so he can leave (which is why he stays).
- **Success looks like:** "I actually enjoy logging my expenses."
- **Primary features:** dashboard, visual identity, fast entry, themes.

## How personas map to priorities

| Persona | Drives these decisions |
| --- | --- |
| Mihir | Ledger correctness, edit/void audit trail, CSV export, credit cards |
| Fatima | Tags, refunds, attachments, per-payee history |
| Divya | Cash accounts, transfers, budgets, household export/import |
| Dev | Design system, onboarding, free tier, themes |

## Related

- `USER_JOURNEYS.md` — journeys built on these personas.
- `../design/INFORMATION_ARCHITECTURE.md` — the screens they will use.
- `MVP_SCOPE.md` — which of their needs the MVP satisfies.
