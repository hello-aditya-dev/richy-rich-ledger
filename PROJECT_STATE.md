# PROJECT_STATE.md

> Authoritative snapshot of the current project state. Updated after every
> checkpoint (see `docs/context/CONTEXT_RECOVERY.md`). If this file
> conflicts with reality, **reality wins** — verify against the repository
> and fix this file.

- **Snapshot date:** 2026-12-17 (session S-002 — Phase 0.1 critical audit,
  complete)
- **Repository:** https://github.com/hello-aditya-dev/richy-rich-ledger
  (public, branch `main`)
- **Overall phase:** Phase 0 complete + **Phase 0.1 (critical audit and
  implementation readiness) complete** — the blueprint is now internally
  consistent, mechanically verified where verifiable, and implementation-
  ready. Awaiting owner decisions for Phase 1 closure.

## Session S-002 progress (Phase 0.1 directive)

| Milestone | Scope | Status |
| --- | --- | --- |
| M0 | Repository recovery + credential posture | Complete |
| M1 | Full documentation read + verification harness | Complete (46/46 checks) |
| M2 | Accounting corrections (E4, void model, FX policy, E16–E33) | Complete |
| M3 | Database schema v0.2 + traceability matrix | Complete |
| M4 | Network Option A decision + payment/entitlement architecture + security/backup depth | Complete |
| M5 | Product consistency + stack finalisation + screen-level specs | Complete |
| M6 | Legal re-verification + application identity + fee arithmetic | Complete |
| M7 | Findings register + independent adversarial review | Complete |
| M8 | Readiness report + backlog + implementation starter prompt | Complete |
| M9 | Context close-out (this update) | Complete |

## Completed in S-002 (summary)

- [x] Repository verified against remote at baseline `62be6aa`; local ==
  remote before work began.
- [x] **Independent accounting verification harness** in
  `scripts/verification/` — deterministic, 46/46 checks green (E1–E33 +
  P01–P12); business-economics arithmetic script added.
- [x] **Critical accounting corrections, all harness-proven:** credit-card
  purchase reduces net worth (F-001); append-only void model (F-002);
  weighted-average-cost FX policy with a single net-worth basis (F-007,
  F-008); 18 new worked examples E16–E33 (F-024).
- [x] **Schema v0.2:** `txn_events`, `recurring_instance` run-book,
  `settings` (base currency), local-date semantics, `payload_json`,
  unique-reversal constraint, PK'd rates, closable accounts + the full
  feature-to-schema traceability matrix.
- [x] **Network architecture resolved:** Option A (no INTERNET permission)
  selected and documented with the full permission/egress matrices;
  browser checkout + offline-verified Ed25519 licence keys designed
  end-to-end (new `PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`).
- [x] **Security & backup depth:** key classes, nonce discipline, Argon2id
  calibration honesty, full RICHY-BACKUP container format, expanded
  threat model and testing suite.
- [x] **Product consistency:** loans P1 (F-011), currency scope (F-016),
  P0 traceability matrix, gates updated to the 33-example suite.
- [x] **Stack finalised:** full table with SQLDelight justification,
  minSdk 26, testing frameworks, CI, reproducibility (D-007 pending).
- [x] **UI/UX:** screen-level specifications for all MVP screens +
  component-to-screen matrix; FOMO identity re-verified live (SRC-019).
- [x] **Legal:** phased DPDP commencement documented (Rule 4 already in
  force since 13 Nov 2026; main duties mid-May 2027); confirmed/good-
  practice/assumption/professional separation; sources SRC-020..024.
- [x] **Audit set:** `docs/audits/` — findings register (30 findings: 27
  resolved, 3 routed to owner), independent review (6 additional findings,
  all resolved), readiness report (scored 9.0/10 with deductions
  explained), backlog, implementation starter prompt.
- [x] Documentation integrity checker extended (94 required files) and
  green.

## ⚠ Delivery caveat (important, read before anything else)

**The Phase 0.1 commits are LOCAL ONLY.** This session's sandbox had no
authenticated GitHub access (no `gh` CLI, no credential helper), and the
owner's directive forbids pasting tokens into chat. All six Phase 0.1
commits sit on local `main`, verified by the harness and docs checker:

`git log --oneline` shows: `62be6aa` (baseline) → `b286b73` (harness) →
`9e1188c` (accounting) → `e1be6d4` (schema/network/payments) → `8520a87`
(product/UI) → `362c294` (legal/business) → `f534258` (audit set) →
+ this close-out commit.

**The owner must run `git push origin main`** (or run the next session
with an authenticated GitHub integration). Until pushed, the remote is
still at `62be6aa` — the recovery baseline for any future session is
**the local `main` after pushing**, and until then the Phase 0.1 work
exists only on this machine.

## Approved decisions

D-001, D-002 (amended S-002: verification utilities authorised), D-003,
D-013 — see `DECISIONS.md`.

## Proposed decisions (await the owner)

D-004 licence; D-005/D-006 accounting core; D-007 framework (PENDING-3);
D-008 SQLDelight; D-009 APK distribution; D-010 pricing; D-011 sync;
D-012 categories-as-accounts; **D-014 network Option A (PENDING-1 — the
key new one)**; D-015 FX carrying policy; D-016 loans-P1 + licence keys.
Full list with consequences: `docs/context/PENDING_DECISIONS.md` (9 items)
and `docs/audits/IMPLEMENTATION_READINESS.md` § 2.

## Known problems and blockers

1. **Push blocker (logistics, not project):** described above — the only
   hard blocker to the work being safe on GitHub.
2. Owner decisions (PENDING-1..3 + the pre-existing set) gate Phase 1
   closure; everything technical is resolved or explicitly deferred with
   a gate and an owner.

## Exact next actions

1. **Owner:** push the local commits (`git push origin main`), then answer
   `docs/context/PENDING_DECISIONS.md` — in impact order: the network
   architecture (D-014), the framework (D-007), loans (D-016), then the
   pre-existing items.
2. **Next session:** execute `docs/context/CONTEXT_RECOVERY.md`; verify
   the remote HEAD equals the pushed Phase 0.1 close-out commit; record
   the owner's answers in `DECISIONS.md`; Phase 1 closes.
3. **When implementation is authorised:** use
   `docs/context/IMPLEMENTATION_STARTER_PROMPT.md` verbatim in a fresh
   chat; the task order is `docs/context/IMPLEMENTATION_BACKLOG.md`
   (Track 0 = the three-day validation spike).
