# Accounting verification utilities (Phase 0.1)

Reproducible, independent verification of the accounting model specified in
[ACCOUNTING_ENGINE.md](../../docs/architecture/ACCOUNTING_ENGINE.md). These
utilities are specification tooling authorised by the Phase 0.1 directive —
they are **not** application code and are deliberately excluded from the
Android implementation (decision D-002, amended by the Phase 0.1 directive
which authorises verification utilities).

## Run

From the repository root (Python 3.10+, standard library only):

```sh
python3 scripts/verification/run_all.py
```

The command is deterministic (fixed seed 20261217): the same repository state
always produces the same results. It exits non-zero on any failure, so it can
gate CI. The full output — 33 worked examples (E1–E33) plus 12 property tests
(P01–P12) — is the verification evidence recorded in
[docs/audits/ACCOUNTING_VERIFICATION.md](../../docs/audits/ACCOUNTING_VERIFICATION.md).

## What is verified

| File | Purpose |
| --- | --- |
| `reference_model.py` | An independent double-entry engine: append-only journal, derived balances, weighted-average-cost FX carrying, refunds, reversals/voids, idempotency, atomic validation, backup round-trip, recurring materialisation. Integer-only money, exact rational rates — no floating point anywhere. |
| `worked_examples.py` | E1–E33 from the accounting specification, each asserting the documented effects (balances, net-worth deltas, FX book values) against values the model computes from first principles. |
| `property_tests.py` | INV-1..INV-8 and the accounting equation over seeded random journals: every entry balances, transfers preserve net worth, card purchase/repayment effects, exact-opposite reversals, no double voids, refund caps, FX reconciliation, idempotency, rejected-write atomicity, backup round-trip, recurring once-per-date materialisation. |
| `run_all.py` | Runs everything, prints the named PASS/FAIL table. |

## Key model rules (mirrored from the specification)

1. **Append-only journal.** Voids and corrections stay in the journal; their
   counter-entries offset them. "Voided" is a derived display state, never a
   balance filter — balance queries never exclude anything.
2. **Postings exist only for committed entries.** Drafts and pending entries
   carry no postings, so `SUM(postings)` is always the whole truth.
3. **FX accounts are carried at weighted-average cost.** Out-flows release
   base value at the account's average rate at that moment; the difference
   against the transaction rate is an explicit realised FX gain/loss.
4. **Refunds are partial reversals.** The original expense is credited at its
   original base amounts; returned foreign currency re-enters at the
   refund-date rate; differences post to explicit FX accounts.
5. **Rounding residuals post to `FX:Rounding`** — money never appears or
   disappears.
