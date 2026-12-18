# MASTER_CONTEXT.md

> Complete, durable project context for Richy Rich. A fresh contributor or AI
> agent with **no access to any earlier conversation** must be able to
> understand the project entirely from this repository. This file records the
> vision, constraints, decisions and reasoning; for *current status* read
> `PROJECT_STATE.md`, for *what to do next* read `HANDOFF.md`.

## 1. Project identity

- **Product:** Richy Rich — a premium personal accounting, bookkeeping and
  financial record-keeping application.
- **Tagline:** *Your money. Every entry. Accounted for.*
- **Ambition:** one of the best personal accounting applications available —
  a sophisticated, beautifully engineered financial product people genuinely
  enjoy using.
- **It must NOT feel like:** an ordinary expense tracker; a spreadsheet
  wrapped in a mobile interface; an outdated banking application; generic
  AI-generated fintech design.
- **Initial geographic market:** India (₹ as primary currency). **Long-term
  ambition:** international distribution. Architecture and design must
  support internationalisation (multiple currencies, localised dates and
  number formats, translation-ready copy) from the beginning.

## 2. Product principles (non-negotiable)

1. **Accounting correctness** — the books always balance; authoritative money
   values are never stored in floating-point arithmetic.
2. **Exceptional UI/UX** — design quality of an outstanding consumer product.
   Beautiful design must never compromise accounting accuracy.
3. **Financial clarity** — answers first; clear numerical hierarchies.
4. **User privacy and control** — local-first data; no bank credentials; data
   export is a right, not a paid feature.
5. **An effortless everyday experience** — recording an entry takes seconds.

## 3. The owner's original preferences and constraints

Recorded verbatim in spirit from the Master Project Foundation Directive
(2026-12-17). These are owner-stated constraints, not agent preferences:

- The **first shipping application must be an Android APK**, distributed
  **directly from our own website**; no mandatory Play Store or App Store
  distribution at the beginning.
- **Offline-first:** basic functionality must never depend on cloud
  connectivity. Avoid unnecessary infrastructure. Cloud synchronisation is a
  future capability requiring a separate cost and security assessment.
- **Never request:** banking passwords, UPI PINs, OTPs, net-banking
  credentials or unnecessary sensitive financial information. No automatic
  bank scraping, banking integrations or payment execution without a separate
  feasibility, security and regulatory review.
- **Never hold a user's financial records hostage:** no paywall on essential
  bookkeeping, basic ledger access, or export of personal financial data.
- **Monetisation intent:** freemium. Pricing **hypotheses** (explicitly *not*
  final decisions): Free ₹0, Pro ₹499/year, Lifetime Founder Access ₹999.
  Lifetime-plan economics must be evaluated carefully against recurring
  infrastructure costs.
- **UI/UX primary references:** the **FOMO** meme-coin trading app and
  **Pump.fun**. The intention is to study *why* their experiences work and
  adapt ideas into original personal-accounting experiences — **never**
  pixel-for-pixel copies, and never copied logos, assets, illustrations,
  protected source code or branded components.
- **Working model:** the owner uses multiple AI conversations and accounts
  with limited token capacity. The **repository is the permanent project
  memory**; conversations are disposable working environments.
- **Authorship:** all commits must be authored by the owner's GitHub
  identity (`hello-aditya-dev`), never by an agent identity.
- **Budget:** no spending without explicit permission. No domain purchases or
  paid service registrations during the planning phase.

## 4. Target audience (initial focus)

- Individuals who meticulously track their finances.
- People with multiple bank accounts.
- Freelancers and independent professionals.
- People who track both cash and digital money.
- Financially organised individuals who maintain personal records.
- Users who appreciate exceptional software design.

Market context: the popular Indian auto-tracking apps built on SMS reading
have withered (Walnut was folded into Axio, which now focuses on credit —
see `docs/research/SOURCE_REGISTER.md` SRC-017), leaving meticulous manual
trackers underserved by dated, cluttered or cloud-dependent apps.

## 5. Scope of the current assignment — PLANNING ONLY

