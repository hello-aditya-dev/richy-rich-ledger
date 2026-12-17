# NAVIGATION_SPECIFICATION.md

> How users move through Richy Rich. Phone-first; gesture navigation fully
> supported.

## Primary navigation: 4 tabs + 1 hero action

A bottom bar with four destinations and a raised central **add button** —
the product's hero action (pattern P5/F3 from the reference audit):

```text
┌──────────────────────────────────────────────┐
│                                              │
│              [ screen content ]              │
│                                              │
│   Home   Ledger   ( + )   Insights  More     │
└──────────────────────────────────────────────┘
```

| Destination | Contents |
| --- | --- |
| **Home** | Dashboard (screen 1) |
| **Ledger** | Register with filters (screens 2/3) |
| **( + )** | Entry sheet — opens over any tab; never navigates away |
| **Insights** | Trends; budgets and goals nest here (P1/P2) |
| **More** | Accounts, settings, backup, integrity, about |

Rationale: five flat destinations, no hamburger menu, no hidden trees; the
add button is always in the same place — muscle memory is the point.

## Navigation rules

1. **Tabs preserve state.** Switching tabs never discards filters, scroll
   position or a half-typed note.
2. **The entry sheet never blocks.** It is a bottom sheet over the current
   screen; save or dismiss returns exactly where the user was.
3. **Back is honest.** System back from a filtered ledger clears the last
   filter first (if the user just applied it), then navigates.
4. **Up to the dashboard** is always one tap (bottom bar) — no dead ends.
5. **Deep links** (`richy://…`) land on the transaction detail or pending
   confirmation and stack naturally.
6. **Gestures:** system back gesture, ledger row swipe (edit / void),
   pull-to-refresh never fakes network activity — the data is local; there
   is nothing to refresh (presence without pretending, see the design
   philosophy).

## In-tab hierarchies

- **Ledger tab:** all-accounts ledger → account ledger (via account chip) →
  transaction detail.
- **Insights tab:** overview → category/account trends; budgets; goals;
  reports (Pro surfaces marked with a calm Pro badge).
- **More tab:** accounts hub → account detail; settings root → its six
  groups; backup & restore; integrity check; about.

## First-run navigation (onboarding)

A linear, resumable flow (journey J1): currency → theme → first account →
opening balance → optional lock → dashboard. Every step skippable except
base currency; progress is stored so an interrupted onboarding resumes.

## Multi-window / tablet

- Single-pane ≤ 600 dp width; list–detail two-pane (ledger | detail) on
  wide layouts and foldables unfolded; the add button moves to the
  bottom-right FAB in two-pane mode.

## What navigation never does

- Never traps the user in a wizard.
- Never shows upgrade prompts on navigation (paywalls live on feature
  surfaces only, per `../business/MONETISATION.md`).
- Never loses user input on process death or navigation (state is local
  and durable).
