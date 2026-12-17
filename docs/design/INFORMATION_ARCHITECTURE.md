# INFORMATION_ARCHITECTURE.md

> The screens of Richy Rich, their hierarchy, and how they relate. Design
> planning only. The MVP set matches `../product/MVP_SCOPE.md`; Pro
> surfaces are marked.

## Screen inventory

| # | Screen | MVP | Purpose |
| --- | --- | --- | --- |
| 1 | Dashboard (home) | Yes | Balances, net worth, month summary, pending confirmations, recent activity |
| 2 | Ledger (all accounts) | Yes | Chronological register, running balances, filters |
| 3 | Ledger (per account) | Yes (basic) | Same register scoped to one account |
| 4 | Entry sheet (add/edit) | Yes | The hero flow: income/expense/transfer, splits |
| 5 | Transaction detail | Yes | Plain-language journal view; refund/void/reverse actions |
| 6 | Accounts hub | Yes | List, create, edit, archive accounts |
| 7 | Account detail | Yes | Account ledger + metadata + actions |
| 8 | Search results | Yes | Global search surface |
| 9 | Settings root | Yes | Six groups per `../features/SETTINGS.md` |
| 10 | Backup & restore | Yes | Create, schedule, verify, restore |
| 11 | Insights | P1 | Trends, comparisons (Pro surfaces within) |
| 12 | Budgets | P2 | Budget list, creation, progress |
| 13 | Goals | P2 | Savings goals |
| 14 | Reports / statements | P2 (Pro) | Period statements, PDF |
| 15 | Onboarding steps | Yes | Currency, theme, first account, opening balance, lock |
| 16 | Security setup | Yes | PIN/pattern + biometric |
| 17 | Integrity self-check | P1 | Verification report surface |

## Hierarchy (sitemap)

```mermaid
flowchart TD
    Splash[Splash / unlock] --> Home[Dashboard]
    Home --> LedgerAll[Ledger — all accounts]
    Home --> AccHub[Accounts hub]
    Home --> Onb[Onboarding]
    LedgerAll --> LedgerAcc[Account ledger]
    LedgerAll --> TDetail[Transaction detail]
    LedgerAll --> Search[Search results]
    Home --> Entry[Entry sheet — add/edit]
    Entry --> TDetail
    LedgerAll --> Entry
    AccHub --> AccDetail[Account detail]
    AccDetail --> LedgerAcc
    Home --> Insights[Insights]
    Insights --> Budgets[Budgets]
    Insights --> Goals[Goals]
    Insights --> Reports[Reports — Pro]
    Home --> Settings[Settings]
    Settings --> Backup[Backup & restore]
    Settings --> Security[Security setup]
    Settings --> Integrity[Integrity check]
```

## Depth rules

- **Nothing important deeper than 3 taps** from the dashboard: entry (1),
  ledger (1), filters (1), settings (1), backup (2), void an entry (2).
- The entry sheet is reachable from **every** tab (see
  `NAVIGATION_SPECIFICATION.md`).
- Search is global and reachable from dashboard and ledger.

## Content hierarchy per key screen

- **Dashboard:** net-worth hero → month summary (in/out/net) → pending
  confirmations (if any) → recent activity (3–5 rows) → account strip.
- **Ledger:** filter chips → running list with date dividers → sticky
  "jump to date"; export button bound to the active filter.
- **Entry sheet:** amount (keypad, focused) → type/account → category
  (suggested) → note/payee → tags → save (primary, full-width).
- **Transaction detail:** plain-language summary → journal entry
  (expandable) → linked actions (refund, void, edit) with consequences.

## Routing and state

- Single-activity navigation with a back stack that never loses filter
  state; deep links (`richy://entry/<id>`) for notifications (pending
  confirmations, backup reminders).
- Process death: every screen restores from local state; the ledger
  re-derives, it never caches truth.

## Related

`NAVIGATION_SPECIFICATION.md` (how users move between these screens),
`../design/DESIGN_SYSTEM_PLAN.md` (what the screens are made of).
