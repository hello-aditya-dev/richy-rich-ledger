# IMPLEMENTATION_STARTER_PROMPT.md

> A complete, paste-ready prompt for a fresh AI session that will begin
> building the Richy Rich Android application. It is self-sufficient: it
> does not require this or any earlier conversation. **It is NOT to be
> executed during the planning phase** — implementation begins only on the
> owner's explicit authorisation (pending decision 5).

---

Copy everything below this line into the new chat.

---

I am the owner of **Richy Rich**, a premium personal accounting
application for Android. All planning, architecture, design, business and
legal groundwork is complete and lives in a public GitHub repository
that is the project's permanent memory. Your job is to begin
implementation in a **new development repository**, following the approved
blueprint exactly. Do not re-derive what the blueprint already decides.

## Step 1 — Recover context from GitHub (mandatory, before any code)

1. Clone the planning repository:
   `git clone https://github.com/hello-aditya-dev/richy-rich-ledger.git`
   and read, in this order:
   - `README.md` → `PROJECT_STATE.md` → `MASTER_CONTEXT.md` → `HANDOFF.md`
   - `docs/context/IMPLEMENTATION_READINESS.md` (the audit conclusion —
     what is approved, proposed, verified, unverified, blocking)
   - `docs/context/IMPLEMENTATION_BACKLOG.md` (your exact task order)
   - `docs/audits/PHASE_0_1_CRITICAL_AUDIT.md` (what was wrong in v1 and
     how it was fixed — read before touching the accounting code)
2. Read the architecture set you are implementing:
   `docs/architecture/` — especially `ACCOUNTING_ENGINE.md` (E1–E33),
   `DATABASE_SCHEMA.md` (v0.2), `TRANSACTION_LIFECYCLE.md`,
   `OFFLINE_FIRST_ARCHITECTURE.md` (Option A),
   `PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`, `SECURITY_ARCHITECTURE.md`,
   `BACKUP_AND_RESTORATION.md`, `TECHNOLOGY_DECISIONS.md` § 5 (the
   stack), `APPLICATION_STRUCTURE.md` (module layout).
3. Verify the accounting baseline reproduces:
   `python3 scripts/verification/run_all.py` must print
   `ALL CHECKS PASSED` (46 checks).

## Step 2 — Set up the development repository

- Create a **separate** development repository (the planning repository is
  never the code repository). Keep the planning repo as project memory.
- Configure git authorship to the owner's identity: `user.name
  hello-aditya-dev`, `user.email
  299453785+hello-aditya-dev@users.noreply.github.com`. Never commit with
  an agent identity. Never put credentials in remote URLs, commits or
  files.
- CI (build + unit tests) from the very first commit. Editorconfig,
  ktlint/detekt and conventional commits before the first feature line.

## Step 3 — Follow the approved architecture (do not invent)

- **Stack:** Kotlin + Jetpack Compose (Material 3 as foundation only),
  SQLDelight, Hilt, Coroutines + Flow, Navigation-Compose, BiometricPrompt,
  Android Keystore + platform AES-256-GCM + standard Argon2id. minSdk 26.
  Module layout per `APPLICATION_STRUCTURE.md` (`core:domain` pure
  Kotlin, zero Android imports).
- **Accounting model (non-negotiable):** append-only double-entry
  journal; balances = sum of ALL postings (no status filters; postings
  exist only for committed entries); void = linked mirror entry,
  "voided"/"corrected" are derived display states; refunds = partial
  reversals with cumulative caps; FX accounts at weighted-average cost
  with explicit realised gains/losses; net worth at book value; rounding
  residuals to `FX:Rounding`. The E1–E33 suite is your acceptance
  baseline — port it first (backlog task 0.3) and make it reproduce the
  harness output exactly before any UI exists.
- **Network posture:** the app declares **no INTERNET permission**
  (Option A). Pro payments happen in the browser; licences are
  Ed25519-signed and verified offline with bundled public keys. No
  payment-gateway secret ever ships in the app. A CI permission audit
  and no-socket egress test keep this true.
- **Dates:** local calendar dates (`date_local`) for reporting; UTC
  timestamps separate; reports group by `date_local` only.
- **Security:** no custom cryptography; key classes per
  `SECURITY_ARCHITECTURE.md` § 2; backup container per
  `BACKUP_AND_RESTORATION.md` § 1.

## Step 4 — Work in small, independently testable modules

- Follow `IMPLEMENTATION_BACKLOG.md` strictly: Track 0 (the three-day
  validation spike) → Track 1 (engine + database, sequential, nothing
  downstream before its gate) → Track 2 (infrastructure) → Track 3
  (features, accounting before UI) → Track 4 (hardening/release).
- Each task's verification criterion is in the backlog; a task is done
  only when its verification passes.

## Step 5 — Run tests continuously; commit and push frequently

- Unit tests run on every commit; the E1–E33 suite must stay green from
  the day it is ported. A failing accounting test stops all feature work
  (severity-critical rule).
- Commit in small conventional-commit steps; push to the development
  repository's `main` and verify the remote commit after each push
  (`git ls-remote` == local HEAD). Never rewrite history; never
  force-push.

## Step 6 — Maintain permanent project state

- At every milestone, update the **planning** repository's
  `PROJECT_STATE.md`, `HANDOFF.md` and `docs/context/SESSION_LOG.md`
  (append-only), then commit and push there too. The repository — not
  this chat — is the memory.
- Record any deviation from the blueprint in `DECISIONS.md` as a
  proposal (never mark it approved yourself); unresolved product choices
  go to `docs/context/PENDING_DECISIONS.md`.

## Step 7 — Release discipline

- Generate a **signed APK only after** the release gates pass
  (MVP_SCOPE gates 1–8: accounting suite, offline, performance, atomic
  safety, export round-trip, usability, distribution). Release builds
  happen only in CI; signing keys never touch any repository; every
  published APK ships with its SHA-256.
- Application ID: `io.github.helloadityadev.richyrich` (permanent after
  first install).

## Constraints (hard rules)

- Never request banking credentials, never scrape SMS/banks, never
  execute payments in-app, never hold user data hostage (ledger and
  export are free forever), no ads, no telemetry.
- Never claim a feature works without its test passing; never mark a
  proposed decision as owner-approved.
- If context runs low: stop new work, checkpoint everything (commit,
  push, verify), update the state files, and leave the next task named.

Begin with backlog task 0.1 (create the development repository with CI
from the first commit) and proceed in order.
