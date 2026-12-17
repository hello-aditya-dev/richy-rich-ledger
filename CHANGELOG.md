# Changelog

All notable changes to this repository's documentation are recorded here.
Format based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project's planning documentation tracks versions as
`major.minor.patch` where `minor` marks a completed planning milestone.

## [0.1.0] — 2026-12-17

### Added

- Public repository `richy-rich-ledger` created, configured and verified;
  secret scanning, push protection and private vulnerability reporting
  enabled; topics and labels configured.
- Project foundation: `README.md`, `MASTER_CONTEXT.md`, `PROJECT_STATE.md`,
  `HANDOFF.md`, `DECISIONS.md`, `CONTRIBUTING.md`, `SECURITY.md`,
  `CHANGELOG.md`, `LICENSE_DECISION.md`.
- Context-preservation system under `docs/context/`: session log, context
  recovery protocol, current priorities, pending decisions, next-chat
  instructions, chat starter prompt.
- Research register under `docs/research/`: research index, source register
  (17 sources, all accessed 2026-12-17), open questions.
- GitHub infrastructure: issue templates (bug, feature), issue-template
  config, pull-request template, declarative label registry, and a
  `docs-integrity` CI workflow with `scripts/check_docs.py`.
- Product specification: vision, functional and non-functional
  requirements, target audience, personas, user journeys, competitor
  analysis (India, sourced), feature catalogue, MVP scope with release
  gates, 13-phase roadmap with a Mermaid dependency graph, and success
  metrics with clearly labelled hypotheses.
- Feature specifications: 16 documents under `docs/features/` covering
  dashboard, accounts, transactions, ledger, categories and tags,
  transfers, recurring entries, analytics, budgeting, reports and exports,
  multi-currency, net worth, savings goals, search and filters, security
  and privacy, and settings.
- UI/UX research and design direction: reference audit of Pump.fun and the
  FOMO app (public surfaces only, honesty log for the inaccessible ones),
  design philosophy, proposed visual identity tokens, design system plan,
  information architecture with sitemap, navigation specification
  (4 tabs + central add), interaction specification, accessibility
  commitments and animation guidelines.
- Technical architecture: system architecture (layered, journal-first),
  framework comparison across 14 criteria with a Kotlin + Jetpack Compose
  recommendation (proposed, pending approval), data architecture, SQLite
  database schema, application structure, internal API contracts, and the
  offline-first, backup/restoration, synchronisation-assessment and
  security-architecture plans.
- Accounting engine specification: double-entry core, integer minor units,
  invariants INV-1..INV-8, validation rules, editing/voiding policies, and
  all 15 mandatory worked examples (income, expense, transfer, credit-card
  purchase and repayment, refund, split, opening balance, reversal, edit,
  void, multi-currency with FX residuals, invalid-entry rejection,
  duplicate prevention, interrupted-write atomicity) — each mechanically
  verified by simulation during documentation.
- Engineering delivery plan: development prerequisites and device matrix,
  exact implementation sequence with verification gates, coding standards
  (no floats for money; journal immutability), complete testing strategy
  with release gates, 13 measurable performance budgets, release
  engineering pipeline, direct-APK distribution plan (sideloading
  guidance, signing, checksums, update mechanism, rollback), and a
  troubleshooting playbook.
- Business and legal planning: freemium business model with guarantees,
  monetisation and payment processing (Razorpay 2% + GST research),
  pricing strategy against the sourced competitor landscape, go-to-market
  channels, phased launch plan, customer acquisition funnel, support
  strategy, and India legal/compliance research (DPDP Act 2023 and
  DPDP Rules 2025, notified 14 Nov 2025, enforcement 14 May 2027).
- Stage F audit: final audit report (`docs/context/FINAL_AUDIT.md`)
  verifying the directive's quality checklist against actual contents;
  full-history secret scan; GitHub API verification of every commit's
  authorship; final state, handoff, session log and priorities updated.
