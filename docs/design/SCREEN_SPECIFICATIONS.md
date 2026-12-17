# SCREEN_SPECIFICATIONS.md

> Screen-level specifications for the Richy Rich UI — the Phase 0.1 answer
> to "does the 17-screen architecture actually deliver the objectives?"
> Each MVP screen is specified to implementation-planning depth: user
> objective, primary/secondary actions, information shown, navigation,
> the four states (empty/loading/error/content), accessibility, data and
> performance concerns, and acceptance criteria. Post-MVP screens carry
> shorter entries marked for expansion before their phase. The screen
> inventory and hierarchy live in `INFORMATION_ARCHITECTURE.md`; this file
> deepens it. **Design planning only — no implementation.**

## 0. Conventions

- "States" follow `DESIGN_SYSTEM_PLAN.md` § 2: every screen defines
  empty, loading (≤ 1 frame — local data), error and content states.
- Accessibility commitments (`ACCESSIBILITY.md`) apply to every screen:
  ≥ 4.5:1 contrast, ≥ 48 dp targets, TalkBack order, 1.3× type without
  truncation, colour-never-sole-encoding, reduce-motion.
- The ledger data of every screen is journal-derived; no screen stores
  its own numbers.

## 1. Dashboard (screen 1 — MVP, home)

- **User objective:** "Where does my money stand right now?"
- **Primary action:** add an entry (central + button, omnipresent).
- **Secondary actions:** open ledger, open account ledger strip, open
  pending confirmations, jump to month summary detail.
