# PRODUCT_REQUIREMENTS.md

> Requirement-level statements for Richy Rich. Priorities: P0 (MVP core),
> P1 (MVP-plus, first releases), P2 (post-MVP), P3 (future / needs
> evaluation). Free/Pro labels reflect the proposed freemium split (D-010).
> Each area links to its detailed feature document.

## Functional requirements

### Accounts (ACC) — see `../features/ACCOUNTS.md`

- ACC-01 (P0, Free): create accounts of types bank, cash, digital wallet,
  credit card; INR accounts in the MVP (the engine already supports other
  ISO 4217 currencies — tested by the verification harness — but
  multi-currency accounts are the CUR-01/P1 feature).
- ACC-02 (P0, Free): set opening balances; balances always derived from the
  journal plus opening equity entries.
- ACC-03 (P0, Free): archive (never delete) accounts with history; archived
  accounts leave active lists but remain in reports; close (P1) requires a
  zero balance with a final adjustment entry (E31).
- ACC-04 (P1, Free): account-specific ledgers with running balances.
- ACC-05 (P1, Free): distinct visual representation per account (colour,
  icon, typography).
- ACC-06 (P2, Pro): account-level analytics and statements.
- ACC-07 (P1, Free): loan accounts (liability type) with draw, EMI
  (principal + interest split) and extra-principal entries (E21–E23).
  *Phase 0.1 resolution of the P0/P1 conflict (finding F-011): the MVP
  already carries liability mechanics via credit cards; full loan/EMI
  treatment is its own first-follow-up release, consistent with
  `FEATURE_CATALOG.md`, `../features/ACCOUNTS.md` and
  `MVP_SCOPE.md`. The owner may override to promote loans into the MVP —
  the engine and schema already support it.*

### Transactions (TXN) — see `../features/TRANSACTIONS.md`

- TXN-01 (P0, Free): income, expense and transfer entries against any
  accounts, with date, amount, note, payee, category, tags.
- TXN-02 (P0, Free): split entries (one payment, multiple categories).
- TXN-03 (P0, Free): edit entries via void-and-repost preserving the audit
  trail.
- TXN-04 (P0, Free): void (soft-delete) entries with reason; never
  physically destroy history.
- TXN-05 (P0, Free): refunds and reversals linked to the original entry.
- TXN-06 (P1, Free): transaction templates and payee autocomplete.
- TXN-07 (P1, Free): attachments (receipts) with encrypted local storage.
- TXN-08 (P2, Pro): saved filters and custom entry types.

### Ledger (LED) — see `../features/LEDGER.md`

- LED-01 (P0, Free): chronological ledger with per-account and all-accounts
  views and running balances.
- LED-02 (P0, Free): filters by account, category, tag, payee, type, date
  range, amount range.
- LED-03 (P0, Free): transaction detail view showing the underlying journal
  entry in plain language.
- LED-04 (P1, Free): period opening/closing balances and statements.
- LED-05 (P2, Pro): advanced statements and exportable register reports.

### Categories, tags, payees (CAT) — see `../features/CATEGORIES_AND_TAGS.md`

- CAT-01 (P0, Free): category management as part of the chart of accounts
  (income/expense accounts), with subcategories.
- CAT-02 (P0, Free): free-form tags, many per transaction.
- CAT-03 (P0, Free): payee/merchant directory with per-payee history.
- CAT-04 (P1, Free): merge, rename and re-parent categories without losing
  history.
- CAT-05 (P1, Free): duplicate-entry detection at creation time.

### Recurring (RCR) — see `../features/RECURRING_TRANSACTIONS.md`

- RCR-01 (P1, Free): recurring rules (rent, salary, subscriptions) with
  frequency, next-run date and a posting template.
- RCR-02 (P1, Free): rule materialisation into pending entries requiring
  confirmation, or auto-post mode.
- RCR-03 (P2, Free): upcoming-bills view and reminders.

### Dashboard (DSH) — see `../features/DASHBOARD.md`

- DSH-01 (P0, Free): current balances across accounts; net worth snapshot.
- DSH-02 (P0, Free): this month's income vs expenses with category
  breakdown.
