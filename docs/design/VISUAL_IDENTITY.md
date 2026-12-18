# VISUAL_IDENTITY.md

> Proposed visual identity for Richy Rich: colour, typography, iconography
> and surface language, expressed as design tokens. **Status: proposal** —
> final identity requires high-fidelity mockups and owner sign-off
> (open question OQ-08). Nothing here is implemented in this planning phase.

## 1. Colour (proposed tokens)

Two complete themes (light default for trust and print-likeness; dark for
the premium evening experience). Semantic naming, not decorative naming.

| Token | Light | Dark | Use |
| --- | --- | --- | --- |
| `background/base` | `#FAF8F4` warm paper | `#101316` ink | App background |
| `background/surface` | `#FFFFFF` | `#1A1E23` | Cards, ledger rows |
| `background/surfaceAlt` | `#F2EFE9` | `#22272E` | Grouped sections |
| `text/primary` | `#191C1F` | `#F2EFE9` | Main text |
| `text/secondary` | `#5A6169` | `#A6ADB5` | Supporting text |
| `text/disabled` | `#9AA0A7` | `#6A7077` | — |
| `accent/primary` | `#1F6F5C` deep emerald | `#4ECFA5` | Actions, focus, active |
| `accent/primaryPressed` | `#175646` | `#3FB88F` | Press states |
| `semantic/credit` (money in) | `#1F6F5C` | `#4ECFA5` | Income, inflow |
| `semantic/debit` (money out) | `#B4452F` burnt sienna | `#E8836B` | Expenses, outflow — muted, not alarming |
| `semantic/warning` | `#8A6116` | `#D9A441` | Budget overrun, integrity notes |
| `semantic/info` | `#2E5C8A` | `#7FB3E8` | Neutral notices |
| `border/subtle` | `#E5E0D6` | `#2C3238` | Dividers |

Rules: exactly **one** accent carries actions; credit/debit colours are
**never the only encoding** (sign + arrow icons accompany colour —
`ACCESSIBILITY.md`); emerald-wealth, brass-adjacent warm neutrals give the
"Richy" premium feel without casino gold.

## 2. Typography (proposed)

- **Display/numeric hero:** a high-quality grotesk or neo-grotesk with
  true tabular figures and a distinctive digit design (candidates to
  evaluate in mockups: Inter, IBM Plex Sans, Manrope — licence review
  required before use).
- **UI text:** same family for coherence; 1–2 weights only (regular,
  medium) plus size hierarchy — restraint is the identity.
- **Monospace accents** for ledger alignment where tabular figures of the
  main family underperform.

| Token | Size / line | Use |
| --- | --- | --- |
| `type/display` | 32–40 / 1.1 | Net-worth hero, balance hero |
| `type/title` | 20–24 / 1.25 | Screen titles |
| `type/body` | 16 / 1.5 | Body, notes |
| `type/label` | 14 / 1.35 | Labels, secondary rows |
| `type/micro` | 12 / 1.3 | Timestamps, badges (never below 12) |

- All user-facing strings externalised (NFR-09); type scale respects
  dynamic type by using sp-based scaling with tested breakpoints.

## 3. Iconography and shape

- **Icons:** a single outlined set, 2 dp stroke, 24 dp grid, rounded
  joins; account types get distinct, memorable glyphs (bank, cash, wallet,
  card, loan) — these carry semantic weight, so they are designed, not
  stock-extended.
- **Radii:** `radius/sm 8` (chips), `radius/md 12` (rows), `radius/lg 18`
  (cards), `radius/full` (pills, FAB).
- **Elevation:** three levels only — `elevation/0` flat, `elevation/1`
  cards (soft, ≤ 8% shadow), `elevation/2` modals/sheets. Dark theme uses
  surface-lightening instead of heavy shadows.

## 4. Illustration and imagery

- No stock photography, no generic 3D mascots. Empty states are
  **typographic + iconographic** moments in the brand voice; celebration
  moments (goal reached) use motion and haptics, not clip art.
- Onboarding illustrations, if any, are original commissioned line art in
  the accent palette (post-MVP decision).

## 5. Identity validation plan

1. Build mockups of 5 key screens (dashboard, ledger, entry, account
   detail, settings) in both themes.
2. Contrast audit — all text ≥ 4.5:1 (`ACCESSIBILITY.md`).
3. 5-user readability test: hero numbers legible at arm's length in
   sunlight.
4. Owner sign-off recorded against OQ-08, then tokens freeze for Phase 4.
