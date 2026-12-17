# ACCOUNTING_ENGINE.md

> The accounting architecture of Richy Rich — **the absolute priority
> document**. Users interact through simple income/expense screens; the
> machinery underneath is a double-entry journal that is correct by
> construction. Every worked example below was mechanically verified with a
> double-entry simulation during documentation (session S-001) and must be
> encoded as unit tests when implementation begins (decision D-005/D-006,
> proposed).

## 1. Why double-entry for a personal app

Single-entry trackers store "expense rows" and mutate balances — transfers
then inflate spending, refunds become hacks, corrections destroy history,
and credit cards are fiction. A double-entry journal makes all of these
correct by construction: every transaction is a **balanced journal entry**
(two or more postings; debits always equal credits), and every balance is
**derived**, never stored. The user never sees "debits and credits" unless
they want to (`../features/LEDGER.md` plain-language view).

## 2. The five account types and debit/credit rules

| Type | Normal balance | Increases with | Examples |
| --- | --- | --- | --- |
| Asset | Debit | Debit | Bank, Cash, Wallet |
| Liability | Credit | Credit | Credit card, Loan |
| Income | Credit | Credit | Salary, Freelance, Interest |
| Expense | Debit | Debit | Food, Transport, Rent |
| Equity | Credit | Credit | Opening balances |

- An account's **displayed balance** = (debits − credits) for debit-normal
  types; (credits − debits) for credit-normal types.
- **Categories are accounts** (D-012): income/expense categories live in
  the same chart of accounts, so category reports are journal-derived.
- **Opening balances** post against `Equity:Opening Balances` — the books
  start balanced by definition.

## 3. Money representation (no floating point — ever)

- All authoritative amounts are **signed 64-bit integers in minor units**
  (paise for INR; cents for USD; yen for JPY).
- Each currency carries its **exponent** (INR/USD = 2, JPY = 0, BHD/KWD =
  3); arithmetic never mixes exponents; formatting happens only at the UI
  edge.
- Multi-currency entries store: original `amount_minor` +
  `currency_code` + `fx_rate` + `amount_base_minor` (base equivalent).
- Int64 paise comfortably exceeds any personal-finance magnitude
  (±₹92 quadrillion); overflow checks exist as belt-and-braces.
- **Rounding policy:** base equivalents are computed with exact decimal
  arithmetic and rounded half-up to the minor unit; any conversion residual
  posts to an explicit `FX:Rounding` account — money never appears or
  disappears.

## 4. Invariants (enforced at every write, tested forever)

| ID | Invariant |
| --- | --- |
| INV-1 | Every journal entry balances: Σ debits == Σ credits (in base minor units). |
| INV-2 | Every posting amount > 0 (zero/negative rejected — E13). |
| INV-3 | Every posting references an existing account and currency. |
| INV-4 | Header + all postings commit atomically — partial states are unrepresentable (E15). |
| INV-5 | A void requires its counter-entry in the same commit (E11). |
| INV-6 | Balances are always recomputable from the journal alone (no stored truth). |
| INV-7 | No posted entry is ever mutated or physically deleted (E9–E11). |
| INV-8 | Every client-created entry carries a unique idempotency key (E14). |

## 5. Validation rules (E13 — reject, never "fix")

Zero amounts; negative amounts; unbalanced entries; unknown accounts;
unknown currencies; transfers to the same account; postings to a voided
entry; edits to a posted entry (must go through void + repost); duplicate
idempotency keys (E14).

## 6. Editing and deletion policy

- **Edit** a posted entry = void (mirror entry) + post the corrected entry,
  linked, same original date — the audit trail is data (E10).
- **Delete** does not exist; **void** marks the entry with a reason and
  counter-entry; voided entries are excluded from balances but visible in
  history (E11).
- **Reversal** is the same mechanics, named for correcting mistakes (E9).

## 7. Worked examples (all mechanically verified)

### E1 — Income ₹10,000 salary to bank

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Bank | ₹10,000.00 | |
| Income:Salary | | ₹10,000.00 |

Result: Bank **+₹10,000.00**; Income:Salary **₹10,000.00**.

### E2 — Expense ₹2,000 groceries from cash

| Account | Debit | Credit |
| --- | --- | --- |
| Expenses:Food | ₹2,000.00 | |
| Assets:Cash | | ₹2,000.00 |

Result: Cash **−₹2,000.00**; Food expense **₹2,000.00**.

### E3 — Transfer ₹3,000 bank → cash

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Cash | ₹3,000.00 | |
| Assets:Bank | | ₹3,000.00 |

Result: total asset delta **₹0** — **net worth unchanged**; no income or
expense account touched. Transfers are never spending.

