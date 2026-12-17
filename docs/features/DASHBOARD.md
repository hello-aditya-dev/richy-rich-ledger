# DASHBOARD.md

> Feature specification: the dashboard (home screen). Priority P0 · MVP ·
> Free. Personas served: all (Dev, Divya most). See
> `../product/FEATURE_CATALOG.md` for the catalogue view.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | "Where does my money stand, right now?" requires manual math or digging |
| Value proposition | One glance: balances, net worth, this month's flow |
| Complexity | Medium |
| Risks | Clutter; dashboard becoming a data dump; slow on large journals |
| Dependencies | Accounts, transactions, ledger queries, chart components |
| Testing | Snapshot correctness vs ledger; scroll performance with 10k entries; TalkBack |

## Description

The dashboard is the opening screen after unlock: current balances across
accounts, a net-worth snapshot, this month's income vs expenses with a
category breakdown, and recent activity. It answers questions first and
links deeper — every number is a door into the ledger, never a dead end.

## UI/UX requirements

- **Numerical hierarchy:** the net position is the hero; secondary figures
  recede typographically. Numbers use tabular figures so they never jitter.
- **Balances vs eye strain:** asset and liability balances visually distinct
  (signed, coloured) without implying judgment (debt is information, not
  shame).
- **Month summary** shows income, expenses and net with a compact category
  breakdown; tapping opens the filtered ledger.
- **Recent activity** is a short ledger excerpt (3–5 rows), not a feed.
- **Empty state** (J1 in `../product/USER_JOURNEYS.md`): designed guidance —
  "Add your first account" — never a blank void.
- Motion is restrained: balance updates animate once, quickly; no looping
  animation on numbers.

## Accounting implications

- Every figure is **derived from the journal** (running queries over
  postings); the dashboard never stores its own balances.
- Net worth = assets − liabilities, computed in the base currency with
  foreign-currency accounts carried at **weighted-average-cost book
  value** (policy: `../architecture/ACCOUNTING_ENGINE.md` § 9); the
  market view ("if converted today") is a labelled disclosure beside the
  figure, never inside it.
- Month figures respect period edges (see `LEDGER.md` period semantics);
  pending (future-dated) entries are excluded until posted.

## Database implications

- Indexed queries on `postings(account_id)` and `txn(date)`; month summary
  pre-computed via query, cached in memory only.
- Large-journal performance target: dashboard interactive in ≤ 200 ms on
  10k transactions (`../engineering/PERFORMANCE_REQUIREMENTS.md`).

## Acceptance criteria

1. Dashboard values equal ledger-derived values for the same query window
   (property test against the engine).
2. Interactive ≤ 200 ms with 10k entries on the reference device.
3. Every figure navigates to its filtered ledger view.
4. Works fully offline; no placeholder states while loading beyond one
   frame.
