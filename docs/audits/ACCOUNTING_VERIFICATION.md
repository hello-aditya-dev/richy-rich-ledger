# ACCOUNTING_VERIFICATION.md

> Phase 0.1 evidence: the accounting model, independently and reproducibly
> verified. The verification utilities live in `scripts/verification/`
> (see their [README](../../scripts/verification/README.md)); this file
> records what was run, what passed, what the checks mean, and what is
> deliberately **not** covered here.

## 1. The reproducible command

```sh
python3 scripts/verification/run_all.py
```

Standard library only, Python 3.10+, deterministic (fixed seed 20261217 —
every run of the same repository state produces identical output). Exit
code is non-zero on any failure, so the command can gate CI or a
pre-release checklist. It was executed on 2026-12-17 during session S-002.

## 2. Result — all checks green

The full command output, verbatim:

```text
== Richy Rich accounting verification (Phase 0.1) ==
-- Worked examples E1-E33 (docs/architecture/ACCOUNTING_ENGINE.md) --
  PASS  E1  income ₹10,000 salary to bank
  PASS  E2  expense ₹2,000 groceries from cash
  PASS  E3  transfer ₹3,000 bank→cash (net-worth invariant)
  PASS  E4  credit-card purchase ₹1,500 (net worth −1,500)
  PASS  E5  credit-card repayment ₹1,500 (net-worth neutral)
  PASS  E6  refund before payment
  PASS  E7  split ₹1,000 = ₹700 + ₹300
  PASS  E8  opening balance ₹50,000
  PASS  E9  reversal (exact opposite; no double reversal)
  PASS  E10 edit = void + repost (audit trail kept)
  PASS  E11 void stays in the journal (mirror cancels)
  PASS  E12 FX weighted-average cost ($ wallet @80/85)
  PASS  E13 zero/negative/unbalanced/self-transfer rejected
  PASS  E14 duplicate idempotency key
  PASS  E15 interrupted/rejected write leaves no partial state
  PASS  E16 partial refund ₹800 of ₹2,000
  PASS  E17 multiple refunds capped at refundable
  PASS  E18 refund after full card repayment (credit balance)
  PASS  E19 credit-card cashback as income
  PASS  E20 CC fees and interest on the card
  PASS  E21 loan draw ₹5,00,000 (net-worth neutral)
  PASS  E22 loan EMI split principal/interest
  PASS  E23 extra principal repayment
  PASS  E24 FX buy two lots, sell at gain (average cost)
  PASS  E25 FX sell at loss (explicit loss posting)
  PASS  E26 JPY exponent-0 purchase
  PASS  E27 foreign-currency refund (original-rate reversal)
  PASS  E28 cash reconciliation shortage
  PASS  E29 cash reconciliation excess
  PASS  E30 negative balances allowed
  PASS  E31 account closing requires zero balance
  PASS  E32 date change across periods = void + repost
  PASS  E33 rounding residual posts to FX:Rounding
  PASS  global: accounting equation + INV-1 + FX consistency
-- Property tests (invariants over randomised journals) --
  PASS  P01  INV-1: every entry balances (200 random events)
  PASS  P02  transfers preserve net worth; self-transfer rejected
  PASS  P03  CC purchase −NW / repayment neutral (50 cycles)
  PASS  P04  reversal is the exact opposite; no double void
  PASS  P05  refunds capped at refundable remaining
  PASS  P06  FX average-cost reconciliation; no money lost
  PASS  P07  idempotency keys never duplicate postings
  PASS  P08  rejected writes leave the journal identical
  PASS  P09  backup export/import round-trip identity
  PASS  P10  recurring materialisation once per date
  PASS  P11  voided pairs stay in balances and net to zero
  PASS  P12  net worth == equity + income − expenses
--
RESULT: 46 passed, 0 failed (34+12 examples+properties)
ALL CHECKS PASSED
```

## 3. What the harness actually checks (and how it stays independent)

The tests do not hard-code answers that mirror the documentation's prose.
`reference_model.py` is a self-contained double-entry engine — integer
minor units, exact rational exchange rates, no floating point — and every
example asserts **effects the model computes itself** (net-worth deltas,
derived balances, FX book values) against the outcomes the specification
documents. Where the specification states a number, the model must
independently produce it; where it states a property (transfers preserve
net worth, reversals are exact opposites), randomised sequences probe it
(P01–P12, fixed seed for reproducibility).

