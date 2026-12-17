# IMPLEMENTATION_READINESS.md

> The Phase 0.1 conclusion: is this foundation implementation-ready, and
> what exactly is approved, proposed, verified, unverified and blocking?
> Companion files: [PHASE_0_1_CRITICAL_AUDIT.md](PHASE_0_1_CRITICAL_AUDIT.md)
> (findings), [ACCOUNTING_VERIFICATION.md](ACCOUNTING_VERIFICATION.md)
> (evidence), [DATA_MODEL_VERIFICATION.md](DATA_MODEL_VERIFICATION.md)
> (schema), [SECURITY_AND_NETWORK_REVIEW.md](SECURITY_AND_NETWORK_REVIEW.md)
> (posture), [INDEPENDENT_REVIEW.md](INDEPENDENT_REVIEW.md) (second pass),
> `../context/IMPLEMENTATION_BACKLOG.md` (task order),
> `../context/IMPLEMENTATION_STARTER_PROMPT.md` (the fresh-chat prompt).

## 1. What is architecturally approved

Owner-approved (D-001..D-003): public repository; planning-only phase (as
amended below); owner commit authorship. The Phase 0.1 directive itself
authorised the audit's corrections — the corrected accounting semantics,
schema v0.2, the Option A network architecture (as a recommendation
pending ratification), and the verification harness living in this
repository (an amendment to D-002's "no executable code" rule, recorded in
`DECISIONS.md`).

## 2. What remains proposed (owner ratification required)

| # | Decision | Consequence of delay | Where |
| --- | --- | --- | --- |
| PENDING-1 | **Option A network architecture** (no INTERNET permission; browser checkout + licence keys) | Blocks Phase 3 (the permission set is architectural); everything else can proceed | `../architecture/OFFLINE_FIRST_ARCHITECTURE.md` |
| PENDING-2 | Loan priority P1 (override to promote into MVP if wanted — engine already supports it) | None for MVP start; only scopes Phase 5's account types | `../product/PRODUCT_REQUIREMENTS.md` ACC-07 |
| PENDING-3 | Framework: Kotlin + Jetpack Compose (D-007) and with it SQLDelight, minSdk 26 | Blocks Phase 3 (nothing can be built until the stack is fixed) | `../architecture/TECHNOLOGY_DECISIONS.md` § 5 |
| Pre-existing | FOMO identity confirmation (D-004 licence, D-010 pricing validation, D-011 sync posture, implementation start authorisation) | Gates Phase 1 closure as before | `../context/PENDING_DECISIONS.md` |

None of these can be resolved by an agent; none conceal risk — each is a
product-direction choice, not a technical unknown.

## 3. What has actually been verified (evidence, not assertion)

- **Accounting:** 46/46 deterministic checks — E1–E33 worked examples
  plus 12 property/invariant tests over seeded random journals
  (`python3 scripts/verification/run_all.py`; evidence:
  [ACCOUNTING_VERIFICATION.md](ACCOUNTING_VERIFICATION.md)).
- **Business arithmetic:** exact fee/net figures for both price points
  (`scripts/verification/business_economics.py`).
- **Legal dates re-verified** against current sources with the
  confirmed/good-practice/assumption/professional separation
  (`../../business/LEGAL_AND_COMPLIANCE.md` § 1).
- **FOMO reference identity re-verified live** (SRC-019) — evidence
  strengthened, formal owner confirmation still open.
- **Documentation integrity:** `python scripts/check_docs.py` green
  across the enlarged set; every required file, link and content rule
  passes.

## 4. What has NOT been verified (honest list)

1. **Device-level behaviour** — performance budgets, Argon2id calibration,
   encrypted-DB cost, 60 fps Compose scrolling: all pinned to the Phase 3
   three-day spike on named reference hardware.
2. **Usability** — ≤ 3-tap entry, onboarding without help, ledger
   comprehension: hypotheses until 5-user task tests (MVP gates).
3. **Willingness to pay** — unmeasured by design; no invented numbers.
4. **The visual identity** — tokens are proposals until Phase 2 mockups
   and owner sign-off (OQ-08).
5. **Legal specifics for the owner's entity** — GST registration,
   invoicing, exact DPDP dates: professional advice (pending decision 7).

## 5. The final recommended technology stack

`../architecture/TECHNOLOGY_DECISIONS.md` § 5, finalised: Kotlin + Jetpack
Compose, Material 3 as foundation only; SQLDelight (Room acceptable
fallback); Hilt; Coroutines + Flow; Navigation-Compose; BiometricPrompt;
Android Keystore + platform AES-256-GCM + standard Argon2id; JUnit/
kotlin.test + Turbine + Robolectric + Compose testing + Espresso/
UiAutomator + Macrobenchmark; Gradle version catalogs; GitHub Actions CI;
CI-only signing (v2/v3/v4); minSdk 26; APK ≤ 25 MB; reproducibility via
CI provenance + checksums.

## 6. The final accounting model

`../architecture/ACCOUNTING_ENGINE.md` as corrected in Phase 0.1:
append-only double-entry journal; balances = sum of all postings (no
status filters; postings exist only for committed entries); void =
linked mirror entry, "voided" derived; refunds = partial reversals with
cumulative caps; FX accounts at weighted-average cost with explicit
realised gains/losses; net worth at book value with a derived market
view; rounding residuals to `FX:Rounding`; E1–E33 as the mandatory test
suite with harness-verified expected results.

## 7. The final database architecture

