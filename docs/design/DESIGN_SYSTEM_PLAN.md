# DESIGN_SYSTEM_PLAN.md

> The plan for Richy Rich's design system: tokens, components, states and
> theming — and how it will be implemented once development begins
> (Compose theming per the recommended stack, D-007). This is design
> planning; no code exists yet.

## 1. Token architecture

| Token group | Contents |
| --- | --- |
| Colour | Semantic tokens from `VISUAL_IDENTITY.md`, one file of truth, light/dark pairs |
| Typography | Family, scale (`type/display`…`type/micro`), tabular-figure rules |
| Spacing | 4 dp base grid: 4/8/12/16/24/32/48; component paddings tokenised |
| Layout | Screen margins 16 dp (phones), content max-width 720 dp (tablets), 8-col ledger grid |
| Radii | `sm 8 / md 12 / lg 18 / full` |
| Elevation | 3 levels with dark-theme surface-lightening equivalents |
| Motion | Durations 150/200/250 ms, easing tokens (see `ANIMATION_GUIDELINES.md`) |
| Haptics | A vocabulary: `tick` (key press), `confirm` (saved), `warn` (destructive), `success` (goal) |

Tokens are named semantically (`accent/primary`, `semantic/debit`), never
literally (`green`), so themes can change without component edits.

## 2. Core component inventory

| Component | Notes |
| --- | --- |
| **Transaction row** | The product's most-seen surface: date, payee/note, category chip, amount (tabular, signed, colour + arrow), balance delta. Swipe actions: edit, void. |
| **Account card** | Icon, name, balance, currency; liability state (owed) clearly marked |
| **Numeric keypad** | Amount-first entry; exponent-aware (JPY 0 decimals); haptic ticks; instant |
| **Entry sheet** | Bottom sheet: type selector (income/expense/transfer), account pickers, category chooser (recent-first), tags, note |
| **Category chip / picker** | Two-level maximum on the entry path |
| **Filter chips** | Visible active filters; one-tap clear |
| **Chart cards** | Every chart offers a table alternative; journal-derived totals |
| **Progress arc** | Budgets/goals; pacing line, never alarm-coloured |
| **Dialogs / confirmations** | Destructive actions name consequences in rupees |
| **Empty states** | Teach the next action; no illustration noise |
| **Loading** | ≤ 1 frame skeletons; data is local and fast — never spinners on data the device owns |
| **Error states** | Plain language + retry; integrity errors surface the integrity self-check |
| **Search field** | Global, forgiving, offline |

Every component specifies: resting/hover/pressed/focus/disabled states,
dark variant, TalkBack semantics, and reduce-motion behaviour.

## 3. Theming

- Light and dark themes from the same semantic tokens; system-follow plus
  manual override.
- Theme is a *setting*, not a marketing surface; the ledger looks
  authoritative in both.

## 4. Layout and responsiveness

- Phone portrait first; comfortable at 360 dp width (tested to 320 dp).
- Tablet/foldable: max content width, ledger gets multi-pane (list +
  detail) only where it reduces taps.
- RTL-safe: start/end semantics everywhere from day one (NFR-09).

## 5. Implementation plan (for the development phase)

1. Phase 2 (design): tokens validated in mockups; component specs frozen
   for MVP screens.
2. Phase 4 (app infrastructure): theme layer implemented from tokens;
   component library begun alongside screens (not before).
3. Component acceptance: each component ships with states + semantics +
   dark variant + a screenshot test.

## 6. Design-system principles

1. Tokens before components; components before screens.
2. No one-off values in screens — anything used twice becomes a token.
3. The transaction row gets the most design attention; it is the product.
4. A component without an accessibility spec is not done.