- DSH-03 (P1, Free): recent activity and cash-flow sparklines.
- DSH-04 (P2, Pro): customisable dashboard cards.

### Analytics & reports (ANL) — see `../features/ANALYTICS.md`, `../features/REPORTS_AND_EXPORTS.md`

- ANL-01 (P1, Free): category and account trends, month-over-month and
  year-over-year comparisons.
- ANL-02 (P1, Free): CSV export of any filtered view.
- ANL-03 (P2, Pro): advanced analytics, custom report periods, PDF reports.
- ANL-04 (P2, Pro): saved filters.

### Budgeting & goals (BUD) — see `../features/BUDGETING.md`, `../features/SAVINGS_GOALS.md`

- BUD-01 (P2, Free basic / Pro advanced): monthly category budgets with
  progress.
- BUD-02 (P2, Free basic): savings goals with linked accounts.
- BUD-03 (P3, Pro): rolling budgets and forecasting.

### Multi-currency (CUR) — see `../features/MULTI_CURRENCY.md`

- CUR-01 (P1, Free): hold accounts in multiple currencies; per-entry original
  amounts with stored exchange rate.
- CUR-02 (P2, Pro): historical rate entry and realised/unrealised FX
  reporting.
- CUR-03 (P3, Pro): automatic rate lookup (offline-safe fallback required).

### Search & filters (SRC) — see `../features/SEARCH_AND_FILTERS.md`

- SRC-01 (P0, Free): global search across notes, payees, categories, tags
  and amounts.
- SRC-02 (P0, Free): combinable filters with shareable/exportable result
  sets.

### Backup, restore, security (SEC) — see `../features/SECURITY_AND_PRIVACY.md`, `../architecture/BACKUP_AND_RESTORATION.md`

- SEC-01 (P0, Free): local encrypted backup files and restore; verify on
  restore.
- SEC-02 (P0, Free): app lock (PIN/pattern + biometric via Android Keystore).
- SEC-03 (P0, Free): no account, no network capability at all — the app
  declares **no INTERNET permission** (Option A); no telemetry; support
  diagnostics are user-initiated exports only.
- SEC-04 (P1, Free): automatic scheduled backups.
- SEC-05 (P2, Pro): end-to-end encrypted cloud backup to user-chosen storage.

### Settings & data (SET) — see `../features/SETTINGS.md`

- SET-01 (P0, Free): base currency, locale formats, dark/light theme,
  haptic preferences.
- SET-02 (P0, Free): data import (CSV mapping) and full data export.
- SET-03 (P1, Free): database integrity self-check from settings.
- SET-04 (P1, Free): per-account display order and visibility.

## Non-functional requirements

| ID | Requirement | Target |
| --- | --- | --- |
| NFR-01 | Cold start to ledger-ready | ≤ 2 s on a mid-range 2020 Android device |
| NFR-02 | Time to record a simple entry (tap → saved) | ≤ 10 s for a returning user; ≤ 3 taps for a common expense |
| NFR-03 | Search over 10,000 entries | First results ≤ 100 ms |
| NFR-04 | Scroll performance | 60 fps lists; no dropped frames on ledger scrolling |
| NFR-05 | Offline | 100% of core features work with zero connectivity |
| NFR-06 | Data integrity | Journal invariants enforced at write time (atomic transactions); no partial writes, ever |
| NFR-07 | Privacy | No personal data leaves the device unless the user explicitly exports it; no account required |
| NFR-08 | Security | At-rest encryption for sensitive stores; Android Keystore; biometric gate optional |
| NFR-09 | Internationalisation | All user-facing strings externalised; currency/date/number formatting locale-aware; RTL-safe layouts |
| NFR-10 | Accessibility | TalkBack navigable; contrast ≥ 4.5:1 for text; ≥ 48 dp touch targets; dynamic type support |
| NFR-11 | Backup safety | Backup/restore verified by round-trip check before release |
| NFR-12 | Battery | No wakelocks; background work only for user-scheduled backups/reminders |

## Traceability

Every P0 requirement maps to acceptance criteria in `MVP_SCOPE.md` and to
the per-feature documents in `../features/`; the test matrix in
`../engineering/TESTING_STRATEGY.md` covers each requirement ID.
