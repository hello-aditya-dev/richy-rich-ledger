# INTERACTION_SPECIFICATION.md

> Interaction patterns for the everyday flows. Each pattern names its
> feedback (visual + haptic), offline behaviour and failure mode.

## 1. Recording an entry (the hero interaction)

- Open entry sheet → keypad focused, amount first (NFR-02: ≤ 3 taps, ≤ 10 s).
- **Keypad:** large keys, haptic `tick` per press; backspace; exponent-aware
  decimals (JPY none, INR 2, BHD 3).
- **Category suggestion:** most-frequent for this payee pre-selected;
  changeable in one tap; the suggestion never blocks.
- **Save:** haptic `confirm`; the row lands in the ledger with a subtle
  settle animation; balance ticks to its new value once.
- **Failure modes:** process death mid-entry → the typed amount and fields
  are restored (draft persisted locally); duplicate prompt appears before
  save ("₹300 to Auto today — keep both?"), never after.

## 2. Correcting history (edit / void / refund)

- **Edit** = void + re-post, presented as ordinary editing; the detail
  screen shows "Corrected — original kept for the record" (audit trail
  preserved, worked example 10).
- **Void** asks an optional one-line reason; shows the consequence in
  rupees ("₹2,000 returns to your cash balance"); haptic `warn`.
- **Refund** opens from the original entry; defaults to the full amount;
  posts a linked contra-entry (worked example 6).
- Destructive confirmations always name the money consequence, not a
  generic "Are you sure?".

## 3. Filters and search

- Filter chips appear as applied; combining is additive; the result count
  updates live; one tap clears all.
- Search is forgiving (typo-tolerant, ranges "2000..3000", natural dates
  "last month"); first results ≤ 100 ms; empty results suggest nearest
  alternatives, never a blank void.

## 4. Touch gestures (ledger)

- Row swipe left→right: **edit**; right→left: **void** (consequence
  dialog follows).
- Long-press row: context menu (detail, duplicate, copy, refund).
- Two-finger swipe on the ledger: no hidden gestures beyond these —
  discoverability beats cleverness.

## 5. Offline and sync-truth interactions

- The app never shows spinners for local data; loading skeletons last at
  most one frame (`DESIGN_SYSTEM_PLAN.md`).
- No fake "sync" affordances: there is no cloud in the MVP; copy never
  implies one.
- Export/share: one tap from the filtered view; a completion summary
  (rows, size) confirms success.

## 6. Haptic vocabulary (paired with visual feedback)

| Event | Haptic | Visual |
| --- | --- | --- |
| Keypad press | light tick | key state |
| Entry saved | confirm | row settles, balance ticks |
| Void/destructive | warn (double pulse) | confirmation dialog |
| Goal reached | success (soft rising) | restrained progress completion |
| Integrity check pass | single soft | status card updates |

All haptics respect the settings toggle (off / minimal / full).

## 7. Empty, loading, error

- **Empty states** teach: "Add your first account" with one CTA; never
  decorative nothing.
- **Errors** are plain-language with a retry where meaningful; integrity
  errors route to the integrity self-check screen.
- **Offline:** no banners for being offline — offline is the default state
  of the product, not an error.

## 8. Pro surfaces

- A Pro surface shows what Pro adds, in one screen, with the guarantee
  visible: "Your ledger and exports are free forever." No nagging, no
  modal walls, no navigation traps (see `../business/MONETISATION.md`).