### E4 — Credit-card purchase ₹1,500 (food on card)

| Account | Debit | Credit |
| --- | --- | --- |
| Expenses:Food | ₹1,500.00 | |
| Liabilities:CC | | ₹1,500.00 |

Result: CC owed **₹1,500.00**; net worth unchanged (asset out? no — a
liability rose instead).

### E5 — Credit-card repayment ₹1,500 from bank

| Account | Debit | Credit |
| --- | --- | --- |
| Liabilities:CC | ₹1,500.00 | |
| Assets:Bank | | ₹1,500.00 |

Result after E4+E5: CC owed **₹0**; Bank **−₹1,500.00**; **no expense**
recorded (repaying yourself is not spending).

### E6 — Refund ₹1,500 of the card purchase (before payment)

| Account | Debit | Credit |
| --- | --- | --- |
| Liabilities:CC | ₹1,500.00 | |
| Expenses:Food | | ₹1,500.00 |

Result: owed back to **₹0**; net Food spend **₹0** (refund credits the
original expense account, linked via `refund_of_txn_id`).
**Variant (refund after full payment):** owed becomes **−₹1,500.00** (card
credit balance, displayed as receivable — money the card owes the user).

### E7 — Split ₹1,000 payment = ₹700 food + ₹300 household (cash)

| Account | Debit | Credit |
| --- | --- | --- |
| Expenses:Food | ₹700.00 | |
| Expenses:Household | ₹300.00 | |
| Assets:Cash | | ₹1,000.00 |

Result: parts sum **exactly** to the payment (validation: INP on splits).

### E8 — Opening balance ₹50,000 on a bank account

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Bank | ₹50,000.00 | |
| Equity:Opening Balances | | ₹50,000.00 |

Result: books balanced from the first entry; equity carries the user's
starting position.

### E9 — Reversal of E2 (wrong entry)

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Cash | ₹2,000.00 | |
| Expenses:Food | | ₹2,000.00 |

Result: Cash restored to pre-E2; Food net **₹0**; the mirror entry links
to the original (`reverses_txn_id`).

### E10 — Edit E2 from ₹2,000 to ₹2,500

Mechanics: E9's mirror + a new posting of ₹2,500 (original date).

| Net result | Value |
| --- | --- |
| Assets:Cash | −₹2,500.00 |
| Expenses:Food | ₹2,500.00 |

The UI shows "Corrected — original kept for the record".

### E11 — Void with reason

Same mechanics as E9 plus `void_reason` and `voided_at`; the entry
disappears from balances but never from history.

### E12 — Multi-currency: $10 expense at ₹85 from a USD wallet opened at ₹80

Opening: $100 @ 80 → book base value ₹8,000.00.

| Account | Debit | Credit |
| --- | --- | --- |
| Expenses:Food | ₹850.00 | |
| Assets:USD Wallet | | ₹850.00 |

(stored: original $10.00 @ 85). Result: wallet book base **₹7,150.00**;
market value of remaining $90 @ 85 = **₹7,650.00** → **unrealised FX gain
₹500.00**, disclosed in net worth until realised. **Realising** (sell the
$90 at 85 into the bank):

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Bank | ₹7,650.00 | |
| Assets:USD Wallet | | ₹7,150.00 |
| FX:Realised gain | | ₹500.00 |

### E13 — Zero and invalid entries (rejected at the gate)

Zero amount; negative amount; unbalanced (₹100 debit vs ₹90 credit);
missing account — all rejected with typed errors before any write.

### E14 — Duplicate posting

The same idempotency key (e.g. device + timestamp + payload hash) posted
twice: first accepted, second rejected as duplicate. The `UNIQUE` constraint
backs the domain check.

### E15 — Interrupted database write

Header and postings commit in one transaction; a crash mid-write leaves
the journal byte-identical to before. The ledger can never observe a
partial entry.

## 8. Reconciliation, historical balances, reporting

- **Reconciliation (cash counts):** an adjustment entry records the
  difference with a reason; the ledger marks it distinctly; history of
  adjustments is visible (journey J3).
- **Historical balances:** point-in-time balance = opening equity + all
  posted entries strictly before the instant — always recomputable.
- **Net worth:** Σ assets − Σ liabilities, converted at stored rates, basis
  disclosed (INV-6 + `../features/NET_WORTH.md`).

## 9. Mandatory test encoding

Every example E1–E15 becomes a named unit test in the future
`core:domain` module; property tests additionally assert INV-1 across
randomly generated journals (`../engineering/TESTING_STRATEGY.md`). The
accounting architecture is not "complete" until these exist and pass.
