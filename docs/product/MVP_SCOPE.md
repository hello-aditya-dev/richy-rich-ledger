# MVP_SCOPE.md

> What the first shippable Richy Rich release contains — and just as
> importantly, what it does not. Priorities come from `FEATURE_CATALOG.md`
> (P0 = MVP core). Acceptance criteria here are the release gates for the
> MVP; per-feature acceptance criteria live in `../features/*.md`. Phase
> 0.1 audit alignment: loans are P1 (ACC-07, F-011), multi-currency
> accounts are the CUR-01/P1 feature (the *engine* is multi-currency from
> day one — proven by the harness — but MVP accounts are INR).

## MVP — in scope (P0)

### Bookkeeping core

- Accounts: bank, cash, digital wallet, credit card — **INR accounts**
  (other ISO 4217 currencies are a P1 feature, CUR-01); opening balances;
  archive.
- Transactions: income, expense, transfer; splits; edit via void-and-repost;
  void with reason; reversals.
- Ledger: chronological running-balance view; plain-language journal detail;
  adjustment entries; combinable filters; global search.
- Categories & subcategories (as accounts, D-012), tags, basic payee field.

### Understanding & trust

- Dashboard: balances, net worth snapshot, current-month income vs
  expenses.
- CSV export of any filtered ledger view.
- Integrity self-check surfaced in settings (P1 promoted: it is cheap and
  builds trust).

### Safety & comfort

- Local encrypted backup + restore with round-trip verification.
- App lock: PIN/pattern + biometric.
- Dark/light themes; locale formats (dates, numbers) — INR/en-IN default.
- Fully offline operation; no account; no telemetry — the app declares
  **no INTERNET permission at all** (Option A,
  `../architecture/OFFLINE_FIRST_ARCHITECTURE.md`).

### A deliberate P1 promotion into MVP

- **Recurring rules (basic):** rent, salary and subscriptions are so central
  to the target audience's month that shipping without them undermines the
  "effortless everyday" principle. Limited to simple frequencies with a
  confirm-before-post default.

## MVP — out of scope (deferred, with rationale)

| Deferred | Rationale |
| --- | --- |
| Loan accounts (ACC-07, P1) | Credit-card liabilities already exercise the liability mechanics in the MVP; loan/EMI treatment (principal+interest splits, E21–E23) gets its own first-follow-up release — engine and schema already support it |
| Multi-currency accounts (CUR-01, P1) | Engine support is built and verified from day one; the *feature* (currency selection UX, rate entry) lands P1, keeping the MVP surface honest |
| Budgets & savings goals (P2) | The ledger must be perfect first; budgets built on an unproven base add noise |
| Advanced analytics, PDF reports, saved filters (P2, Pro) | Pro-tier surface after real usage data |
| Full FX reporting, historical rates (P2, Pro) | Complexity concentrated in reporting, not the core |
| Attachments (P1) | Storage and encryption UX deserve their own iteration |
| Cloud backup/sync (P2/P3, Pro) | Requires separate cost/security assessment (D-011); under Option A the user's own cloud app uploads encrypted backups |
| Crash reporting | Not possible and not wanted without the INTERNET permission (Option A); user-initiated diagnostics export instead |
| OCR / AI anything (P3) | Evaluated for privacy/cost/reliability first; never MVP dependencies |
| Bank integrations | Prohibited without separate regulatory review |
| Play Store distribution | Direct APK first, per owner directive |

## MVP acceptance criteria (release gates)

1. **Accounting correctness:** the full worked-example suite (E1–E33) and
   all invariants (INV-1..INV-9) pass — first in the specification
   harness (`python3 scripts/verification/run_all.py`, 46 checks), then
   as the ported `core:domain` unit suite reproducing the same results —
   `../architecture/ACCOUNTING_ENGINE.md`,
   `../audits/ACCOUNTING_VERIFICATION.md`.
2. **Every P0 requirement** in `PRODUCT_REQUIREMENTS.md` is implemented and
   tested per `../engineering/TESTING_STRATEGY.md`, mapped by the
   traceability matrix below.
3. **Offline completeness:** airplane-mode install→backup→restore passes
   (the app holds no INTERNET permission — verified by the permission
   audit).
4. **Performance gates:** NFR-01..04 met on the reference device class.
5. **Data safety:** forced process kill during any write leaves the journal
   valid (atomicity test suite green).
6. **Export fidelity:** a round-trip (export → fresh install → import)
   reproduces identical balances.
7. **Usability:** entry in ≤ 3 taps and ≤ 10 s (task-based test with 5+
   users); onboarding completed without help by every tester.
8. **Distribution:** signed APK with published SHA-256 checksum installs
   cleanly via sideload on the reference devices
   (`../engineering/APK_DISTRIBUTION.md`).

## P0 traceability matrix

Requirement → feature specification → schema → implementation task →
acceptance test. (Feature-to-schema coverage for P1/P2:
`../audits/DATA_MODEL_VERIFICATION.md` § 2.)

| P0 requirement | Feature spec | Schema (`DATABASE_SCHEMA.md`) | Implementation task (`../engineering/IMPLEMENTATION_SEQUENCE.md`) | Acceptance test |
| --- | --- | --- | --- | --- |
| ACC-01/02/03 | `../features/ACCOUNTS.md` | `account`, `settings.base_currency` | 13 | E2E J1; opening-balance unit test (E8) |
| TXN-01/02/03/04/05 | `../features/TRANSACTIONS.md` | `txn`+`posting`+links | 3, 4, 15 | E1–E11, E16–E18, E28–E33 as unit tests; E2E J2/J5 |
| LED-01/02/03 | `../features/LEDGER.md` | `v_posted_posting`, indexes, FTS | 18, 19 | Balance-derivation property tests; 60 fps scroll; TalkBack pass |
| CAT-01/02/03 | `../features/CATEGORIES_AND_TAGS.md` | `account(parent_id)`, `tag`, `txn_tag`, `payee` | 16 | Merge/rename history tests; tag-report balance test |
| RCR (MVP promotion) | `../features/RECURRING_TRANSACTIONS.md` | `recurring_rule`, `recurring_instance` | 17 | Materialisation tests (P10 semantics); month-edge clamp |
| DSH-01/02 | `../features/DASHBOARD.md` | derived queries | 20 | Snapshot == engine-derived values; ≤ 200 ms budget |
| SRC-01/02 | `../features/SEARCH_AND_FILTERS.md` | `search_index` FTS | 19 | ≤ 100 ms first results; filter property test |
| SEC-01/02/03 | `../features/SECURITY_AND_PRIVACY.md` | container format (`API_ARCHITECTURE.md`) | 10, 11 | Backup round-trip; lock bypass; permission audit |
| SET-01/02 | `../features/SETTINGS.md` | `settings` | 12, 21 | Export→import round-trip gate 6 |

## Exit criteria (what "MVP done" unlocks)

- Phase 6 exit → Phase 7 (analytics, budgets) can begin.
- Beta distribution via GitHub Releases begins
  (`../business/LAUNCH_PLAN.md`).
- Instrumentation of success metrics starts (`SUCCESS_METRICS.md`).