The repository is a planning and project-management repository. During this
phase the following are **prohibited**: building the Android application,
generating an APK, implementing screens, writing the accounting engine or
database code, creating production components, backend implementation,
spending money, committing secrets, or claiming unverified accomplishments.

Allowed: documentation, diagrams, research, architecture proposals, data
models on paper, implementation plans, repository templates, checklists and
decision registers. The executable code in this repository is limited to
tooling, never application code: `scripts/check_docs.py` (CI documentation
integrity checker) and `scripts/verification/` (the accounting
specification's independent verification harness, authorised by the Phase 0.1
directive and recorded in DECISIONS.md D-002 amendment).

## 6. Accounting direction

- An **internal double-entry architecture** behind simple income/expense
  screens (proposed decision D-005): every transaction is a balanced journal
  entry with at least two postings; sum of debits always equals sum of
  credits; running balances derive from the journal, never from mutated
  fields.
- **Money as signed integers in minor units** (proposed D-006): paise, cents,
  and non-2-decimal currencies (JPY = 0, BHD/KWD = 3) handled via per-currency
  exponents. No floating-point for authoritative values.
- **Immutability and audit trail:** corrections via reversal entries;
  deletion does not exist — a void appends a linked counter-entry and both
  stay in the journal (the pair nets to zero; "voided" is a display state,
  never a balance filter); every entry keeps its history.
- The full specification, including the mandatory set of **15+ worked
  examples** (income ₹10,000, expense ₹2,000, transfers, credit card purchase
  and repayment, refund, split, opening balance, reversal, edit, void,
  multi-currency, zero/invalid, duplicate posting, interrupted write), is in
  `docs/architecture/ACCOUNTING_ENGINE.md`. The accounting architecture must
  not be marked complete without these rules defined.

## 7. UI/UX direction

- Reference audit completed for **Pump.fun** (public web app) and **FOMO**
  (identified as `fomo.family`, a social-first memecoin trading app — the
  owner should confirm this identification, see open questions). Full audit:
  `docs/design/DESIGN_REFERENCE_AUDIT.md`.
- Patterns worth adapting (with honest caveats about what was accessible):
  skin-in-the-game numbers on pump.fun callout cards, live activity feeds,
  bold numerical hierarchy, progress visualisation, one-tap primary actions,
  lowercase-casual branded voice (fomo), frictionless onboarding, 48dp+
  targets.
- Desired visual language: premium fintech aesthetic; sophisticated
  typography; generous whitespace; high-quality data visualisation; distinct
  account representations; dark **and** light themes; refined motion and
  appropriate haptics.
- Avoid: generic AI fintech look; conventional dashboard templates; excessive
  gradients and glass effects; motion that makes numbers harder to read.

## 8. Technical direction (recommendation pending owner approval)

- Framework comparison completed — Kotlin + Jetpack Compose vs React Native
  + TypeScript vs Flutter — across 14 criteria
  (`docs/architecture/TECHNOLOGY_DECISIONS.md`). **Recommendation: Kotlin +
  Jetpack Compose**, with Flutter as the strong runner-up if future iOS from
  a single codebase becomes a priority. The user has React/TypeScript
  experience, but familiarity must not drive the choice.
- Local SQLite database as single source of truth (SQLDelight recommended,
  Room acceptable — D-008); reactive UI; pure-Kotlin domain/accounting layer
  that is unit-testable on the JVM.
- Full architecture set: `docs/architecture/` (system, data, database schema,
  transaction lifecycle, offline-first, backup and restoration, security,
  synchronisation plan, API, application structure).

## 9. Business direction

Freemium model; free core includes the full ledger and export. Pro tier for
advanced analytics, reports, saved filters, optional cloud backup and
synchronisation, premium customisation. Pricing hypotheses ₹0 / ₹499/year /
₹999 lifetime — to be validated against competitor pricing research
(`docs/business/PRICING_STRATEGY.md`). India-first go-to-market; the initial
objective is to validate demand, acquire real users and secure the first
paying customers. No invented growth or conversion numbers; research
scenarios clearly separate researched figures from assumptions.

## 10. Security and privacy absolutes

