# INDEPENDENT_REVIEW.md

> The Phase 0.1 second pass: after the corrections, a reviewer who did not
> write the documents assumes everything is wrong until verified. This is
> that review's record — the directive's questions answered straight, and
> the problems the first pass missed (all resolved or gated below).

## 1. The directive's questions, answered

**Can the accounting engine actually produce the promised balances?**
Yes — with evidence, not assertion: an independent model
(`scripts/verification/reference_model.py`, self-contained, integer-only)
recomputes every documented example from first principles, and 12
property tests hammer the invariants over seeded randomised journals
(E1–E33 + P01–P12, 46/46 green, deterministic). The accounting equation
A−L = Q+I−E is asserted globally after every random event (P12), which is
the strongest available check that no scenario creates or destroys money.

**Can every transaction be reversed safely?**
Yes: reversal = a mirror entry linked to the original; both stay in the
journal and net to zero on every account (P04, P11); an entry is
reversible exactly once (UNIQUE `reverses_txn_id` + idempotent retry
semantics, E9); undoing a reversal is modelled as a new correction chain,
not a mutation.

**Can the data model represent every MVP feature?**
Yes — the feature-to-schema traceability matrix
(`DATA_MODEL_VERIFICATION.md` § 2) maps every P0/P1/P2 feature to schema
structures, with the deliberate non-schema stores (licence, app-lock
state) named. One gap found in this pass (pending shells had nowhere to
store their payload) is fixed: `txn.payload_json`.

**Can the app function offline as promised?**
Yes — and the promise is now coherent. Option A means *no* INTERNET
permission: no code path can communicate, which is stronger than "works
offline". Every P0–P2 feature has a no-network path; the egress table
(`OFFLINE_FIRST_ARCHITECTURE.md` § 5) is testable in CI.

**Can Pro purchases be verified securely?**
Yes, without the app ever holding a secret: Ed25519-signed licences
verified offline with bundled public keys; payment happens browser-side;
webhook-confirmed signing is the minimal backend. Forgery is
cryptographically impossible; the honest tolerances (device limits,
revocation reach) are documented rather than pretended away.

**Can the user recover data after changing phones?**
Yes: encrypted backup file (passphrase-derived key, parameters in the
header) → restore on the new device with verification before applying and
an atomic swap; round-trip identity is a release gate (P09 proves the
domain-level semantics).

**Can recurring transactions survive process death?**
Yes: the `recurring_instance` run-book with `UNIQUE(rule_id,
scheduled_date)` makes materialisation exactly-once; the confirm step's
posting key `rule:<id>:<date>` makes a crash between confirm and write
retry-safe (P10 simulates the retry loops, including month-end clamping).

**Can foreign-currency reports be trusted?**
Yes, because one policy now exists: weighted-average cost, explicit
realised FX postings at the economically correct moments, book-value net
worth, and a derived (never journalled) market view. P06 replays every FX
account against the average-cost rule on randomised sequences.

**Can a non-accountant understand the ledger?**
That is a design claim with a plan (plain-language journal view, journey
tests, 5-user task tests) — honestly labelled as *unverified until
usability testing*, because arithmetic cannot prove comprehension.

**Can a developer implement each feature without inventing behaviour?**
For the accounting core, data model, security, payments, release and
UI-state level: yes — the Phase 0.1 mandate was precisely to close the
invention gaps, and the backlog (IMPLEMENTATION_BACKLOG.md) points at
every task with its verification criterion. The remaining invention
surfaces are visual (Phase 2 mockups) — correctly separated.

**Can this be distributed safely without an app store?**
Yes: signed APK (v2/v3/v4), published SHA-256, CI-only release builds,
browser-based update path with signature continuity enforced by Android
itself; downgrade limits documented honestly (uninstall + restore path).

**Can the business operate sustainably with its pricing?**
The arithmetic is verified (₹499 → ₹487.22 net; ₹999 → ₹975.42 net;
2.36% effective — `scripts/verification/business_economics.py`) and the
zero-server cost structure holds under Option A. Willingness-to-pay
remains honestly unmeasured; the validation plan stands.

## 2. Problems found in this pass (missed by the first review)

| # | Finding | Resolution |
| --- | --- | --- |
| IR-1 | **Idempotency keys derived from payloads make intentional duplicates unrepresentable.** The "keep both" flow (`TRANSACTIONS.md`) must be able to post a second identical entry; a payload-hash key would return the first instead. | Spec corrected: the key is a client UUID identifying one *creation attempt*; retries reuse it; deliberate duplicates get a new key (E14). |
| IR-2 | **Pending/draft shells had no payload storage.** Postings may not exist for non-posted entries, so the shell must carry its intended lines to become postings at post time. | `txn.payload_json` added (schema v0.2 row 12). |
| IR-3 | **Single-book scope was never stated.** One install = one book with one base currency is the actual design; a user wanting personal + business books would hit an undefined wall. | Stated explicitly as a scope decision (`DATABASE_SCHEMA.md` § scope); multi-book = future consideration with its own design. |
| IR-4 | **Journey J7 still described in-app subscription** ("via Razorpay UPI") after Option A made in-app payment impossible. | J7 rewritten to the browser checkout + licence-key flow. |
| IR-5 | The "FX:\* accounts allowed on transfers" rule lives in the domain layer only; the schema cannot express name-prefix rules. | Accepted with a note: the domain gate + integrity self-check enforce it; a DB-level encoding (flag column) is a Phase 3 option if review wants belt-and-braces. |
| IR-6 | Posting immutability was described as "optional triggers". | Recommendation strengthened: ship the no-UPDATE/no-DELETE triggers on `posting` in Phase 3 (defence in depth), noted in the schema and implementation sequence. |

## 3. Residual risks accepted (documented, not hidden)

1. **Piracy tolerance** — offline licences cannot enforce device counts;
   forgery impossible, sharing tolerated (business decision, revisitable).
2. **Revocation reach** — refund revocation applies when the user sees the
   signed list; no silent network push exists (or is wanted) in Option A.
3. **Clock manipulation** — trust-max policy keeps Pro active on a
   backwards clock with a warning; the exposure is bounded by the signed
   expiry.
4. **The FOMO reference identity** is evidence-backed and re-verified
   live, but formally awaits the owner's confirmation (OQ-01) — no
   design-system decision has been silently made on the owner's behalf.
5. **Usability claims** (3-tap entry, onboarding without help) remain
   hypotheses until task tests with real users.

## 4. Verdict

The corrected foundation is internally consistent, mechanically verified
where verification is possible, and honest where it is not. Every Critical
and High finding from either pass is resolved with evidence or gated
behind a named owner decision. The blueprint is implementable as it
stands; the remaining work is visual design (Phase 2), the three-day
stack-validation spike, and the owner's pending decisions — each recorded
with its consequence in [IMPLEMENTATION_READINESS.md](IMPLEMENTATION_READINESS.md).
