# MVP_SCOPE.md

> What the first shippable Richy Rich release contains — and just as
> importantly, what it does not. Priorities come from `FEATURE_CATALOG.md`
> (P0 = MVP core). Acceptance criteria here are the release gates for the
> MVP; per-feature acceptance criteria live in `../features/*.md`.

## MVP — in scope (P0)

### Bookkeeping core

- Accounts: bank, cash, digital wallet, credit card; INR default with other
  ISO 4217 currencies creatable; opening balances; archive.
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
- Fully offline operation; no account; no telemetry unless explicitly opted
  in.

### A deliberate P1 promotion into MVP

- **Recurring rules (basic):** rent, salary and subscriptions are so central
  to the target audience's month that shipping without them undermines the
  "effortless everyday" principle. Limited to simple frequencies with a
  confirm-before-post default.

## MVP — out of scope (deferred, with rationale)

| Deferred | Rationale |
| --- | --- |
| Budgets & savings goals (P2) | The ledger must be perfect first; budgets built on an unproven base add noise |
| Advanced analytics, PDF reports, saved filters (P2, Pro) | Pro-tier surface after real usage data |
| Full FX reporting, historical rates (P2, Pro) | Complexity concentrated in reporting, not the core |
| Attachments (P1) | Storage and encryption UX deserve their own iteration |
| Cloud backup/sync (P2/P3, Pro) | Requires separate cost/security assessment (D-011) |
| OCR / AI anything (P3) | Evaluated for privacy/cost/reliability first; never MVP dependencies |
| Bank integrations | Prohibited without separate regulatory review |
| Play Store distribution | Direct APK first, per owner directive |

## MVP acceptance criteria (release gates)

1. **Accounting correctness:** the engine passes the full worked-example
   test set (income ₹10,000, expense ₹2,000, transfer, credit-card purchase
   and repayment, refund, split, opening balance, reversal, edit, void,
   multi-currency, zero/invalid, duplicate, interrupted write) —
   `../architecture/ACCOUNTING_ENGINE.md` § worked examples, encoded as unit
   tests.
2. **Every P0 requirement** in `PRODUCT_REQUIREMENTS.md` is implemented and
   tested per `../engineering/TESTING_STRATEGY.md`.
3. **Offline completeness:** airplane-mode install→backup→restore passes.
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

## Exit criteria (what "MVP done" unlocks)

- Phase 6 exit → Phase 7 (analytics, budgets) can begin.
- Beta distribution via GitHub Releases begins
  (`../business/LAUNCH_PLAN.md`).
- Instrumentation of success metrics starts (`SUCCESS_METRICS.md`).
