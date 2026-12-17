# DESIGN_PHILOSOPHY.md

> The design interpretation of the product vision
> (`../product/PRODUCT_VISION.md`). Five commitments govern every screen.

## 1. The number is the hero

Richy Rich exists so that a person can know, precisely, where their money
stands. Every layout decision serves the numbers first: tabular figures,
generous type for primary amounts, hierarchy that makes the answer readable
before the question is fully asked. If a visual treatment makes a number
harder to read, the treatment goes — always.

## 2. Calm confidence, not casino energy

The reference audit (`DESIGN_REFERENCE_AUDIT.md`) borrowed presence and
legibility patterns, never urgency mechanics. No red alarms, no countdowns,
no confetti spam, no guilt. A budget overrun is a state of the world,
presented with the same typographic dignity as a surplus. Trust is built
when the product never shouts.

## 3. Premium restraint

Luxury in interfaces comes from typography, spacing and rhythm — not from
gradients and glass. Whitespace is a feature. One accent colour carries
meaning (attention), and a disciplined palette carries everything else.
Surfaces are few and purposeful; every elevation level means something.

## 4. The product is honest

- Voiding an entry shows what it undoes, in rupees.
- Net-worth conversion discloses its basis ("at stored rates").
- A backup that cannot be opened without its passphrase says so plainly.
- Empty states teach the next action instead of decorating nothing.
- Nothing pretends to be live, cloud-backed or automatic when it is not.

## 5. Effortless everyday motion

Motion explains cause and effect — a saved entry lands, the balance
settles, the keypad feels physical through haptics. It is fast
(150–250 ms), subtle, and fully removable (reduce-motion and haptic
preferences are first-class). Animation never re-renders a number for
drama; it settles it.

## Anti-patterns (explicitly banned)

- Generic dashboard-template layouts; metric-card soup.
- Excessive gradients, glassmorphism, decorative noise.
- Emoji as functional icons; emoji as data markers.
- Modal walls; onboarding carousels that delay the first entry.
- Dark patterns: nagging upgrade prompts, fake urgency, buried export.
- Fake-depth 3D charts when a table is clearer.

## How this connects

- Visual rules → `VISUAL_IDENTITY.md` (tokens) and `DESIGN_SYSTEM_PLAN.md`
  (components).
- Screen structure → `INFORMATION_ARCHITECTURE.md`, `NAVIGATION_SPECIFICATION.md`.
- Behaviour → `INTERACTION_SPECIFICATION.md`, `ANIMATION_GUIDELINES.md`.
- Inclusion → `ACCESSIBILITY.md`.
