# TRACK_1_ENGINEERING_AUDIT.md

> Session S-004 (2026-12-18) — the backlog tasks 1.2–1.5 audit required by
> the continuation directive §6.1: every acceptance criterion mapped to the
> actual source files and test names in the development repository
> (`richy-rich-app`), gaps closed, nothing marked complete on commit
> messages alone. Task 1.1 (Money) was already evidenced in S-003; task
> 1.6's migration-verification repair is recorded in the dev repo's
> ADR-0001 S-004 addendum.

## Task 1.2 — Journal model: entries, postings, links

| Criterion | Implementation (dev repo) | Tests (evidence) |
| --- | --- | --- |
| Entries/postings/links `reverses` UNIQUE | `core/domain/.../model/Txn.kt` (reverses/refunds/supersedes/voidReason/idempotencyKey); `engine/Journal.kt` (reversalOf map, gate link validation, payloads = payload_json equivalent) | `WorkedExamplesTest.e09Reversal` (exactly one reversal), `e14Duplicate`, `e10Edit` (supersedes); DB side: `DatabaseSchemaTest.anEntryIsReversedAtMostOnceAtTheDatabaseLevel` (UNIQUE constraint) |
| `refund_of`, `supersedes` link semantics | `Journal.refund` / `fxRefund` set `refunds`; `Journal.correct` sets `supersedes` | `e16PartialRefund`, `e17MultipleRefunds`, `e27FxRefund`, `e32DateChangeAcrossPeriods` |
| `payload_json` (idempotency payload) | `Journal.canonicalPayload` (injective canonical form; the reference model used JSON with the same contract) | `e14Duplicate` (same key+payload → same entry; new payload → `DuplicateKey`), `p07Idempotency` |
| INV-1 on random journals | engine + `checkFxConsistency` replay | `p01EveryEntryBalances` (200 random events, per-entry balance + identity) |
| INV-2 (posting amount > 0) | gate: `zero or negative amount rejected` | `e13InvalidEntries` (zero, negative), `DatabaseSchemaTest.postingAmountsMustBePositive` (CHECK constraint) |
| INV-3 (existing account/currency) | gate: `require(account)` + currency check | `e13InvalidEntries` (unknown account); **gap closed S-004**: `ValidationGateRulesTest.postingInAWrongCurrencyIsRejected` |

**Status: complete.** Gap closed this session: the currency half of INV-3
had no named test.

## Task 1.3 — Validation gate (E13 rules incl. FX:\* transfer rule)

| Criterion | Implementation | Tests |
| --- | --- | --- |
| Every invalid shape rejected with typed errors | `Journal.post` gate: empty entry, unknown account, non-positive amounts, currency mismatch, unbalanced, transfer rules, link validation, refund caps; typed `ModelError` hierarchy (`ValidationFailure`, `DuplicateKey`, `LinkError`→`AlreadyReversed`, `RefundExceeded`, `ConsistencyError`) | `e13InvalidEntries` (6 shapes), `e14Duplicate`, `e15Atomicity` |
| Self-transfer | `accountsIn.size < 2` check | `e13InvalidEntries`, `p02TransfersPreserveNetWorth` |
| FX:\* transfer rule | transfer may touch only asset/liability + `FX:` realisation accounts | **gap closed S-004**: `ValidationGateRulesTest.transferThroughUserCategoryIsRejected`, `...equity account...`, `...transferThroughReservedFxAccountsIsAllowed`, plus `refundOfAReversalIsRejected`, `refundOfARefundIsRejected`, `emptyEntryIsRejected`, `ratesMustBeNonNegativeWithPositiveDenominators`, `reversalTargetMustExist` |

**Status: complete.** Gap closed this session: the transfer-rule negative
cases and the link-error rejections had no named tests.

## Task 1.4 — Void/reversal/refund mechanics incl. cumulative caps

| Criterion | Implementation | Tests |
| --- | --- | --- |
| Append-only void = linked mirror | `Journal.void` (swap sides, `reverses` link, reason) | `e09Reversal`, `e11VoidSemantics`, `p11VoidNeverExcludes`, `p04ReversalExactOpposite` |
| Correct mirror entries | side-swap + same magnitudes | `p04` (balances restored exactly), `p11` (pair nets to zero per account) |
| Linked refunds + cumulative caps | `Journal.refund` / `fxRefund` + `refundedBase` + `checkRefundCap` | `e16`, `e17` (cap), `e18`, `e27`, `p05RefundsCapped` (30 random cycles with over-refund rejection) |
| DB-side immutability + linkage | posting triggers, UNIQUE(reverses_txn_id), UNIQUE(idempotency_key) | `DatabaseSchemaTest.postingRowsAreImmutable`, `anEntryIsReversedAtMostOnceAtTheDatabaseLevel`, `idempotencyKeyIsUnique` |

**Status: complete** (evidence already existed; no gaps).

## Task 1.5 — FX average-cost engine

| Criterion | Implementation | Tests |
| --- | --- | --- |
| Outflow release at weighted-average cost | `Journal.fxOutflow` + `book` replay | `e12FxAverageCost`, `e24FxBuyAndSell`, `e25FxLoss`, `e26FxPurchaseJpy` |
| Explicit realised gains/losses | `fxExpense` / `fxSell` / `fxRefund` post `FX:Realised gain` / `FX:Realised loss` | `e12`, `e24`, `e25`, `e26`, `e27` |
| Rounding residual → `FX:Rounding` | `Rational.roundHalfUp` (exact rational, half-up, once) | `e33RoundingResidual` |
| Replay determinism / consistency | `Journal.checkFxConsistency` (per-account replay) | `e24`, `e25`, `e26`, `e27` call it; `p06FxReconciliation` (60 random cycles + final check) |

**Status: complete** (evidence already existed; no gaps).

## Verification commands (S-004, development repository)

- `./gradlew build` — green, 107 tasks (includes
  `verifyMainRichyRichDatabaseMigration` + all tests).
- `:core:domain:test` — 56 tests, 0 failures (48 harness + 8 gap-closers).
- `:core:database:test` — 13 tests, 0 failures (11 schema + 2 migration
  baseline).
- `:app:testDebugUnitTest` — 3 tests, 0 failures.
- ktlint + detekt: clean (source-scoped inputs).

## Conclusion

Tasks 1.1–1.6 are complete with named evidence. Remaining Track 1 work:
1.7 (atomic repository) and 1.8 (derived-query parity) — the S-004
session implements them next.
