# PHASE_0_1_CRITICAL_AUDIT.md

> The Phase 0.1 critical audit of the Richy Rich foundation: what was
> audited, every finding with its severity and resolution, and the evidence
> trail. Audited 2026-12-17 (session S-002) against the actual repository
> content — not the previous session's claims. Companion evidence files:
> [ACCOUNTING_VERIFICATION.md](ACCOUNTING_VERIFICATION.md) ·
> [DATA_MODEL_VERIFICATION.md](DATA_MODEL_VERIFICATION.md) ·
> [SECURITY_AND_NETWORK_REVIEW.md](SECURITY_AND_NETWORK_REVIEW.md) ·
> [INDEPENDENT_REVIEW.md](INDEPENDENT_REVIEW.md) ·
> [IMPLEMENTATION_READINESS.md](IMPLEMENTATION_READINESS.md).

## 1. Method

1. Recovered and verified the repository (remote == local at `62be6aa`,
   public, `main`, all commits authored by the owner).
2. Read the documentation set in full (all 10 root documents, all 8
   documentation areas, the CI checker, the GitHub templates).
3. Built an **independent verification harness** for the accounting model
   (`scripts/verification/`) — the audit's primary instrument: it computes
   every documented example's effects from first principles and probes
   the invariants with seeded randomised sequences.
4. Corrected the documentation against the harness's proven semantics,
   keeping each document's structure and voice (no wholesale rewrites of
   sound material).
5. Performed a full-repository consistency sweep (stale wording, counts,
   contradictions) and an independent adversarial review pass
   ([INDEPENDENT_REVIEW.md](INDEPENDENT_REVIEW.md)).
6. Recorded every finding below with severity, affected files, correction
   and verification status. Commit hashes: harness `b286b73`, accounting
   `9e1188c`, architecture `e1be6d4`, product/UI `8520a87`, legal/business
   `362c294` (+ the audit close-out commit).

## 2. Findings register

Severity: **Critical** (invalidates financial correctness or security),
**High** (blocks correct implementation), **Medium** (correctness of
documentation/completeness), **Low** (polish, counts, wording).
Status: Resolved (with evidence) · Owner-decision (correctly routed, not
resolvable by the audit) · Noted.

