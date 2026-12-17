# ACCESSIBILITY.md

> Accessibility commitments and the test plan that enforces them. The
> directive: beautiful design must never compromise usability — for anyone.

## Commitments (MVP gates)

1. **Contrast:** all text ≥ 4.5:1 against its background; large numerals
   (≥ 24 sp) ≥ 3:1; verified for both themes with automated contrast
   audits against the `VISUAL_IDENTITY.md` tokens.
2. **Touch targets:** ≥ 48 × 48 dp for every interactive element, including
   ledger swipe-action affordances and filter chips.
3. **TalkBack:** every screen navigable and sensible via TalkBack; the
   transaction row reads as "₹350, Transport, Cash, 4 March, balance ₹2,150
   remaining" (amount before label, state after) — announcements are
   ordered for meaning, not layout.
4. **Dynamic type:** the type scale respects system font scaling to at
   least 1.3× without truncation; the ledger row is the stress test.
5. **Colour independence:** credit/debit, budget state, and void markers
   are **never colour-only** — sign, arrow icons, and labels encode the
   same information (also aids colour-vision deficiency).
6. **Motion and haptics:** all animation respects the system
   reduce-motion setting; haptics have an off setting; nothing in the
   product *requires* motion to be understood.
7. **No time pressure:** no auto-dismissing dialogs, no timed interactions
   — finance deserves patience.
8. **Keyboard and external input:** full keyboard traversal of the entry
  flow (physical-keyboard users and switch access).

## Screen-specific rules

- **Keypad:** TalkBack announces digits; the delete key announces; the
  amount field keeps focus semantics (editable text).
- **Charts:** every chart offers a table alternative
  (`../features/ANALYTICS.md`); charts are never the only route to a
  number.
- **Gesture redundancy:** every swipe action has a long-press menu and a
  detail-screen equivalent — gestures are accelerators, never the only
  path.
- **Localization readiness:** strings externalised, layouts RTL-safe,
  number/date formatting locale-aware (NFR-09/10).

## Testing plan

| Test | Gate |
| --- | --- |
| Automated contrast audit (tokens × themes) | Every release |
| TalkBack pass of the 7 key flows (onboarding, entry, edit, void, filter, backup, restore) | Every release |
| 1.3× dynamic type on ledger + entry | Every release |
| Manual audit with 2+ assistive-tech users before GA | Once before launch |
| Colour-blind simulation pass on dashboard/charts | Every release |

Accessibility acceptance is part of the release gates in
`../engineering/TESTING_STRATEGY.md`; a screen failing any gate cannot ship.