Coverage highlights, mapped to the specification:

| Property | Where proven |
| --- | --- |
| Every posted journal entry balances (INV-1) | P01, plus per-entry in the model gate |
| Accounting equation A−L = Q+I−E at all times | Global check + P12 |
| Valid transfers never change net worth | E3, P02 |
| A card purchase reduces net worth by its amount; a repayment is neutral | E4, E5, P03 |
| A reversal is the exact opposite; no double void/reversal | E9, P04, P11 |
| Voids stay in the journal; the pair nets to zero | E11, P11 |
| Edits preserve history and net to the corrected entry | E10 |
| Refunds never exceed the refundable remainder (cumulative) | E16–E18, P05 |
| FX accounts carry at weighted-average cost; every out-flow releases at the running average | E12, E24–E27, P06 |
| Realised FX gains/losses post explicitly at the moment they occur | E12, E24, E25, E27 |
| Refunds reverse the original at original rates; returned currency re-enters at the refund-date rate | E27 |
| Rounding residuals post to FX:Rounding — never lost | E33 |
| Duplicate idempotency keys never double-post (INV-8) | E14, P07 |
| Rejected/interrupted writes leave the journal identical (INV-4) | E15, P08 |
| Backup export → import reproduces identical balances | P09 |
| Recurring rules materialise exactly once per date, crash-safe | P10 |
| Month-end clamping (31st → last day) | P10 |

## 4. v1 defects this verification surfaced and proved corrected

These were findings F-001, F-002, F-007 and F-008 of the Phase 0.1 audit
(`PHASE_0_1_CRITICAL_AUDIT.md`), now closed with evidence:

1. **Credit-card purchase and net worth (F-001).** The v1 documentation
   stated a card purchase leaves net worth unchanged. The model proves the
   opposite: assets unchanged, liabilities up, equity down through the
   expense — net worth falls by exactly the purchase amount (E4, P03).
   `NET_WORTH.md` repeated the same error and is corrected.
2. **Void/reversal semantics (F-002).** The v1 wording ("voided entries are
   excluded from balances" + "a void requires a counter-entry") is
   mathematically unimplementable together — excluding the original while
   keeping its mirror double-counts the mirror. The corrected model is
   append-only: both stay in the journal and the pair nets to zero (E11,
   P11); "voided" is a derived display state, never a balance filter.
3. **FX carrying policy (F-007/F-008).** The v1 E12 silently used a
   transaction-rate book that buried a ₹50 basis gain inside the wallet's
   carrying value, while three documents described three different
   net-worth conversion bases. The corrected policy — weighted-average
   cost with explicit realised FX postings and a derived, disclosed,
   never-journalled market view — is what E12, E24–E27 and P06 now prove.

## 5. What this harness deliberately does NOT cover

Honesty about scope: these are specification-level checks, not
application tests.

- **No SQLite, no Android, no Kotlin.** The reference model verifies the
  *documented* accounting semantics. The implementation must port these
  exact examples and properties into `core:domain` unit tests (the
  implementation starter prompt requires the harness output as the
  baseline the ported suite must reproduce).
- **No concurrency or crash injection at the process level.** E15/P08
  verify the model's validation-before-mutation discipline; the real
  database transaction atomicity (WAL, kill-mid-commit) is an
  implementation-phase integration test.
- **Backup crypto is out of scope here.** P09 proves domain-level
  round-trip identity of a journal export/import; the encrypted-container
  format (Argon2id + AES-256-GCM) is specified in
  `BACKUP_AND_RESTORATION.md` and tested at implementation time.
- **UX/journey claims are not verifiable by arithmetic** and are excluded
  by design.

## 6. How to extend

New worked examples are added in `worked_examples.py` (one function,
registered in `EXAMPLES`); new global properties in `property_tests.py`
(registered in `PROPERTY_TESTS`). The specification's example numbering
(E1–E33) and the harness must stay in lockstep — a specification example
without a harness entry is an audit finding, and vice versa.