Schema v0.2 (`../../architecture/DATABASE_SCHEMA.md`): 16 tables +
2 derived views with the full traceability matrix
([DATA_MODEL_VERIFICATION.md](DATA_MODEL_VERIFICATION.md) § 2): local
calendar dates + UTC timestamps; `txn_events` audit trail;
`recurring_instance` run-book; settings-carried base currency;
single-book scope stated; forward-only migrations; nothing deleted.

## 8. The MVP feature scope

`../product/MVP_SCOPE.md` (aligned): INR accounts (bank/cash/wallet/
credit card), full entry suite with void/correct/refund, ledger +
filters + search, categories/tags/payees, basic recurring (P1 promoted),
dashboard + net worth, CSV export, integrity self-check, encrypted
backup/restore, app lock, themes — **no INTERNET permission**. Deferred
with rationale: loans (P1), multi-currency accounts (P1), attachments
(P1), budgets/goals (P2), cloud sync (assessed separately), crash
reporting (dropped under Option A).

## 9. The final development sequence

`../../engineering/IMPLEMENTATION_SEQUENCE.md` Track 1→4 order stands,
with these Phase 0.1 amendments: the harness output is the acceptance
baseline for the ported test suite (gate 1); the licence and no-network
design join Track 2's settings/security work where needed; the
three-day validation spike precedes Track 1. The task-by-task backlog
with verification criteria: `../context/IMPLEMENTATION_BACKLOG.md`.

## 10. Required design sign-off

Phase 2 exit requires owner sign-off on: visual identity tokens
(`../../design/VISUAL_IDENTITY.md`), the five key-screen mockups, both
themes (OQ-08) — and the FOMO identity confirmation (OQ-01) calibrates
the reference language of that round.

## 11. Security requirements (carried into implementation)

No secrets in the app; Ed25519 public-key licence verification; Keystore
key classes as tabulated; Argon2id calibrated on the low-end reference;
nonce discipline; container-format backup with versioned KDF parameters;
permission audit + egress audit in CI; no custom cryptography; security
test suite gates per `../../architecture/SECURITY_ARCHITECTURE.md` § 9.

## 12. Payment and Pro architecture

Browser checkout + signed offline licence keys
(`../../architecture/PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`);
annual-pass renewals with local reminders; refunds via signed
revocation list; the minimal serverless backend carries no user data.
Fee arithmetic verified. Implementation lands in Phase 11 (website +
commercial launch), not before.

## 13. APK release architecture

Direct APK from the website + GitHub Releases for betas; application ID
`io.github.helloadityadev.richyrich` (owner may substitute at Phase 3
day 1, never after first install); semver + monotonic versionCode;
CI-only builds and signing; published SHA-256; browser update hand-off;
forward-only updates with the documented uninstall+restore rollback
script (`../../engineering/APK_DISTRIBUTION.md`).

## 14. Implementation blockers

Exactly one hard blocker: **the owner's pending decisions**
(PENDING-1..3 and the pre-existing five). Everything technical is
resolved, evidenced, or explicitly deferred with a gate. No Critical or
High finding remains open; the audit's mandatory closure conditions are
met (see § 16).

## 15. The exact first development task

When the owner authorises implementation (new development repository,
per D-002): **Day 1, Task 0 — the validation spike**, three days:
(a) build the Compose ledger-screen prototype scrolling 10k rows at
60 fps on the low-end reference device; (b) port the harness's E1–E33
to the new `core:domain` module and reproduce its 46-check output;
(c) measure APK size and cold start against P-01/P-12. Then Track 1
Task 1 (the `Money` type) begins
(`../context/IMPLEMENTATION_BACKLOG.md`).

## 16. Readiness score (evidence-based, per the directive's weighted rubric)

| Category | Weight | Score | Basis |
| --- | --- | --- | --- |
| Accounting correctness | 20% | 9.5 | 46/46 deterministic checks; all Critical findings closed with evidence; residual risk = the port to Kotlin (spike-gated) |
| Architecture & database consistency | 15% | 9.0 | Schema v0.2 complete + traceability matrix; stack finalised; spike items honestly open |
| Security, privacy, data recovery | 15% | 9.0 | Option A coherent; crypto specified to implementation depth; professional review still advised before launch |
| Product requirements & feature completeness | 10% | 9.0 | Contradictions resolved (F-011/F-016); every P0 mapped to tests; PENDING-2 owner choice documented |
| UI/UX specifications | 10% | 8.0 | Screen-level specs + component matrix done; visual identity and usability remain Phase 2 work by design |
| Offline & payment architecture | 10% | 9.5 | The contradiction resolved end-to-end; entitlement design complete; ratification pending |
| Testing & verification | 10% | 9.0 | Reproducible in-repo harness; ported-suite baseline defined; device-level budgets pinned to the spike |
| APK distribution & release engineering | 5% | 9.0 | Application identity, signing, checksums, update path, rollback documented; implementation-phase detail |
| Context preservation & GitHub infrastructure | 5% | 9.5 | This audit set, the backlog, the starter prompt, updated state files; push credential gap reported honestly |

**Weighted total: 9.0 / 10.** The deductions are real, not cosmetic: they
are exactly the spike-gated device measurements, the Phase 2 design
sign-off, the usability hypotheses and the professional reviews — all
scheduled with owners. A 10 would require pretending those are done; they
are not, and the score says so.

**Delivery caveat — resolved:** the Phase 0.1 commits could not be pushed
from the close-out sandbox (no GitHub credentials; the directive forbids
requesting tokens in chat). The owner subsequently supplied a
reauthorised credential in chat; the commits were pushed with a
one-time credential (never stored) and the remote was verified — `git
ls-remote` == local HEAD at `d821a2a`, all commits attributed to
`hello-aditya-dev`, plus the state-file verification commit. The
chat-shared credential should now be revoked/rotated and never reused.
