# ANIMATION_GUIDELINES.md

> Motion rules for Richy Rich: purposeful, fast, removable. Motion explains
> cause and effect; it never decorates at the cost of clarity, and it never
  re-renders a number for drama.

## Principles

1. **Explain, don't perform.** An entry landing in the ledger, a balance
   settling, a filter applying — motion shows what just happened.
2. **Fast by default.** Micro-interactions 150 ms; sheet transitions
   200–250 ms; nothing user-blocking animates longer than 300 ms.
3. **Numbers settle once.** A balance change animates exactly one
   transition, then stops; no looping attention-seekers on financial
   figures.
4. **Reduce-motion is a first-class mode.** When set, all non-essential
   motion is disabled with zero loss of meaning; haptic vocabulary
   carries the feedback instead where appropriate.
5. **Physical, not cartoonish.** Springs for entry (natural deceleration),
   standard easing for navigation; nothing bounces more than once.

## Token set

| Token | Value | Use |
| --- | --- | --- |
| `motion/fast` | 150 ms, standard ease-out | Press feedback, chips, toggles |
| `motion/base` | 200 ms, standard ease | Sheets appearing, list row settle |
| `motion/slow` | 250 ms, decelerate | Screen transitions, balance settle |
| `motion/spring` | Natural spring (no overshoot > 5%) | Entry sheet, add button press |

## Key moments

| Moment | Behaviour |
| --- | --- |
| **Entry saved** | Row settles into the ledger with `motion/slow`; balance ticks once; haptic `confirm` |
| **Keypad** | Key press feedback 100 ms + haptic tick; the active digit visibly registers |
| **Entry sheet** | Spring up from bottom; scrim; the sheet is dismissable by swipe-down or back with draft preserved |
| **Filter applied** | List cross-fades 150 ms; the chip appears with a subtle scale; result count animates to value |
| **Void/destructive** | No animation on the action itself — the confirmation dialog carries the weight; after confirm, the row exits 150 ms with a strikethrough marker landing |
| **Goal reached** | The one designed celebration: progress arc completes, single soft haptic, restrained glow for ≤ 600 ms, then calm |
| **Tab switch** | Cross-fade 150 ms; no slidey theatrics; state is preserved |
| **Integrity check pass** | Status card updates with a single settle; no confetti — trust is quiet |

## Banned motion

- Looping or pulsing financial figures.
- Parallax on content.
- Auto-playing carousels in onboarding.
- Full-screen celebration overlays.
- Motion that delays interaction (every animation is interruptible).

## Implementation note (for the development phase)

Duration/easing tokens live in the design system
(`DESIGN_SYSTEM_PLAN.md` § 1); reduce-motion maps to the system setting;
all motion is interruptible and GPU-friendly (transform/opacity only).
