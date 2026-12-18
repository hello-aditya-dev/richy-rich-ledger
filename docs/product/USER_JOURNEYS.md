# USER_JOURNEYS.md

> Key user journeys for the personas in `USER_PERSONAS.md`. Each journey
> lists steps, the emotional beat at each step, product implications, and
> edge cases. Journeys are design-planning inputs, not implementations.

## J1 — First run and setup (all personas)

1. Install APK (from our website — sideloading warnings acknowledged, see
   `../engineering/APK_DISTRIBUTION.md`).
2. Open app → warm, confident welcome; no account required.
3. Choose base currency (INR default) and theme.
4. Create first accounts: bank, cash, wallet, credit card (guidance, not a
   wall of forms).
5. Enter opening balances.
6. Optional: set app lock (PIN/biometric).
7. Land on the dashboard with zero entries — a designed, encouraging empty
   state.

- **Emotional beats:** trust → competence → calm; never interrogation.
- **Implications:** onboarding must be resumable; opening balances post to
  equity (see `../architecture/ACCOUNTING_ENGINE.md`); the empty state is a
  designed surface, not a spinner.
- **Edge cases:** reinstall with existing backup (jump to restore); user
  skips accounts entirely (ledger still usable, dashboard explains next
  step).

## J2 — Daily entry: "record an expense in seconds" (all)

1. Open app (biometric if enabled).
2. Tap the central add button → numeric keypad focused, amount first.
3. Type amount; category auto-suggested from recent/payee history.
4. Optional note/payee; tap save → micro-interaction confirms; balance
  visibly updates.
5. Done — no more than 3 taps for a common expense (NFR-02).

- **Implications:** amount-first entry; smart category suggestions; save
  must be instant and offline; haptic + visual confirmation.
- **Edge cases:** split entry (P0); cash-back/refund on the spot (link to
  original); duplicate detection prompt.

## J3 — Weekly cash reconciliation (Divya)

1. Count physical cash.
2. Compare with the cash account's ledger balance.
3. If different: create an adjustment entry with a reason (never silently
   overwrite).
4. Ledger shows the adjustment with a distinct marker.

- **Implications:** adjustment entries are first-class (ledger section
  `../features/LEDGER.md`); differences are visible, not hidden.
- **Edge cases:** persistent small differences → suggest recount + show
  history of adjustments.

## J4 — Month-end review and export (Mihir)

1. Open the period summary: opening balance, income, expenses, transfers,
   closing balance.
2. Drill into category trends vs last month.
3. Filter corrections to check; verify no pending recurring entries.
4. Export CSV (and PDF later) of the month.

- **Implications:** period statements (P1); export must reproduce the
  ledger, not a sample; integrity self-check surfaced in settings (SET-03).
- **Edge cases:** mid-month currency entries; exports of filtered views.

## J5 — Handling a refund (Fatima)

1. A client reimburses ₹2,000 that was logged as a project expense.
2. Open original entry → "Record refund".
3. Enter refund amount (default = full); the refund links to the original
   and reduces the category total, showing as its own line.

- **Implications:** refunds post as linked contra-entries, not negative
  expenses; the payee history shows the refund; reporting must handle
  "gross vs net" views.
- **Edge cases:** partial refunds; refunds to a different account; refunds
  in another currency.

## J6 — Backup, restore, device migration (all)

1. Settings → Backup now → strong passphrase → encrypted backup file.
2. Verify round-trip (the app offers verification).
3. On the new device: install → restore → integrity check → resume where
  you left off.

- **Implications:** backup = full journal + settings + attachments manifest;
  restore must be atomic and verifiable; no cloud account needed.
- **Edge cases:** older backup than device data (explicit conflict
  resolution); corrupt file (clear failure, no partial restore).

## J7 — First Pro upgrade (Dev, Fatima later)

1. Hit a Pro surface (advanced analytics) → a plain, non-nagging
   explanation of what Pro adds.
2. See the guarantee: the ledger and export are free forever.
3. Continue to the website's secure checkout in the browser
   (₹499/yr hypothesis; UPI-first via Razorpay), pay, and receive a
   signed licence key — typed or scanned back into the app
   (`../architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`; the app
   itself holds no network permission).
4. Pro unlocks instantly, verified offline.

- **Implications:** paywall surfaces must never block core bookkeeping
  (`../business/MONETISATION.md`); transparent pricing; offline grace by
  design (the licence verifies on-device).
- **Edge cases:** licence lapsed → data stays, Pro views pause, never
  data loss; device change → the licence rides in backups or is re-issued
  for the order id.

## Journey-level acceptance

A journey is satisfied when: every step works offline, no step loses data on
interruption, and the emotional beats (trust, speed, calm) are validated in
usability testing (`../engineering/TESTING_STRATEGY.md`).
