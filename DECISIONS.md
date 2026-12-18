# DECISIONS.md

> Decision register for Richy Rich. Every important decision carries a unique
> ID, its context, the options considered, reasoning, trade-offs and a
> status. A decision may only move from **proposed** to **approved** with
> explicit owner authorisation (stated in chat or in a commit by the owner).
> Superseded decisions are kept for the audit trail, never deleted.

| ID | Title | Status |
| --- | --- | --- |
| D-001 | Public GitHub repository `richy-rich-ledger` under `hello-aditya-dev` | Approved |
| D-002 | Planning-only phase: no application code in this repository | Approved (amended S-002) |
| D-003 | Commits authored by the owner's identity, never an agent identity | Approved |
| D-004 | Licensing: remain all-rights-reserved until explicit owner approval | Proposed |
| D-005 | Internal double-entry accounting engine behind simple UX | Proposed |
| D-006 | Money represented as integers in minor units | Proposed |
| D-007 | Recommended stack: Kotlin + Jetpack Compose (pending owner approval) | Proposed |
| D-008 | Local-first SQLite; SQLDelight preferred, Room acceptable | Proposed |
| D-009 | Direct APK distribution from website; GitHub Releases for betas | Proposed |
| D-010 | Freemium; free core includes full ledger and export | Proposed |
| D-011 | Offline-first; cloud sync is a future optional paid capability | Proposed |
| D-012 | Categories modelled as accounts in the chart of accounts | Proposed |
| D-013 | Verification harness lives in the planning repository | Approved (owner directive, Phase 0.1) |
| D-014 | Network architecture Option A: no INTERNET permission in the app | Proposed (ratification pending) |
| D-015 | FX carrying policy: weighted-average cost; net worth at book value | Proposed (audit recommendation) |
| D-016 | Loans are P1; licences verified offline via Ed25519 keys | Proposed (audit recommendation) |

---

## D-001 — Public GitHub repository `richy-rich-ledger`

- **Date:** 2026-12-17 · **Status:** Approved
- **Context:** the Master Project Foundation Directive requires a new PUBLIC
  repository on the owner's account, preferred name `richy-rich-ledger`, to
  serve as permanent project memory.
- **Options considered:** private repository; repository under an agent
  account; public repository on the owner's account.
- **Selected:** public repository `hello-aditya-dev/richy-rich-ledger`,
  created via the GitHub API on 2026-12-17 and verified
  (`private: false`, `visibility: public`).
- **Reasoning:** owner directive; public visibility enables future community
  engagement while the licence analysis keeps commercial ownership intact.
- **Trade-offs:** planning content becomes publicly readable; mitigated by the
  rule that no private personal information or secrets are committed.

## D-002 — Planning-only phase

- **Date:** 2026-12-17 · **Status:** Approved (amended in S-002, Phase 0.1)
- **Context:** the directive explicitly prohibits application implementation
  in this phase (no screens, no engine, no APK, no backend).
- **Selected:** this repository contains documentation, research, diagrams and
  project-management templates only.
- **S-002 amendment (owner-directed via the Phase 0.1 directive):** the
  owner explicitly authorised **small, isolated verification utilities**
  that validate the documented accounting model. Accordingly,
  `scripts/verification/` (the independent double-entry reference model,
  worked-example suite E1–E33, property tests P01–P12, business-economics
  arithmetic) is a permitted exception — specification tooling, never
  application code. The prohibition on application implementation is
  otherwise unchanged; the future development repository remains the home
  for the application.
- **Reasoning:** sequencing discipline — approvals for framework, licence and
  scope precede code.
- **Consequences:** implementation work happens in the development
  repository; the transition is a Phase 1 exit criterion in the roadmap.

## D-003 — Commits authored by the owner's identity

- **Date:** 2026-12-17 · **Status:** Approved
- **Context:** the owner explicitly instructed that the author of all commits
  be the owner ("the author should be mine"), not the sandbox default
  identity ("Z User").
- **Selected:** repository-local git configuration:
  `user.name = hello-aditya-dev`,
  `user.email = 299453785+hello-aditya-dev@users.noreply.github.com`
  (GitHub's privacy-preserving commit email for the account, which makes
  GitHub attribute commits and avatars to the account).
- **Reasoning:** correct authorship and attribution without exposing the
  owner's private email.
- **Consequences:** AI sessions must not override the local git identity; the
  GitHub API commit listing must show `hello-aditya-dev` as author.

## D-004 — Licensing: all rights reserved until explicit approval

