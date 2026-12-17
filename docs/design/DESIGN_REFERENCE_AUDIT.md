# DESIGN_REFERENCE_AUDIT.md

> Audit of the two design references named by the owner directive:
> **Pump.fun** and the **FOMO** app. Method: public web surfaces only,
> opened and read on 2026-12-17 (SRC-001, SRC-002, SRC-003; candidate
> confirmation SRC-015/016). Signed-in trading screens, app-store builds and
> in-app flows requiring wallets or accounts were **not accessed** — no
> observations are fabricated for surfaces we could not open. The aim is to
> learn *why* these products feel good and translate the lessons into
> **original** personal-accounting experiences (no pixel copies, no copied
> logos, assets, illustrations or branded components).

## 1. Reference identity

- **Pump.fun** — memecoin launchpad and trading platform (public web app).
  Official: https://pump.fun (SRC-001) with official bonding-curve docs
  (SRC-002). Identity: unambiguous.
- **FOMO** — identified as **fomo.family** ("fomo — never miss out"),
  a social-first memecoin/altcoin trading app on iOS/Android/web (SRC-003,
  SRC-015, SRC-016). **Re-verified 2026-12-17 (Phase 0.1, SRC-019):** the
  live landing page confirms the identity — "where traders become
  legends.", lowercase voice, social features grid (leaderboard, feed,
  alerts), "join 4,000,000+ users", iOS/Android/web availability, Apple
  Pay funding, cross-device continuity. The evidence is now very strong;
  **owner confirmation is still formally requested** (pending decision 1)
  because multiple unrelated products use the name FOMO and the project's
  rules require the owner to close a design-reference decision. This
  audit is written against fomo.family.

## 2. Audit — pump.fun (public web app)

### Observed surfaces

- Welcome/agreement modal (terms, 18+ checkbox, cookie banner) before
  entry; top navigation (Home, Explore, Perps, Packs, Predict, Leaderboard,
  Live); header actions (Search, Deposit, Create, Sign in).
- **"Callouts" social-trading feed:** posts with commentary, linked social
  accounts, timestamps, engagement counts — and, distinctively, an embedded
  widget showing the poster's **actual stake and profit** in the coin being
  discussed (position + profit per post).
- Trending sections ("What's happening"), "Who to follow", a "$1M Christmas
  Comp" competition banner, live-update indicator ("Show 0 new callouts").
- Numeric presentation: market caps in compact K notation; a striking
  **subscript-zero price notation** ($0.0₃1440 = 0.000001440) to keep tiny
  numbers readable; emoji used freely in feed content.
- From the official docs (SRC-002): coins launch on a **bonding curve** and
  trade toward a graduation threshold, at which liquidity migrates
  atomically to an AMM — the product's core loop is visible as progress
  (toward graduation) on every coin card.

### Patterns worth adapting

| # | Original pattern | Why it works | Richy Rich adaptation | Accessibility concerns | What stays original |
| --- | --- | --- | --- | --- | --- |
| P1 | Skin-in-the-game numbers on every post (position + profit) | Numbers gain trust when tied to real consequence | Surfaces that show "why this number" — running balance next to each entry; "cash in hand right now" proofs on the reconciliation screen | Dense small figures — must keep type sizes generous | All layout, copy, and our own numeric hierarchy |
| P2 | Live-updating feed with unobtrusive "N new" indicator | Presence and freshness without yanking attention | Ledger's "pending recurring entries" surface: calm "3 entries to confirm" affordance — presence, never interruption | Avoid motion-triggered vestibular issues; respect reduce-motion | Our restraint: finance ≠ casino |
| P3 | Progress-to-graduation on coin cards (bonding-curve progress) | Progress makes an abstract state legible | **Budget and savings-goal progress arcs**; month pacing lines (budget spent vs month elapsed) | Progress must also be numeric, not colour-only | No gambling framing, no "pump" language, no countdown pressure |
| P4 | Compact numeric notation (K-suffixes, subscript zeros) | Keeps columns aligned and scannable | Compact, localised number formatting (₹1.2L/₹1.2Lakh conventions per locale) with full figures on tap | Never sacrifice legibility — expand on focus/zoom | Our own formatting rules, verified with Indian format tests |
| P5 | One-tap primary actions (Create, Deposit) in header | The core action is always reachable | The **central add button** — record an entry from anywhere in ≤ 3 taps | ≥ 48 dp targets | Everything about our keypad and entry flow |
| P6 | Search-first discovery across the product | Retrieval is a first-class citizen | Global search (P0) across notes, payees, categories, amounts | Provide table alternatives | — |

