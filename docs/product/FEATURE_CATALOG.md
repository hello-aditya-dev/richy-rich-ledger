# FEATURE_CATALOG.md

> The complete evaluated feature set for Richy Rich. Priorities: P0 (MVP
> core), P1 (MVP-plus), P2 (post-MVP), P3 (future / needs evaluation).
> Free/Pro reflects the proposed split (D-010): bookkeeping and export are
> never paywalled. Detailed 14-field specifications live in
> `../features/*.md`; this catalogue is the summary and index.

## Module: Accounts

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| Bank / cash / wallet accounts | P0 | Free | Low | — |
| Credit cards (liability accounts, cycles) | P0 | Free | Medium | Statement-cycle semantics |
| Loans (liability accounts) | P1 | Free | Low | — |
| Opening balances (equity entries) | P0 | Free | Low | Correctness on setup |
| Archive account | P0 | Free | Low | Reporting treatment |
| Account analytics | P2 | Pro | Medium | — |

## Module: Transactions

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| Income / expense / transfer | P0 | Free | Medium | Transfer ≠ expense |
| Split transactions | P0 | Free | Medium | Sum invariant |
| Edit via void-and-repost | P0 | Free | Medium | Audit trail clarity |
| Void with reason | P0 | Free | Low | — |
| Refunds (linked contra-entries) | P1 | Free | Medium | Reporting semantics |
| Reversals | P0 | Free | Medium | Correct linkage |
| Templates | P1 | Free | Low | — |
| Duplicate detection | P1 | Free | Medium | False positives |
| Attachments (receipts) | P1 | Free | Medium | Encrypted storage size |
| Scheduled (future-dated) entries | P1 | Free | Medium | Pending vs posted states |

## Module: Ledger

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| Chronological running-balance ledger | P0 | Free | Medium | Performance at scale |
| Per-account ledgers | P1 | Free | Low | — |
| Plain-language journal view | P0 | Free | Medium | Accounting made human |
| Period opening/closing balances | P1 | Free | Medium | Definition of period edges |
| Adjustment entries | P0 | Free | Low | — |
| Exportable register | P0 | Free (CSV), P2 Pro (PDF) | Medium | Fidelity of exports |

## Module: Categories, tags, payees

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| Categories & subcategories (as accounts, D-012) | P0 | Free | Medium | Migration/re-parenting |
| Merge/rename without history loss | P1 | Free | Medium | Journal implications |
| Tags (many per transaction) | P0 | Free | Low | — |
| Payee directory + history | P1 | Free | Low | Privacy in list UI |
| Auto-suggest category from history | P1 | Free | Medium | Suggestion quality |

## Module: Recurring & bills

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| Recurring rules (rent, salary, subscriptions) | P1 | Free | Medium | Materialisation correctness |
| Upcoming bills view | P2 | Free | Low | — |
| Payment reminders (local notifications) | P2 | Free | Low | Battery/permissions |

## Module: Dashboard & analytics

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| Balances + net worth snapshot | P0 | Free | Medium | Multi-currency net worth |
| Month income vs expenses | P0 | Free | Low | — |
| Category/account trends | P1 | Free | Medium | Chart quality |
| MoM / YoY comparisons | P2 | Pro | Medium | — |
| Saved filters | P2 | Pro | Low | — |
| Custom report periods | P2 | Pro | Medium | — |

## Module: Budgeting & goals

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| Monthly category budgets | P2 | Free basic / Pro advanced | Medium | Rollover semantics |
| Savings goals with linked accounts | P2 | Free basic | Low | — |
| Forecasting | P3 | Pro | High | Speculative value |

## Module: Multi-currency

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| Accounts in multiple currencies | P1 | Free | Medium | Rate storage at entry time |
| Per-entry original amount + stored rate | P1 | Free | Low | — |
| Historical rates & FX reporting | P2 | Pro | High | Rounding & gain/loss policy |
| Automatic rate lookup | P3 | Pro | Medium | Offline-safety, source reliability |

## Module: Search, filters, data

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| Global search | P0 | Free | Medium | Performance |
| Combinable filters | P0 | Free | Medium | — |
| CSV import with mapping | P1 | Free | Medium | Column variance across sources |
| Full export (CSV/PDF) | P0 CSV / P2 PDF | Free (CSV) / Pro (PDF) | Medium | Fidelity |

## Module: Security, backup, settings

| Feature | Priority | Tier | Complexity | Key risk |
| --- | --- | --- | --- | --- |
| App lock (PIN/pattern + biometric) | P0 | Free | Medium | Keystore handling |
| Local encrypted backup + restore | P0 | Free | High | Atomicity, verification |
| Automatic scheduled backups | P1 | Free | Medium | — |
| Integrity self-check | P1 | Free | Low | — |
| E2EE cloud backup (user-chosen storage) | P2 | Pro | High | Key recovery UX |
| Themes, formats, locale settings | P0 | Free | Low | — |

## Explicitly evaluated and NOT in MVP (per directive)

- OCR receipt scanning, automatic categorisation, AI insights — **P3**:
  assessed for privacy, cost, reliability and usefulness before any
  recommendation; never MVP dependencies.
- Bank integrations / Account Aggregator — prohibited without separate
  regulatory and security review (MASTER_CONTEXT § 3).
- Cloud synchronisation — future, separately assessed (D-011).

## How to read priorities against the roadmap

P0 → Phases 3–6; P1 → Phases 5–7; P2 → Phases 7–9; P3 → Phase 12+
(`PRODUCT_ROADMAP.md`).