- **Date:** 2026-12-17 · **Status:** Proposed (owner decision required)
- **Context:** a public repository does not automatically become open source.
  The directive forbids automatically selecting a permissive open-source
  licence and requires a documented analysis.
- **Options considered:** no licence (all rights reserved by default);
  MIT/Apache-2.0 (permissive OSS); BSL/Polyform (source-available); dual
  licensing.
- **Selected (proposed):** keep the repository unlicensed (all rights
  reserved) for now; select a licence only after owner approval and, ideally,
  professional legal review. See `LICENSE_DECISION.md`.
- **Trade-offs:** no community reuse of the material (acceptable — this is a
  commercial product's planning repository).

## D-005 — Internal double-entry accounting engine

- **Date:** 2026-12-17 · **Status:** Proposed
- **Context:** users interact via simple income/expense screens, but the
  directive demands accounting correctness above all.
- **Options considered:** single-entry tables with balance fields; full
  double-entry journal; hybrid.
- **Selected (proposed):** double-entry journal core — every transaction is a
  balanced journal entry; balances always derived, never stored as
  authoritative state. See `docs/architecture/ACCOUNTING_ENGINE.md`.
- **Trade-offs:** more complex than single-entry; worth it because it makes
  transfers, refunds, reversals, credit cards and multi-currency correct by
  construction.

## D-006 — Money as integer minor units

- **Date:** 2026-12-17 · **Status:** Proposed
- **Context:** floating-point arithmetic cannot represent money exactly.
- **Selected (proposed):** signed 64-bit integers in minor units with a
  per-currency exponent (ISO 4217 conventions, e.g. JPY = 0, KWD/BHD = 3).
- **Trade-offs:** formatting/conversion discipline required at the edges; no
  binary-decimal rounding errors in the books.

## D-007 — Recommended stack: Kotlin + Jetpack Compose

- **Date:** 2026-12-17 · **Status:** Proposed (owner approval required)
- **Context:** first target is an Android-only APK with exceptional
  animation/UX quality, offline-first storage and a rigorous accounting core.
- **Options considered:** Kotlin + Jetpack Compose; React Native +
  TypeScript; Flutter. Compared across 14 criteria.
- **Selected (proposed):** Kotlin + Jetpack Compose, with a pure-Kotlin
  domain layer and SQLDelight. Flutter is the runner-up if iOS from one
  codebase becomes a priority. Full comparison and reasoning:
  `docs/architecture/TECHNOLOGY_DECISIONS.md`.
- **Trade-offs:** Android-only for the near term (matching the stated
  distribution plan); the user's React experience does not transfer directly,
  which the comparison deliberately does not let dominate.

## D-008 — Local-first SQLite database

- **Date:** 2026-12-17 · **Status:** Proposed
- **Selected (proposed):** SQLite as the local single source of truth;
  SQLDelight preferred (schema as SQL, JVM-testable, KMP optionality), Room
  acceptable. Schema: `docs/architecture/DATABASE_SCHEMA.md`.

## D-009 — Direct APK distribution; GitHub Releases for betas

- **Date:** 2026-12-17 · **Status:** Proposed
- **Selected (proposed):** direct APK from the product website later;
  GitHub Releases for early beta distribution (files up to 2 GiB, free,
  unlimited bandwidth — SRC-005). Signed releases with published SHA-256
  checksums. Plan: `docs/engineering/APK_DISTRIBUTION.md`.

## D-010 — Freemium with free core ledger and export

- **Date:** 2026-12-17 · **Status:** Proposed
- **Selected (proposed):** free tier permanently includes complete
  bookkeeping, ledger access and export; Pro (₹499/yr hypothesis) covers
  advanced analytics, reports, saved filters, optional cloud backup/sync and
  customisation; Lifetime Founder (₹999 hypothesis) evaluated cautiously
  against recurring costs. Pricing research: `docs/business/PRICING_STRATEGY.md`.

## D-011 — Offline-first; cloud sync optional and future

- **Date:** 2026-12-17 · **Status:** Proposed
- **Selected (proposed):** all core functionality works with no network;
  synchronisation is a later, separately assessed (security + cost + privacy)
  capability, likely a paid option. Plan: `docs/architecture/SYNCHRONISATION_PLAN.md`.

## D-012 — Categories as accounts

- **Date:** 2026-12-17 · **Status:** Proposed
- **Context:** personal finance apps usually bolt a "category" field onto
  transactions, which double-entry accounting models natively.
- **Selected (proposed):** income/expense **categories are accounts** in the
  chart of accounts (optionally hierarchical); tags remain a separate
  many-to-many layer. This removes duplicated concepts and makes category
  reports journal-derived.

## D-013 — Verification harness lives in the planning repository

- **Date:** 2026-12-17 (Phase 0.1) · **Status:** Approved (owner-directed)
- **Context:** the Phase 0.1 directive explicitly authorises "small,
  isolated verification utilities that validate the documented accounting
  model" and demands reproducible evidence.
- **Selected:** `scripts/verification/` — an independent reference model,
  the E1–E33 worked-example suite, P01–P12 property tests and the
  business-economics arithmetic; deterministic, stdlib-only, run by
  `run_all.py`. It is the acceptance baseline the future `core:domain`
  test suite must reproduce.
- **Consequences:** amends D-002's "no executable code" rule for exactly
  this class of tooling; application code still never enters this
  repository.

## D-014 — Network architecture Option A: no INTERNET permission

- **Date:** 2026-12-17 (Phase 0.1) · **Status:** Proposed (ratification
  pending — PENDING-1)
- **Context:** the v1 foundation claimed "cannot phone home" while
  planning in-app payments, crash upload, cloud backup, FX lookups and
  update checks — impossible together (finding F-009).
- **Selected (proposed):** declare **no INTERNET permission**. Payments
  via browser checkout + offline-verified Ed25519 licence keys; cloud
  backup via the user's own cloud app through the share sheet; manual
  FX rates; browser update hand-off; crash reporting dropped. The only
  capability requiring the alternative (Option B: declared network) is
  multi-device sync — already gated behind D-011's assessment, and if
  approved it ships as a clearly messaged major update.
- **Trade-offs:** verifiable privacy guarantee and zero attack surface
  versus in-app convenience flows; renewals become annual passes with
  local reminders rather than auto-charging mandates.

## D-015 — FX carrying policy: weighted-average cost; net worth at book value

- **Date:** 2026-12-17 (Phase 0.1) · **Status:** Proposed (audit
  recommendation, harness-proven)
- **Context:** three inconsistent conversion bases were in circulation
  and E12 silently buried a basis gain (findings F-007/F-008).
- **Selected (proposed):** FX accounts carry (native, base book value);
  out-flows release at the running average rate with explicit realised
  FX gain/loss postings; refunds reverse at original rates; net worth
  converts at book value; the market view is a derived disclosure;
  revaluation entries are specified for post-MVP only.
- **Evidence:** harness E12, E24–E27, E33, P06, P12 — all green.

## D-016 — Loans are P1; entitlements verified offline via signed keys

- **Date:** 2026-12-17 (Phase 0.1) · **Status:** Proposed (audit
  recommendation)
- **Context:** loan priority was contradictory (P0 in one document, P1
  in two, absent from the MVP list — F-011); Pro entitlements had no
  design at all (F-010).
- **Selected (proposed):** loans resolved to **P1** (ACC-07) — the MVP
  already exercises liability mechanics via credit cards; EMI treatment
  is its own first-follow-up release. Pro entitlements use
  Ed25519-signed licence keys verified offline (see
  `docs/architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`).
- **Owner override:** the owner may promote loans into the MVP or reject
  the licence model; both are product decisions the audit deliberately
  routes rather than takes (PENDING-2, and the payment design's own
  ratification rides with PENDING-1).

## D-017 — Implementation start; development repository `richy-rich-app`

- **Date:** 2026-12-17 (S-003) · **Status:** Owner-directed (chat);
  formal register ratification invited
- **Context:** pending decision 7 (implementation start) was the only
  hard blocker; the starter prompt also requires a development
  repository separate from this planning repository, but no name was
  ever fixed.
- **Selected:** the owner directed implementation to begin in chat
  ("Treat it as the master development directive… begin implementation
  in the exact sequence specified. Every meaningful step must be
  documented, committed and pushed"), which per this register's own
  rules (explicit owner chat instruction) resolves PENDING-7. The
  development repository is **`hello-aditya-dev/richy-rich-app`**
  (public; application id `io.github.helloadityadev.richyrich` per the
  starter prompt). The same directive instructs following the starter
  prompt verbatim, so the recommended stack (D-007: Kotlin + Compose,
  SQLDelight, minSdk 26) and the Option A network posture (D-014) are
  **implemented as directed**; their formal register ratification
  remains invited and is unchanged in substance.
- **Recorded effects:** Phase 1 (implementation) is open; Track 0 of
  the backlog ran to completion-with-two-open-measurements (ADR-0001 in
  the dev repo); all work lands in the development repository with
  this repository as permanent memory.
- **Owner override:** none expected; the owner may rename the
  development repository or adjust the directive at any time before
  external users depend on it.