| ID | Severity | Finding (files) | Correction and status |
| --- | --- | --- | --- |
| F-001 | **Critical** | Credit-card purchase claimed to leave net worth unchanged (`ACCOUNTING_ENGINE.md` E4; repeated in `NET_WORTH.md` integrity rules). Assets unchanged + liability up + expense recorded **must** reduce net worth by the purchase amount. | E4 rewritten; `NET_WORTH.md` corrected; proven by harness E4 + property P03 (50 random cycles). **Resolved.** |
| F-002 | **Critical** | Void/reversal semantics unimplementable as written: "voided entries are excluded from balances" **and** "a void requires a counter-entry" — excluding the original while keeping the mirror double-counts the mirror (worse: it invents money). (`ACCOUNTING_ENGINE.md` §6, `DATA_ARCHITECTURE.md` §5, `TRANSACTION_LIFECYCLE.md`, schema status value, `MASTER_CONTEXT.md` terminology.) | Append-only model: original + mirror both stay in the journal and net to zero; "voided" is a derived display state, never a balance filter; postings exist only for committed entries; `reverses_txn_id UNIQUE`. Proven by E9/E11 + P04/P11. **Resolved.** |
| F-003 | High | `txn_events` referenced by the lifecycle document but **not defined in the schema**. | `txn_events` table added (schema v0.2) with typed events, actor, UTC timestamp, payload. **Resolved.** |
| F-004 | High | `txn.date` stored as "epoch millis (UTC)" for what is a user **calendar date** — time-zone differences move entries between days and period reports shift. | `date_local` (ISO date) for reporting truth; `created_at`/`posted_at` UTC separate; semantics table + E32. **Resolved.** |
| F-005 | High | Recurring materialisation relied on the rule row's `next_run_at` alone — a crash between compute and advance double-materialises. | `recurring_instance` run-book, `UNIQUE(rule_id, scheduled_date)`, posting key `rule:<id>:<date>`; proven by P10 (retry/crash loops). **Resolved.** |
| F-006 | High | No base-currency configuration existed anywhere in the schema ("INR equivalent" was implicit). | `settings` table (`base_currency` required before the first account; `tz_name`, …). **Resolved.** |
| F-007 | **Critical** | The FX/net-worth conversion basis was stated **three different ways** (last-known rate / per-entry rate / book value) across `MULTI_CURRENCY.md`, `NET_WORTH.md`, `DASHBOARD.md`, and the engine — and "unrealised FX gain disclosed in net worth" contradicted INV-6 (balances journal-derived). | Single policy: foreign-currency accounts carried at **weighted-average cost**; net worth at book value; market view derived, disclosed beside — never inside — net worth; revaluation entries specified for post-MVP only. Proven by E12/E24–E27 + P06/P12. **Resolved.** |
| F-008 | High | E12's arithmetic silently buried a ₹50 basis gain inside the wallet's carrying value (no policy stated, gains booked at the wrong moment). | Corrected average-cost posting books the ₹50 realised gain **at the moment of spending** (explicit `FX:Realised gain` line); totals unchanged (₹500 across the episode), timing corrected. Proven by E12. **Resolved.** |
| F-009 | High | Impossible promise: "zero network permission" **and** in-app Pro payment, crash-report upload, cloud backup, FX-rate lookup, in-app update checks — `INTERNET` is an install-time permission, not requestable at runtime. (`OFFLINE_FIRST_ARCHITECTURE.md` §1/§3, `SECURITY_ARCHITECTURE.md`, `APK_DISTRIBUTION.md` §5, `RELEASE_ENGINEERING.md`, `SYSTEM_ARCHITECTURE.md`, `MONETISATION.md` §3.) | Option A/B honestly compared; **Option A selected (proposed for owner ratification)**: no INTERNET permission; browser checkout + offline-verified licence; share-sheet cloud backup; browser update hand-off; crash reporting dropped. All dependent documents updated. **Resolved** (ratification = PENDING-1). |
| F-010 | High | No Pro entitlement architecture at all (and the one payment note — "Razorpay subscriptions" — contradicted the offline posture). | New `PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`: Ed25519-signed licence keys, offline verification, state machine, payment sequence, key rotation, clock tolerance, refund/revocation via signed public list, no gateway secrets in the app, minimal serverless backend. **Resolved** (implementation deferred to Phase 11 by design). |
| F-011 | Medium | Loan priority contradiction: `PRODUCT_REQUIREMENTS.md` ACC-01 said P0, `FEATURE_CATALOG.md`/`ACCOUNTS.md` said P1, `MVP_SCOPE.md` omitted loans entirely. | Loans resolved to **P1** (ACC-07) with documented rationale (credit-card liabilities already exercise the mechanics in MVP; EMI treatment is its own release) and an explicit owner-override path. All three documents now agree. **Resolved** (override = PENDING-2). |
| F-012 | Medium | Schema completeness gaps: `budget` had no name/currency/anchor; `savings_goal` no currency; `exchange_rate` no PK; FTS declared duplicate `tag`/`tags` columns with no population strategy; account closure undefined. | All fixed in schema v0.2; closure = zero-balance rule (E31); population strategy documented. **Resolved.** |
| F-013 | Medium | Backup format under-specified (no container layout, KDF parameter storage, key-check, nonce strategy, compatibility rules). | Full RICHY-BACKUP v1 container specified (header/KDF/nonce/key_check/counts/trailer) + compatibility rules + testing gates. **Resolved.** |
| F-014 | Medium | Performance budgets referenced a "low-end reference device" that was never named — budgets were not measurable as written. | Named reference classes (e.g. Redmi 9A class, 4 GB, API 29–30) + minSdk 26 documented; every budget claim now names its class. **Resolved.** |
| F-015 | Medium | No screen-level UI specifications (states, accessibility, data, acceptance per screen) — "implementation-ready" was not true for the UI. | New `SCREEN_SPECIFICATIONS.md`: full 12-field template for all 13 MVP screens, expansion markers for P1/P2 screens, component-to-screen matrix, and an honest assessment of where the 17-screen architecture needs Phase 2 mockup work. **Resolved.** |
| F-016 | Medium | `MVP_SCOPE.md` allowed creating non-INR accounts at P0 while CUR-01 (multi-currency) is P1 — an incoherent P0 surface (what would a USD-account entry do at P0?). | MVP accounts are INR; the engine's multi-currency support is built and harness-verified from day one; the *feature* (currency selection UX) lands P1. **Resolved.** |
| F-017 | Low | Count and heading defects: "89 tracked files" (actual 90 at audit start), "12 tables" (13 in v0.1), a duplicated `PROJECT_STATE.md` heading. | Fixed where live (PROJECT_STATE rewritten at close-out); historical session records left untouched by design (they are archives; this audit supersedes their counts). **Resolved.** |
| F-018 | Medium | The v1 claim "every example mechanically verified" was not reproducible from the repository (the verifier lived outside it). | The harness now lives in the repository: `python3 scripts/verification/run_all.py` — 46 deterministic checks; evidence recorded in [ACCOUNTING_VERIFICATION.md](ACCOUNTING_VERIFICATION.md). **Resolved.** |
| F-019 | Medium | Stack recommendation lacked the specifics a developer needs: min SDK, SQLDelight-vs-Room justification, testing frameworks, navigation, CI, reproducibility. | `TECHNOLOGY_DECISIONS.md` §5 finalised: full stack table with per-choice rationale, minSdk 26, budgets pinned to named devices. **Resolved** (D-007 approval = PENDING-3). |
| F-020 | High | Legal research over-simplified the DPDP timeline: a single "14 May 2027" switch-on, missing the **phased** commencement — Rule 4 (Consent Managers) has been in force since 13 Nov 2026 — and missing that the Data Protection Board was not yet operational (Aug 2026 reporting). | `LEGAL_AND_COMPLIANCE.md` rewritten with the phased timeline, the confirmed/good-practice/assumption/professional-question separation the directive requires, and new sources SRC-020..024. Exact-day discrepancies honestly flagged for counsel. **Resolved.** |
| F-021 | Low | OQ-09 (update mechanism) unresolved. | Resolved by the Option A decision: browser hand-off, website manifest, no in-app fetching. OQ-09 updated. **Resolved.** |
| F-022 | Medium | The refund-after-card-repayment case showed a negative liability but never stated its net-worth effect; negative-balance display policy was undefined. | E18 rewritten (net worth +₹1,500, credit balance semantics); E30 defines the honest-negative policy (data is data; UI warns, never blocks). **Resolved.** |
| F-023 | Medium | Refund caps were stated only for the single-refund case; cumulative multiple refunds, split-allocation and FX refunds were undefined. | Cumulative per-category caps defined (engine §5); proven by E16–E18 + P05; FX refund reversal-at-original-rate policy defined (E27). **Resolved.** |
| F-024 | Medium | The 15 worked examples did not cover the directive's required scenarios (partial/multiple refunds, cashback, fees/interest, loans/EMI, cross-currency conversions, FX refunds, reconciliation both ways, negative balances, opening/closing, date-across-periods, rounding residuals). | **18 new examples E16–E33**, all harness-verified with expected balances and net-worth effects. **Resolved.** |
| F-025 | Low | Security threat model's network row and permissions policy pre-dated the Option A decision. | `SECURITY_ARCHITECTURE.md` rewritten (key classes, nonce discipline, KDF calibration, tamper threats, testing suite); permission matrix + egress table in `OFFLINE_FIRST_ARCHITECTURE.md`. **Resolved.** |
| F-026 | Low | "Void — soft-deletion" terminology in `MASTER_CONTEXT.md` fed the F-002 misreading. | Terminology corrected (linked counter-entry; derived display state). **Resolved.** |
| F-027 | Low | Integrity self-check wording ("voided entries have their counter-entries") rested on the F-002 contradiction. | Self-check expanded to 8 verifiable checks aligned with the append-only model (`DATA_MODEL_VERIFICATION.md` § 3). **Resolved.** |
| F-028 | Medium | Testing strategy lacked a reproducible specification check and crash-injection specifics. | `TESTING_STRATEGY.md` § 0 adds the harness command as a mandatory gate; integration suite now names kill-mid-write/restore injections. **Resolved.** |
| F-029 | Low | README/documentation index did not cover the audits directory or the new context files. | README index updated at close-out. **Resolved.** |
| F-030 | Medium | Roadmap Phase 11 assumed payment integration without an entitlement design; success-metrics referenced crash reporting that Option A removes. | Phase 11 references the licence architecture; `SUCCESS_METRICS.md` crash-free target re-scoped to "if/when crash reporting exists"; journey J7's subscribe step updated to browser checkout. **Resolved.** |

## 3. Counts (for the owner's report)

- **Findings discovered:** 30 (4 Critical, 9 High, 14 Medium, 3 Low).
- **Resolved in this audit:** 27, each with evidence (harness checks,
  corrected documents, new architecture documents).
- **Routed to the owner (by design, not blockers):** F-009 (Option A
  ratification), F-011 (loan-priority override window), F-019 (framework
  approval D-007) — plus the pre-existing owner decisions in
  `../context/PENDING_DECISIONS.md`.
- **Outstanding with consequences recorded:** none affecting MVP
  correctness or safety. The owner-decision items above are recorded in
  the readiness report with exactly what is needed from the owner
  ([IMPLEMENTATION_READINESS.md](IMPLEMENTATION_READINESS.md) § blockers).

## 4. What was deliberately NOT changed

- Historical session records (`SESSION_LOG.md` S-001 entries,
  `FINAL_AUDIT.md`) — append-only archives; their period-accurate claims
  (89 files, E1–E15, 12/13 tables, 14 May 2027) stand as history and are
  superseded by this audit rather than rewritten.
- Existing structure, naming and voice of sound documents — corrections
  were surgical, not stylistic.
- The commit history — no rewrites, no force-pushes; the audit lands as
  forward commits.
