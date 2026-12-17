# ACCOUNTING_ENGINE.md

> The accounting architecture of Richy Rich — **the absolute priority
> document**. Users interact through simple income/expense screens; the
> machinery underneath is a double-entry journal that is correct by
> construction. Every worked example (E1–E33) and every invariant below is
> **mechanically verified by the in-repository harness**:
>
> ```sh
> python3 scripts/verification/run_all.py
> ```
>
> (46 checks, deterministic; evidence and scope:
> `../audits/ACCOUNTING_VERIFICATION.md`.) The same examples become the
> mandatory unit-test suite when implementation begins (D-005/D-006,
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
- **Reserved accounts:** the `FX:` prefix is reserved for system FX
  accounts (`FX:Realised gain`, `FX:Realised loss`, `FX:Rounding`). These
  are the only income/expense accounts permitted on transfer entries
  (they absorb basis differences on cross-currency conversions). User
  categories may never start with `FX:`.
- **Single-currency money-place accounts:** every asset/liability account
  has exactly one currency; money in other currencies lives in its own
  account (a USD wallet is a separate account from the INR bank).

## 3. Money representation (no floating point — ever)

- All authoritative amounts are **signed 64-bit integers in minor units**
  (paise for INR; cents for USD; yen for JPY).
- Each currency carries its **exponent** (INR/USD = 2, JPY = 0, BHD/KWD =
  3); arithmetic never mixes exponents; formatting happens only at the UI
  edge.
- Multi-currency entries store: original `amount_minor` +
  `currency_code` + `fx_rate` (exact decimal text) + `amount_base_minor`
  (base equivalent, rounded half-up).
- Int64 paise comfortably exceeds any personal-finance magnitude
  (±₹92 quadrillion); overflow checks exist as belt-and-braces.
- **Rounding policy:** every base-currency conversion uses exact rational
  arithmetic and rounds **half-up** to the minor unit, once, at the final
  posting. Where independently rounded legs of one entry disagree by a
  residual, the residual posts to `FX:Rounding` — money never appears or
  disappears (E33).

## 4. Invariants (enforced at every write, tested forever)

| ID | Invariant |
| --- | --- |
| INV-1 | Every journal entry balances: Σ debits == Σ credits (in base minor units). |
| INV-2 | Every posting amount > 0 (zero/negative rejected — E13). |
| INV-3 | Every posting references an existing account and currency. |
| INV-4 | Header + all postings commit atomically — partial states are unrepresentable (E15). |
| INV-5 | A void is a new linked entry (the counter-entry), committed in the same database transaction as the status change; the original stays in the journal (E11). |
| INV-6 | Balances are always recomputable from the journal alone; balance queries never filter on status or type. |
| INV-7 | No committed posting row is ever mutated or physically deleted. Corrections of history are always new linked entries (E9–E11). |
| INV-8 | Every client-created entry carries a unique idempotency key (E14). |
| INV-9 | An entry can be reversed exactly once (E9); void retries are idempotent, never duplicating. |

**Journal inclusion vs display status — the rule that prevents double
counting.** If a posting row exists in the journal tables, it contributes
to balances — always. Voids and corrections never remove or filter the
original; their mirror entries offset it inside the same arithmetic. What
changes is only the **display state**, which is derived: an entry with an
active reversal reads as *Voided*; an entry with a reversal plus a linked
successor reads as *Corrected*. Draft and pending entries carry **no
postings at all**, so they cannot affect balances by accident.

## 5. Validation rules (E13 — reject, never "fix")

Zero amounts; negative amounts; unbalanced entries; unknown accounts;
unknown currencies; transfers to the same account; transfers that touch
category or equity accounts (other than reserved `FX:` accounts);
postings to an entry that already has a reversal; a second void with a
changed payload; refunds exceeding the remaining refundable amount;
duplicate idempotency keys (E14).

## 6. Editing and deletion policy

- **Edit** a posted entry = void (mirror entry) + post the corrected
  entry, linked via the correction chain, keeping the original's date —
  the audit trail is data (E10).
- **Delete** does not exist; **void** appends a linked mirror entry with a
  reason. Voided entries **remain in the journal** — the mirror cancels
  their effect numerically, and history shows the pair (E11).
- **Reversal** is the same mechanics, named for correcting mistakes (E9).
- **Changing an entry's date** (including across reporting periods) uses
  the same void + repost mechanics with the new date; the period reports
  then read the corrected date, and the audit trail keeps both (E32).
- Retrying the same void is idempotent (returns the existing reversal);
  re-voiding with a different payload is rejected (INV-9).

## 7. Net worth and transfers (the two headline properties)

- **Net worth** = Σ asset balances − Σ liability balances, **at book
  value**, in the base currency. Foreign-currency accounts are carried at
  weighted-average cost (§9), so net worth is always journal-derived and
  never includes an unjournalled valuation adjustment (INV-6).
- **A market view may be disclosed, never journalled (MVP policy).** When
  a stored recent rate exists, screens may show "if converted today at
  ₹X: ₹Y (unrealised +₹Z)" as a clearly labelled, derived figure. It is
  not part of net worth, does not appear in reports, and creates no
  journal entries. Revaluation entries are specified for a post-MVP
  release in §9.4.
- **Transfers between own accounts never change net worth** and never
  touch income/expense accounts (E3) — with one explicit exception: the
  reserved FX accounts absorb conversion basis differences on
  cross-currency transfers (E24, E25).

## 8. Credit cards, loans and reconciliation (the liability rules)

- **A card purchase is an expense NOW:** debit the category, credit the
  card liability. Assets unchanged, liability up, **net worth falls by
  the purchase amount** (E4).
- **A repayment is a transfer** from a bank account to the card: the
  liability falls, the asset falls, **net worth does not change** and no
  second expense is recorded (E5).
- **A refund after full repayment** leaves the card with a **credit
  balance** (the card owes the user; displayed as a receivable) — E18.
- **Fees and interest** on the card are expense entries charged to the
  card (E20). **Cashback** is income (`Income:Cashback`) credited to the
  card or bank (E19).
- **Loans:** the draw is a transfer (net-worth neutral, E21); an EMI
  splits into principal (transfer against the loan, E21/E22) and interest
  (expense, E22); extra principal payments are transfers (E23).
- **Cash reconciliation:** counted shortages post as
  `Expenses:Reconciliation`; excesses as `Income:Reconciliation` —
  always with a reason, never silently (E28, E29).
- **Negative balances are allowed and displayed honestly** (data is
  data): an overdrawn bank account shows a negative asset; the UI warns
  but never blocks the entry (E30).

## 9. Multi-currency and foreign exchange (the carrying policy)

### 9.1 Base currency and account currencies

- The **base currency** (INR initially) is a per-book setting
  (`DATABASE_SCHEMA.md`, settings table); every entry balances in base
  minor units (INV-1).
- Each foreign-currency asset account (a "FX account") carries a
  **(native balance, base book value) pair**, derived by replaying its
  postings — never stored.

### 9.2 Weighted-average cost (the MVP policy)

Foreign-currency **in-flows** enter at the transaction-date rate (a new
lot at that rate). **Out-flows** — spending from the wallet, converting
back, or refunding — release base value at the account's **average rate
at that moment** (`release = round_half_up(native_out × book_base /
book_native)`).

- **Spending foreign currency** debits the expense at the **transaction
  rate** and credits the wallet at the **average-cost release**; the
  difference posts immediately to `FX:Realised gain` or `FX:Realised
  loss` (E12). This books the basis effect at the economically correct
  moment — the v1 wording buried it inside the wallet's carrying value.
- **Converting back** (selling USD to INR) uses the same rule: proceeds
  at the transaction rate, release at average cost, difference to the FX
  account (E24, E25).
- **Refunding a foreign-currency purchase** reverses the original
  expense at its **original rate** and re-enters the returned currency at
  the **refund-date rate** as a new lot; the difference is an explicit FX
  gain/loss (E27).
- **Currency exponents** apply throughout: a JPY account (0 decimals)
  never stores fractions (E26).

### 9.3 Net worth basis (single, consistent answer)

Net worth converts every FX account **at its average-cost book value**.
This is the only number the journal supports without valuation entries.
The market view (§7) is disclosed separately. `NET_WORTH.md`,
`MULTI_CURRENCY.md` and `DASHBOARD.md` all reference this single basis.

### 9.4 Revaluation (specified for post-MVP, deliberately not in the MVP)

If the owner later approves revaluation, the entries are: at period end,
`Dr/Cr FX account` against `Cr/Dr FX:Unrealised` for the book-to-market
difference, with the entry **reversed automatically at the start of the
next period** (so unrealised gains never accumulate silently). Until
then, unrealised FX is a derived disclosure only. Rationale: revaluation
adds period-end complexity (and "restated" history questions) that a
personal ledger does not need before users ask for it.

## 10. Worked examples (all mechanically verified — run the harness)

Each example lists the entry and its verified effects. Balances are
cumulative within the harness's shared journal, so effects are stated
relative to the state immediately before the example. All 33 examples
plus the 12 property tests pass: `python3 scripts/verification/run_all.py`.

### E1 — Income ₹10,000 salary to bank

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Bank | ₹10,000.00 | |
| Income:Salary | | ₹10,000.00 |

Result: Bank **+₹10,000.00**; Income:Salary **₹10,000.00**; net worth
**+₹10,000.00**.

### E2 — Expense ₹2,000 groceries from cash

| Account | Debit | Credit |
| --- | --- | --- |
| Expenses:Food | ₹2,000.00 | |
| Assets:Cash | | ₹2,000.00 |

Result: Cash **−₹2,000.00**; Food expense **₹2,000.00**; net worth
**−₹2,000.00**.

### E3 — Transfer ₹3,000 bank → cash

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Cash | ₹3,000.00 | |
| Assets:Bank | | ₹3,000.00 |

Result: total asset delta **₹0** — **net worth unchanged**; no income or
expense account touched. Transfers are never spending.

### E4 — Credit-card purchase ₹1,500 (food on card) — CORRECTED

| Account | Debit | Credit |
| --- | --- | --- |
| Expenses:Food | ₹1,500.00 | |
| Liabilities:CC | | ₹1,500.00 |

Result: CC owed **₹1,500.00**; assets **unchanged**; **net worth
−₹1,500.00**. *The v1 text claimed net worth was unchanged ("a liability
rose instead") — that reasoning omits the expense: equity falls by
₹1,500 the moment the groceries are consumed, whether or not cash has
moved (finding F-001, corrected everywhere, proven by property P03).*

### E5 — Credit-card repayment ₹1,500 from bank

| Account | Debit | Credit |
| --- | --- | --- |
| Liabilities:CC | ₹1,500.00 | |
| Assets:Bank | | ₹1,500.00 |

Result: CC owed **−₹1,500.00**; Bank **−₹1,500.00**; **no expense**
recorded and **net worth unchanged** — repaying yourself is not
spending, and the expense was already recorded at purchase time (E4).

### E6 — Refund ₹1,500 of the card purchase (before payment)

| Account | Debit | Credit |
| --- | --- | --- |
| Liabilities:CC | ₹1,500.00 | |
| Expenses:Food | | ₹1,500.00 |

Result: owed back to **₹0**; net Food spend **₹0** (the refund credits
the original expense account, linked via `refund_of_txn_id`); net worth
**+₹1,500.00**.

### E7 — Split ₹1,000 payment = ₹700 food + ₹300 household (cash)

| Account | Debit | Credit |
| --- | --- | --- |
| Expenses:Food | ₹700.00 | |
| Expenses:Household | ₹300.00 | |
| Assets:Cash | | ₹1,000.00 |

Result: parts sum **exactly** to the payment (validated); a split whose
parts do not sum is rejected at the gate (E13 rules).

### E8 — Opening balance ₹50,000 on a bank account

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Bank | ₹50,000.00 | |
| Equity:Opening Balances | | ₹50,000.00 |

Result: books balanced from the first entry; equity carries the user's
starting position; net worth **₹50,000.00** = equity.

### E9 — Reversal of E2 (wrong entry)

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Cash | ₹2,000.00 | |
| Expenses:Food | | ₹2,000.00 |

Result: Cash restored to pre-E2; Food net **₹0**; net worth restored;
the mirror links to the original (`reverses_txn_id`). A reversal exists
exactly once per entry; retrying it returns the same reversal (idempotent),
and re-voiding with a different payload is rejected (INV-9).

### E10 — Edit E2 from ₹1,000 to ₹1,250 (corrected entry kept to original date)

Mechanics: E9-style mirror + a new posting of the corrected entry, linked
via the correction chain. Net effect: the ledger shows **only the
corrected entry** (original + mirror cancel); history shows all three
entries. The UI displays "Corrected — original kept for the record".

### E11 — Void with reason

Same mechanics as E9 plus `void_reason`. **The voided entry stays in the
journal** — its mirror cancels it numerically; "Voided" is a derived
display state, never a balance filter (the v1 "excluded from balances"
wording, combined with the mirror entry, would have double-counted —
finding F-002; property P11 proves the pair nets to zero on every
account).

### E12 — Multi-currency at average cost: $ wallet @80, spend at 85 — CORRECTED

Open: buy **$100 @ ₹80** → wallet book **$100 / ₹8,000.00**. Spend
**$10** when the rate is **₹85**:

| Account | Debit | Credit |
| --- | --- | --- |
| Expenses:Food | ₹850.00 | |
| Assets:USD Wallet | | ₹800.00 |
| FX:Realised gain | | ₹50.00 |

Result: the expense is **₹850** (transaction rate); the wallet releases
only **₹800** of average-cost book; the **₹50 basis gain is realised
immediately and explicitly** (the v1 version silently folded it into the
wallet's carrying value — finding F-008). Wallet book: **$90 /
₹7,200.00**. Net worth **−₹800.00** of book value (₹850 consumed −
₹50 realised gain). Market view at 85: $90 = ₹7,650.00 → **unrealised
₹450, disclosed, not journalled**.

Realising (sell the remaining $90 at 85):

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Bank | ₹7,650.00 | |
| Assets:USD Wallet | | ₹7,200.00 |
| FX:Realised gain | | ₹450.00 |

Total realised across the episode: **₹50 + ₹450 = ₹500.00** — identical
to the v1 total, but booked at the economically correct moments.

### E13 — Zero and invalid entries (rejected at the gate)

Zero amount; negative amount; unbalanced (₹100 debit vs ₹90 credit);
unknown account; self-transfer — all rejected with typed errors before
any write (P08 proves a rejection leaves the journal identical).

### E14 — Duplicate posting

The same idempotency key (a client-generated **UUID identifying one
creation attempt**, carried with the entry) posted twice — a crash-retry,
a double-tap: first attempt accepted, retry returns the original entry
(idempotent success); the same key with a *different* payload is rejected.
The `UNIQUE` constraint backs the domain check (INV-8, P07).

**Deliberate duplicates are possible** ("₹300 to Auto again? Keep both"):
the second entry carries a **new** idempotency key, because it is a new
creation intent — duplicate *detection* is a UX prompt
(`../features/TRANSACTIONS.md`), never a key collision. A payload-derived
key would make intentional duplicates unrepresentable.

### E15 — Interrupted database write

Header and postings commit in one transaction; a crash mid-write leaves
the journal byte-identical to before. The ledger can never observe a
partial entry.

### E16 — Partial refund ₹800 of a ₹2,000 expense

`Dr Assets:Cash ₹800 / Cr Expenses:Transport ₹800`, linked to the
original. Net transport spend **₹1,200.00**; net worth **+₹800.00**.

### E17 — Multiple refunds against one original (capped)

Refunds of ₹800, ₹500 and ₹700 against the ₹2,000 original: the first
two leave ₹700 refundable; the third (exactly ₹700) is accepted and the
net category spend is ₹0; a fourth refund of even ₹1 is rejected —
cumulative refunds may never exceed the original amount per category
account (P05).

### E18 — Refund after full card repayment (credit balance)

Purchase ₹1,500 on the card, repay ₹1,500 from bank (card back to ₹0),
then the full ₹1,500 refund arrives: the refund **debits the card** →
card balance **−₹1,500.00** (a credit balance: money the card owes the
user, displayed as a receivable). Net worth **+₹1,500.00**.

### E19 — Credit-card cashback ₹100

`Dr Liabilities:CC ₹100 / Cr Income:Cashback ₹100` — cashback is
**income** (one simple, reportable rule; a category-contra option would
distort category statistics). If the card carries a credit balance, the
cashback deepens it; the user may later transfer it out to a bank
account as a plain transfer.

### E20 — Card fees and interest

Annual fee ₹500 + interest ₹812: `Dr Expenses:CC Fees ₹500 / Dr
Expenses:Interest ₹812 / Cr Liabilities:CC ₹1,312`. Fees **reduce net
worth immediately** and add to the card balance — never silently.

### E21 — Loan draw ₹5,00,000

`Dr Assets:Bank ₹5,00,000 / Cr Liabilities:Home Loan ₹5,00,000`. Net
worth **unchanged** (assets and liabilities rise together).

### E22 — Loan EMI ₹10,000 = ₹8,200 principal + ₹1,800 interest

| Account | Debit | Credit |
| --- | --- | --- |
| Liabilities:Home Loan | ₹8,200.00 | |
| Expenses:Interest | ₹1,800.00 | |
| Assets:Bank | | ₹10,000.00 |

Result: loan owed **−₹8,200.00**; net worth **−₹1,800.00** (only the
interest is a cost; the principal is a transfer). Each part is a separate
posting, never merged.

### E23 — Extra principal repayment ₹50,000

A transfer from bank to the loan: owed **−₹50,000.00**, net worth
unchanged.

### E24 — Cross-currency conversion at a gain

Buy $100 @82 and $100 @80 (book: **$200 / ₹16,200**, average ₹81).
Convert $100 back at ₹84:

| Account | Debit | Credit |
| --- | --- | --- |
| Assets:Bank | ₹8,400.00 | |
| Assets:USD Wallet | | ₹8,100.00 |
| FX:Realised gain | | ₹300.00 |

Proceeds ₹8,400 vs average-cost release ₹8,100 → **₹300 gain booked
explicitly**; net worth +₹300. The remaining $100 stays at book ₹8,100
(average 81).

### E25 — Cross-currency conversion at a loss

Sell the remaining $100 at ₹79: proceeds ₹7,900 vs release ₹8,100 →
`Dr FX:Realised loss ₹200`; net worth **−₹200.00**. The FX account's
balance equals the cumulative realised gains/losses exactly.

### E26 — Exponent-0 currency (JPY)

A JPY wallet: buy ¥1,00,000 @ ₹0.58/¥ (book ¥1,00,000 / ₹58,000.00);
spend ¥10,000 at ₹0.60/¥: expense **₹6,000.00** (transaction rate),
wallet releases ₹5,800.00, **realised gain ₹200.00**; book ¥90,000 /
₹52,200.00. No fractions of a yen are ever stored.

### E27 — Foreign-currency refund

Wallet opened $100 @80; spent $10 @85 (E12 mechanics: expense ₹850,
release ₹800, gain ₹50). The $10 is refunded when the rate is ₹90: the
expense is reversed at the **original rate** (credit Expenses:Food
₹850.00); the returned $10 re-enters the wallet at the **refund-date
rate** (debit wallet ₹900.00); the ₹50 difference is an explicit FX gain.
Wallet book: **$100 / ₹8,100.00** (the returned dollars are a new lot at
90). Net worth **+₹900.00** for the refund entry.

### E28 — Cash reconciliation shortage

Counted cash is ₹150 less than the ledger: `Dr Expenses:Reconciliation
₹150 / Cr Assets:Cash ₹150`, with a reason. Net worth −₹150.00; the
adjustment is visible as a distinct entry with history.

### E29 — Cash reconciliation excess

Counted cash is ₹70 more: `Dr Assets:Cash ₹70 / Cr Income:Reconciliation
₹70`. Net worth +₹70.00.

### E30 — Negative balances are allowed

An expense may overdraw an asset account (bank overdraft, mistyped cash):
the balance is negative, displayed honestly with a warning, never
blocked — data is data, and the accounting equation still holds. A
liability account may show a credit balance (E18) on the same principle.

### E31 — Account closing

An account can be closed (archived with a closure date) only when its
balance is zero. With money remaining, the app blocks closure and offers
a final adjustment entry recording where the money went (for example
`Dr Equity:Closing Balances / Cr Assets:Cash`) — then closure proceeds.

### E32 — Changing a posted entry's date across periods

A ₹4,000 April expense dated wrongly (belongs to March): void + repost
dated 31 March. Total expenses are unchanged, but the April pair nets to
zero and March reports the ₹4,000 — and the audit trail keeps both
entries with their original payloads.

### E33 — Rounding residual posts to FX:Rounding

Buy $9.99 at ₹83.455/$ → book 999 cents / ₹833.72 (half-up). Spend it as
a 3-way split of $3.33 each: each part's base rounds to ₹277.91 — total
₹833.73, one paisa more than the wallet's ₹833.72 release. The entry
posts `Cr FX:Rounding ₹0.01`; the entry balances exactly and no paisa is
created or destroyed.

## 11. Reconciliation, historical balances, reporting

- **Reconciliation (cash counts):** E28/E29 — an adjustment entry records
  the difference with a reason; history of adjustments is visible
  (journey J3).
- **Historical balances:** point-in-time balance = sum of all postings
  dated strictly before the instant, plus opening equity — always
  recomputable, never a stored accumulator.
- **Net worth:** Σ assets − Σ liabilities **at book value** (§9.3), with
  the market view disclosed separately where a recent rate exists
  (`../features/NET_WORTH.md`).
- **Period reporting** groups by the entry's **local calendar date**
  (`DATABASE_SCHEMA.md` § date semantics) — time-zone changes never move
  an entry between days (E32).

## 12. Mandatory test encoding

Every example E1–E33 and every property P01–P12 becomes a named unit test
in the future `core:domain` module; the ported suite must reproduce the
harness output in `../audits/ACCOUNTING_VERIFICATION.md` before any UI
work begins (`../engineering/TESTING_STRATEGY.md`,
`../engineering/IMPLEMENTATION_SEQUENCE.md` Track 1 gate). The
accounting architecture is not "complete" until these exist and pass.