- **Important information:** net-worth hero (book value; market view
  disclosure when FX accounts exist) → month income/expenses/net with
  category breakdown → pending recurring confirmations (calm "N to
  confirm") → recent activity (3–5 rows) → account strip.
- **Entry/exit:** default after unlock; every figure navigates to its
  filtered ledger (deep links from rows); tab switch preserves state.
- **Empty state:** "Add your first account" CTA — designed guidance, not a
  blank void (J1).
- **Loading:** ≤ 1 frame skeletons; all data is local.
- **Error:** integrity issues route to the integrity self-check screen;
  no other error is possible offline (data is local).
- **Accessibility:** net worth reads first on TalkBack; hero uses tabular
  figures; category breakdown has a table alternative.
- **Performance:** interactive ≤ 200 ms with 10k entries (P-07).
- **Data:** derived balances, month aggregates, pending instances.
- **Acceptance:** every figure == engine-derived value (property test);
  no looping animations on numbers; every figure navigates.

## 2. Ledger — all accounts (screen 2 — MVP)

- **User objective:** chronological truth with running balances.
- **Primary action:** browse/filter the register; export the filtered
  view.
- **Secondary actions:** tap row → transaction detail; swipe → edit/void;
  jump-to-date; clear filters.
- **Important information:** date dividers, signed amounts with colour +
  arrow + sign, running balance, voided/corrected markers (derived
  display states), distinct transfer marker.
- **Entry/exit:** from Home tab; account chip → account ledger; row →
  transaction detail; filters preserved across tab switches.
- **Empty:** first-entry CTA with the keypad pre-opened.
- **Loading:** windowed query pagination — no full-journal loads.
- **Error:** filter yielding zero results suggests nearest alternatives
  (never a blank void).
- **Accessibility:** row reads "₹350, Transport, Cash, 4 March, balance
  ₹2,150 remaining" — amount before label; swipe actions have long-press
  and detail-screen equivalents.
- **Performance:** 60 fps over 10k rows, zero jank frames > 32 ms (P-06).
- **Data:** `v_posted_posting` window queries with running balance.
- **Acceptance:** running balance == engine value at every point
  (property test); filtered export == filtered view.

## 3. Ledger — per account (screen 3 — MVP basic)

Screen 2 scoped to one account, plus: account header (name, icon, type,
balance at book value, currency), actions (edit account, archive),
transfer-to/from affordances. Same states, accessibility and performance
budgets as screen 2; entry from the accounts hub or account chip; exit to
all-accounts ledger. **Acceptance:** balance header == account ledger
sum (property test).

## 4. Entry sheet (screen 4 — MVP, the hero flow)

- **User objective:** record money in seconds, forgiving of mistakes.
- **Primary action:** save an entry (income/expense/transfer; splits).
- **Secondary actions:** change type/account/category; add note/payee/
  tags; duplicate-detection override; attach receipt (P1); "make
  recurring" (basic form).
- **Important information:** amount keypad (exponent-aware, haptic tick),
  active account + category (suggested, one-tap change), live consequence
  preview ("Cash ₹1,250 remaining").
- **Entry/exit:** bottom sheet over any screen; save/dismiss returns
  exactly where the user was; drafts survive process death.
- **Empty:** the sheet opens amount-first with the keypad focused; a
  half-typed amount is never lost.
- **Loading:** none (local save is instant).
- **Error:** validation failures are typed and plain-language (E13
  rules), e.g. "parts of a split must equal the payment" — never a dead
  end; duplicate prompt appears before save.
- **Accessibility:** full keyboard traversal; keypad announces digits;
  TalkBack focus order = amount → account → category → save.
- **Performance:** ≤ 3 taps / ≤ 10 s for a common expense (NFR-02, task
  test); save commits in one atomic write (E15).
- **Data:** draft shell → `txn` + postings on save; idempotency key.
- **Acceptance:** every worked example creatable via the sheet in E2E;
  kill mid-save → no partial entry, no duplicate (E14/E15).

## 5. Transaction detail (screen 5 — MVP)

- **User objective:** see what one entry did, in plain language; correct
  it without fear.
- **Primary actions:** edit (void+repost flow), void with reason,
  refund.
- **Secondary:** copy, duplicate, open linked entries (correction chain,
  original/refund links), share.
- **Important information:** plain-language summary ("₹200 groceries left
  ₹1,250 in Cash"), the journal entry one tap away (plain-language line
  per posting), linked-entries chain, void/corrected status derived.
- **Entry/exit:** from any ledger row or deep link `richy://txn/{id}`.
- **Empty/error:** unknown id lands on a graceful state, never a crash.
- **Accessibility:** the journal view reads meaning-first; destructive
  confirmations name the money consequence.
- **Performance:** open < 50 ms (single entry query).
- **Data:** txn + postings + links + events.
- **Acceptance:** void shows consequences in rupees; edit preserves the
  audit trail (E10); refund caps enforced (E17).

## 6. Accounts hub (screen 6 — MVP)

- **User objective:** see and manage money places.
- **Primary action:** create an account (3 fields: name, type, opening
  balance).
- **Secondary:** edit, archive, close (P1, zero-balance rule), reorder,
  per-account detail.
- **Important information:** account cards (icon, name, balance, currency,
  liability state marked without shame framing).
- **Entry/exit:** from More tab; card → account detail (screen 7).
- **Empty:** "Add your first account" (J1 step 4).
- **Error:** none possible beyond input validation.
- **Accessibility:** cards read name → balance → type; 48 dp targets.
- **Performance:** instant at any scale (account count is small).
- **Data:** `account` + derived balances.
- **Acceptance:** creating an account with an opening balance produces
  the balanced equity entry (E8) visible as the ledger's first line;
  delete does not exist (archive only).

## 7. Account detail (screen 7 — MVP)

Header (account identity + book-value balance + market-view disclosure
for FX accounts) → its ledger (screen 3 embedded) → metadata + actions
(edit, archive, close with E31 rule). FX accounts show native + base
figures with the average-cost basis note. **Acceptance:** all figures ==
derived values; close blocked while balance ≠ 0 with a helpful
explanation.

## 8. Search results (screen 8 — MVP)

- **User objective:** find "that ₹2,000 payment to the mechanic".
- **Primary action:** search (notes, payees, categories, tags, amounts
  incl. ranges, natural dates).
- **Secondary:** apply filters; open result; export results.
- **Important information:** forgiving matches (typo-tolerant prefix),
  result rows in ledger context, active filter chips.
- **Entry/exit:** from Dashboard/Ledger search field.
- **Empty:** zero results suggest nearest alternatives; the empty state
  teaches (e.g. "try a range: 2000..3000").
- **Error:** none (offline is the default universe).
- **Accessibility:** results are ledger rows (same semantics); search
  field announces result counts.
- **Performance:** first results ≤ 100 ms at 10k entries (P-04).
- **Data:** `search_index` FTS + filters.
- **Acceptance:** target-in-top-5 for 20 varied queries (task test).

## 9. Settings root (screen 9 — MVP)

Six groups (`../features/SETTINGS.md`): ledger profile (base currency,
locale, first day of week), appearance (theme, type scale, haptics),
security, data (backup/restore/export/integrity), behaviour, about
(licences, version). Every destructive action confirms with its
consequence; every format setting previews live. **Acceptance:** all
settings persist across restart and backup/restore; no setting can
violate an accounting invariant.

## 10. Backup & restore (screen 10 — MVP)

- **User objective:** own an exit — data out and back in, verifiably.
- **Primary actions:** create backup (passphrase + strength guidance),
  restore (file → preview → atomic swap with a safety backup first),
  verify a backup.
- **Secondary:** schedule automatic backups (P1), share the file (share
  sheet — this is the "cloud" path under Option A).
- **Important information:** passphrase honesty (no escrow), backup
  freshness card, counts/date range preview on restore.
- **Entry/exit:** Settings → Data; deep link `richy://settings/backup`.
- **Empty:** first-run explains what a backup is in one screen.
- **Error:** wrong passphrase (rate-limited, graceful); corrupted file
  (precise message); newer schema version refused with clear guidance.
- **Accessibility:** passphrase fields label clearly; the restore
  confirmation reads the consequence ("replaces current data").
- **Performance:** create ≤ 10 s at 10k entries (P-10); Argon2id
  calibration on the low-end reference.
- **Data:** the RICHY-BACKUP container (`BACKUP_AND_RESTORATION.md`).
- **Acceptance:** round-trip identity (P09 semantics); kill mid-restore
  leaves previous data intact.

## 11. Insights (screen 11 — P1 — expansion required before Phase 7)

Trends, comparisons; Pro surfaces nest here with calm badges. Objective:
"what changed and why". Expand with the full template above at Phase 7
planning; data: derived aggregates; acceptance: chart totals == ledger
totals.

## 12. Budgets (screen 12 — P2 — expansion required)

Progress arcs (P3 pattern), rollover policies visible, budgets never
mutate the journal. Expand at Phase 7.

## 13. Goals (screen 13 — P2 — expansion required)

Goal cards, derived progress from linked accounts, no ring-fencing
(SAVINGS_GOALS.md). Expand at Phase 7.

## 14. Reports/statements (screen 14 — P2 Pro — expansion required)

Period statements (opening/flows/closing), PDF export. Expand at Phase 7.

## 15. Onboarding steps (screen 15 — MVP)

Linear, resumable (J1): currency → theme → first account → opening
balance → optional lock → dashboard. Every step skippable except base
currency; interrupted onboarding resumes. **States:** each step's empty
state teaches; back is always available; no account required. 
**Acceptance:** every tester completes onboarding without help (MVP
gate 7); interrupted at any step → resumes exactly there.

## 16. Security setup (screen 16 — MVP)

PIN/pattern + biometric enrolment, auto-lock timeout, security status
card (lock state, backup freshness, last integrity check — trust made
visible, J6). **Acceptance:** lock enabled → content hidden on the
app-switcher and locked screen (FLAG_SECURE); bypass attempts fail
(security pass).

## 17. Integrity self-check (screen 17 — P1)

The trust surface: runs the 8 checks (`DATA_MODEL_VERIFICATION.md` § 3),
renders results as a designed status card — pass is quiet (single soft
haptic), failures are severity-critical with next actions. **Acceptance:
** results complete in ≤ 2 s at 10k entries; failures route to support
with a diagnostics export offer.

## Component-to-screen matrix

| Component (`DESIGN_SYSTEM_PLAN.md`) | Screens it appears on |
| --- | --- |
| Transaction row | 1, 2, 3, 8 (+11/14 later) |
| Account card | 1, 6, 7 |
| Numeric keypad | 4 (and 15's opening-balance step) |
| Entry sheet | 4 |
| Category chip / picker | 4, 2 (as filter chip) |
| Filter chips | 2, 3, 8 |
| Chart cards | 1, 11, 12 (+14) |
| Progress arc | 12, 13 |
| Dialogs / confirmations | 4 (duplicate), 5 (void/refund), 10 (restore) |
| Empty states | all |
| Skeleton loading (≤ 1 frame) | all data screens |
| Error states | all |
| Search field | 2, 8 |
| Status card (security/backup/integrity) | 9, 10, 16, 17 |

## Does the 17-screen architecture deliver the objectives?

Assessed against the owner's stated direction (premium fintech feel,
typography, numerical hierarchy, density, timelines, readable charts,
quick entry, account management, refined animation/haptics, navigation,
themes):

- **Delivers:** quick entry (screen 4 + central add), account management
  (6/7/3), timelines (2/3), numerical hierarchy (1), trust surfaces
  (16/17/10), both themes (tokens), navigation (4 tabs + hero action).
- **Gaps → design work for Phase 2 mockups:** (a) "sophisticated
  information density" is at risk on screen 1 — the dashboard must stay a
  glance surface, with density reserved for the ledger; the mockup round
  tests both. (b) "Beautiful charts" needs a chart card style guide in
  Phase 2 (only sketched today). (c) Haptics vocabulary exists but device
  tuning is empirical — Phase 2 prototype. These are mockup-phase tasks,
  not architecture changes: no screen needs to be added or removed for
  the stated objectives.
- **Conclusion:** the 17-screen architecture is **retained**; screens
  11–14 carry explicit expansion markers so their phases begin with the
  same template depth as the MVP screens above.