### Observed and deliberately NOT adapted

- Urgency mechanics, competition leaderboards, deposit CTAs, and
  risk-normalising language ("trade carefully" next to casino-like energy)
  — antithetical to trustworthy personal finance.
- 18+ agreement modals — not applicable to our audience or product.

## 3. Audit — fomo / fomo.family (public landing page)

### Observed surfaces

- Hero: headline "where traders become legends." with dual CTAs
  ("Download app", "Start trading"); cross-device pitch ("trade from
  anywhere. never lose a beat." — open on phone, close on desktop).
- **Social-features grid** under "never miss out again," billing itself as
  "the only social-first trading app": LEADERBOARD, FEED, ALERTS, EASY
  ONBOARDING, ZERO COMPLEXITY (multichain, gas covered), ONE CLICK TO BUY
  (Apple Pay funding).
- Adoption claim: "4,000,000+ users". Footer: Product, Prices, Learn,
  Company, Legal columns (help center, release notes, fees, referral,
  affiliates, careers).
- **Voice:** deliberate lowercase headings throughout; casual, confident
  copy ("the rest of us").
- Trading requires an account (custodial, Apple Pay funding) — in-app
  trading screens were **not accessible** and are not audited.

### Patterns worth adapting

| # | Original pattern | Why it works | Richy Rich adaptation | Accessibility concerns | What stays original |
| --- | --- | --- | --- | --- | --- |
| F1 | Zero-complexity onboarding promise (no wallet, no new concepts) | Removes the fear barrier before value arrives | 3-field onboarding: name your account, pick a type, enter opening balance — no jargon, resumable | Keep focus order logical for TalkBack | All copy, our warm but precise voice (lowercase-casual ≠ our brand; we adopt the *clarity*, not the affect) |
| F2 | Feature grid with six plain-word promises | Users scan value, not features | An onboarding/value surface listing what Richy Rich guarantees: private, offline, exportable, correct | Plain language, real font sizes | Original wording |
| F3 | Dual CTA repeated at top/middle/bottom | The next action is always one screen away | The add-entry affordance omnipresent; backup nudges after milestones | Repetition must not become nagging | — |
| F4 | Cross-device continuity story | Mental model: "my things follow me" | Our equivalent honesty: local-first + encrypted backup/restore as the continuity story (not cloud sync) | — | No cloud claims |
| F5 | Casual confident typographic voice | Personality builds affection | A distinctive, human tone in copy — precise about numbers, warm about people | — | Our own voice: never financial-risk-flavoured |

## 4. What we did not access (honesty log)

- Signed-in trading UI of either product (wallet/account-gated).
- Native mobile app builds (app-store builds not installed in this research
  environment).
- Internal feeds requiring an account (e.g. personalised "Following" tabs).

If the owner can provide screen recordings or accessible test accounts in a
future session, the audit can extend — until then, no in-app claims are made
for either reference.

## 5. Synthesis — what "great" means for Richy Rich

1. **Numbers carry proof** (P1): every figure sits next to its meaning.
2. **Presence without pressure** (P2, F3): the app feels alive but never
   manufactures urgency.
3. **Progress made legible** (P3): budgets and goals read at a glance.
4. **One action always reachable** (P5, F3): recording an entry is the
   hero action of the product.
5. **Frictionless entry, honest exit** (F1, F4): onboarding in seconds;
   data export always available.
6. **A voice with personality** (F5): warm, precise, never casino.

Related: `DESIGN_PHILOSOPHY.md`, `VISUAL_IDENTITY.md`,
`../research/SOURCE_REGISTER.md` (SRC-001…003, 015, 016).