Never commit tokens, API keys, passwords, `.env` files or Android signing
keys to this repository. No private personal information in a public repo.
For the future application: local data encryption, Android Keystore, biometric
app lock, encrypted backups, privacy-by-design, DPDP Act 2023 alignment
(DPDP Rules 2025 notified Nov 2025; phased commencement — main operating
duties mid-May 2027, re-verified 2026-12-17 — see
`docs/business/LEGAL_AND_COMPLIANCE.md`).

## 11. Rejected approaches (do not revisit without owner authorisation)

| Rejected approach | Reason |
| --- | --- |
| Floating-point for money | Rounding errors are unacceptable in accounting; integer minor units instead |
| Auto-selecting a permissive open-source licence | Public visibility ≠ open source; commercial ownership is intended |
| Building the application during planning | The directive explicitly prohibits implementation in this phase |
| Bank scraping / banking integrations in MVP | Requires separate feasibility, security and regulatory review |
| Mandatory cloud connectivity | Offline-first is a core principle |
| Charging for download, ledger access or export | Never hold a user's financial records hostage |
| Choosing React Native purely for familiarity | Needs an honest comparison; recommendation went another way |
| One enormous commit / uncheckpointed work | Interruptions are inevitable; small verified checkpoints |
| Force-push or history rewriting | Repository safety rules; append-only history |

## 12. Important research findings (snapshot, 2026-12-17)

Full citations: `docs/research/SOURCE_REGISTER.md`.

- India's DPDP Rules 2025 were notified in mid-November 2025, and
  commencement is **phased** (re-verified Phase 0.1, SRC-020..022):
  Consent Manager registration (Rule 4) has applied since 13 November
  2026; the main operating duties (notice, security, breach reporting,
  retention) commence mid-May 2027 — compliance planning must land before
  the website/payments launch.
- Walnut was folded into Axio and the brand now focuses on credit; the
  automatic-SMS tracking category has largely collapsed in India (SRC-017).
- Competitor pricing (India, Nov 2026): Money Manager ₹1,799/year, Fold
  ₹999/year (lifetime ₹24,999), YNAB ₹9,900/year equivalent, Goodbudget
  $80/year, Monavio $36–84/year (SRC-011). Richy Rich's ₹499/year hypothesis
  undercuts most of the serious competition.
- Razorpay payments cost a flat 2% platform fee (UPI has zero MDR) plus 18%
  GST on the fee (SRC-006).
- GitHub Releases allow files up to 2 GiB with unlimited bandwidth — viable
  free APK distribution for betas (SRC-005).
- Android 13+ gates sideloaded apps out of accessibility/device-admin
  "restricted settings" unless the user explicitly allows them — relevant to
  install UX and trust (SRC-004).

## 13. Outstanding questions

See `docs/research/OPEN_QUESTIONS.md` — highest priority: confirming the FOMO
reference identity, licensing choice, framework approval, and pricing
validation method.

## 14. How work happens here

AI sessions are short, interruptible and stateless between conversations.
The mandatory checkpoint protocol (work unit → verify → update
`PROJECT_STATE.md` → append `docs/context/SESSION_LOG.md` → commit → push →
verify remote) is defined in `docs/context/CONTEXT_RECOVERY.md`. The last
verified remote commit is always the recovery baseline.

## 15. Terminology

- **Journal entry / postings** — one transaction, at least two balanced lines
  (debit/credit) to accounts.
- **Minor units** — the smallest currency unit (₹1 = 100 paise); integers.
- **Chart of accounts** — user's accounts and categories modelled uniformly
  as accounts of types: asset, liability, income, expense, equity.
- **Void** — a linked counter-entry that stays in the journal together
  with the original; the pair nets to zero and "voided" is a derived
  display state, never a balance filter.
- **Reversal** — a mirror journal entry linked to the entry being corrected.
- **Idempotency key** — unique client-generated key preventing duplicate
  posting of the same transaction.
- **Base currency** — the reporting currency (₹ initially); per-transaction
  original currency preserved.
- **Recovery baseline** — the latest verified remote commit on `main`.
