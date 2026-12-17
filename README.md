# Richy Rich

> **Your money. Every entry. Accounted for.**

![status](https://img.shields.io/badge/status-planning-blue)
![visibility](https://img.shields.io/badge/visibility-public-brightgreen)
![license](https://img.shields.io/badge/license-all--rights--reserved-lightgrey)
![app code](https://img.shields.io/badge/application%20code-not%20in%20this%20phase-informational)

Richy Rich is a premium personal accounting, bookkeeping and financial
record-keeping application — designed for people who genuinely care about their
finances and want to maintain meticulous, accurate records of their money. It
should feel like a sophisticated, beautifully engineered financial product, not
an expense tracker, a spreadsheet in an app shell, or an outdated banking UI.

## What this repository is

This is the **planning and permanent project-memory repository** for Richy
Rich. It contains:

- The complete, implementation-ready **product blueprint** (vision, audience,
  personas, journeys, feature catalogue, MVP scope, roadmap, metrics).
- The **UI/UX research and design direction** (reference audit, design
  philosophy, design system plan, navigation and interaction specifications).
- The **technical architecture** (system architecture, technology decisions,
  database schema, and the accounting engine specification with worked
  examples).
- The **business and delivery plan** (business model, monetisation, pricing,
  go-to-market, launch, legal research, testing strategy, APK distribution).
- The **context-preservation system** that allows any future contributor or AI
  agent to continue the project without access to earlier conversations.

> **⚠️ Planning only — no application code.** Per the Master Project
> Foundation Directive, this repository deliberately contains **no application
> implementation, no screens, and no runnable app code**. The only executable
> script is `scripts/check_docs.py`, a CI documentation-integrity checker.
> Implementation begins in a future phase after the pending decisions in
> `docs/context/PENDING_DECISIONS.md` are approved.

## Current status

**Phase 0 — repository and planning infrastructure** is complete. Planning
documents across product, design, architecture, engineering and business were
produced in session S-001 (2026-12-17). The project is now awaiting the
pending user decisions listed in `docs/context/PENDING_DECISIONS.md` before
Phase 1 (technology approval) can close and implementation planning converts
to execution. See `PROJECT_STATE.md` for the authoritative snapshot.

## Start here (AI agents and new contributors)

The repository is the single source of truth; never rely on chat history.

1. Read [`docs/context/CONTEXT_RECOVERY.md`](docs/context/CONTEXT_RECOVERY.md) — the mandatory recovery protocol.
2. Read [`PROJECT_STATE.md`](PROJECT_STATE.md) — the authoritative current snapshot.
3. Read [`MASTER_CONTEXT.md`](MASTER_CONTEXT.md) — the full project context.
4. Read [`HANDOFF.md`](HANDOFF.md) — what the last session did and the exact next actions.
5. Read [`docs/context/CHAT_STARTER_PROMPT.md`](docs/context/CHAT_STARTER_PROMPT.md) — a paste-ready prompt for a fresh AI session.

## Documentation index

| Area | Documents |
| --- | --- |
| Product | [`docs/product/`](docs/product/PRODUCT_VISION.md) — vision, requirements, audience, personas, journeys, feature catalogue, MVP scope, roadmap, success metrics, competitor analysis |
| Design | [`docs/design/`](docs/design/DESIGN_PHILOSOPHY.md) — philosophy, reference audit, visual identity, design system plan, information architecture, navigation, interaction, accessibility, animation |
| Architecture | [`docs/architecture/`](docs/architecture/SYSTEM_ARCHITECTURE.md) — system architecture, technology decisions, data architecture, database schema, accounting engine, transaction lifecycle, offline-first, backup, security, sync, API, application structure |
| Features | [`docs/features/`](docs/features/DASHBOARD.md) — per-feature specifications (dashboard, accounts, transactions, ledger, budgets, analytics, …) |
| Engineering | [`docs/engineering/`](docs/engineering/DEVELOPMENT_PREREQUISITES.md) — prerequisites, implementation sequence, coding standards, testing, performance, release engineering, APK distribution, troubleshooting |
| Business | [`docs/business/`](docs/business/BUSINESS_MODEL.md) — business model, monetisation, pricing, go-to-market, launch, acquisition, support, legal |
| Research | [`docs/research/RESEARCH_INDEX.md`](docs/research/RESEARCH_INDEX.md) — research index, source register, open questions |
| Context | [`docs/context/SESSION_LOG.md`](docs/context/SESSION_LOG.md) — session log, context recovery, current priorities, pending decisions, next-chat instructions, chat starter prompt, final audit |

## Product principles

1. **Accounting correctness** — the books always balance; money is never
   represented with floating-point arithmetic.
2. **Exceptional UI/UX** — the design quality of an outstanding consumer
   product, without ever compromising accuracy.
3. **Financial clarity** — answers first, data entry without ceremony.
4. **User privacy and control** — local-first data, no bank credentials,
   export is never held hostage.
5. **An effortless everyday experience** — recording an entry takes seconds.

## Repository structure

```text
richy-rich-ledger/
├── README.md                  ← you are here
├── PROJECT_STATE.md           ← authoritative current status
├── MASTER_CONTEXT.md          ← complete project context
├── HANDOFF.md                 ← session handoff and next actions
├── CHANGELOG.md               ← notable documentation changes
├── DECISIONS.md               ← decision register
├── CONTRIBUTING.md            ← contribution and commit conventions
├── SECURITY.md                ← security policy and rules
├── LICENSE_DECISION.md        ← licensing analysis (decision pending)
├── docs/
│   ├── product/    design/    architecture/
│   ├── features/   engineering/   business/
│   ├── research/   context/
└── .github/
    ├── ISSUE_TEMPLATE/        ← bug and feature templates
    ├── pull_request_template.md
    ├── labels.yml             ← declarative label registry
    └── workflows/             ← docs-integrity CI check
```

## License

**All rights reserved.** A public repository is not automatically open-source
software. No open-source licence has been selected, and none will be applied
without the owner's explicit approval. See
[`LICENSE_DECISION.md`](LICENSE_DECISION.md) for the full analysis.

## Security

See [`SECURITY.md`](SECURITY.md). Short version: never commit tokens, API
keys, passwords, `.env` files or Android signing keys to this repository.
Secret scanning and push protection are enabled.
