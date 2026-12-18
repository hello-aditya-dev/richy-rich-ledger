#!/usr/bin/env python3
"""Property-based invariant checks over randomised journals.

These complement the worked examples: instead of fixed scenarios, random
valid (and deliberately invalid) event sequences are generated with a
FIXED SEED (deterministic, reproducible) and the specification's global
properties are asserted after every step.

Run:  python3 scripts/verification/run_all.py
"""

from __future__ import annotations

import random
from fractions import Fraction

from reference_model import (
    AccountType, AlreadyReversed, Journal, ModelError, RecurringBook,
    RefundExceeded, ValidationFailure, DuplicateKey, month_end_clamp, rate,
    round_half_up,
)

P = 100
SEED = 20261217  # fixed: every run is reproducible


def fresh(rng: random.Random) -> Journal:
    j = Journal()
    j.add_account("Assets:Bank", AccountType.ASSET)
    j.add_account("Assets:Cash", AccountType.ASSET)
    j.add_account("Assets:USD Wallet", AccountType.ASSET, "USD")
    j.add_account("Liabilities:CC", AccountType.LIABILITY)
    j.add_account("Income:Salary", AccountType.INCOME)
    j.add_account("Income:Cashback", AccountType.INCOME)
    j.add_account("Expenses:Food", AccountType.EXPENSE)
    j.add_account("Expenses:Transport", AccountType.EXPENSE)
    j.add_account("Equity:Opening Balances", AccountType.EQUITY)
    j.add_account("FX:Realised gain", AccountType.INCOME)
    j.add_account("FX:Realised loss", AccountType.EXPENSE)
    j.add_account("FX:Rounding", AccountType.INCOME)
    # opening balances so expenses have something to draw from
    for acct, amt in [("Assets:Bank", 500_000 * P), ("Assets:Cash", 50_000 * P),
                      ("Liabilities:CC", -0)]:
        if amt:
            j.post(None, "2027-01-01", "adjustment", [
                (acct, "debit", amt, "INR", amt),
                ("Equity:Opening Balances", "credit", amt, "INR", amt)])
    return j


def random_date(rng: random.Random) -> str:
    return f"2027-{rng.randint(1, 12):02d}-{rng.randint(1, 28):02d}"


def p01_every_entry_balances(rng: random.Random) -> None:
    """INV-1: every journal entry balances, in the base currency, always."""
    j = fresh(rng)
    for i in range(200):
        kind = rng.choice(["income", "expense_cc", "expense_cash",
                           "transfer", "void"])
        if kind == "income":
            amt = rng.randint(1, 100_000)
            j.post(f"k{i}", random_date(rng), "income", [
                ("Assets:Bank", "debit", amt, "INR", amt),
                ("Income:Salary", "credit", amt, "INR", amt)])
        elif kind == "expense_cash":
            amt = rng.randint(1, 20_000)
            j.post(f"k{i}", random_date(rng), "expense", [
                ("Expenses:Food", "debit", amt, "INR", amt),
                ("Assets:Cash", "credit", amt, "INR", amt)])
        elif kind == "expense_cc":
            amt = rng.randint(1, 30_000)
            j.post(f"k{i}", random_date(rng), "expense", [
                ("Expenses:Transport", "debit", amt, "INR", amt),
                ("Liabilities:CC", "credit", amt, "INR", amt)])
        elif kind == "transfer":
            amt = rng.randint(1, 10_000)
            j.post(f"k{i}", random_date(rng), "transfer", [
                ("Assets:Cash", "debit", amt, "INR", amt),
                ("Assets:Bank", "credit", amt, "INR", amt)])
        else:
            posts = [t for t in j.history()
                     if t.txn_type == "expense" and not j.is_voided(t.guid)]
            if posts:
                try:
                    j.void(rng.choice(posts).guid, "random void",
                           random_date(rng))
                except ModelError:
                    pass  # defensive: double-void attempts are rejected
        for t in j.history():
            dr = sum(p.amount_base for p in t.postings if p.side == "debit")
            cr = sum(p.amount_base for p in t.postings if p.side == "credit")
            assert dr == cr, f"unbalanced entry {t.guid}: {dr} != {cr}"
    assert j.equity_identity_gap() == 0, "identity must hold after 200 events"


def p02_transfers_preserve_net_worth(rng: random.Random) -> None:
    """Any valid single-currency transfer leaves net worth unchanged."""
    j = fresh(rng)
    for i in range(100):
        before = j.net_worth()
        amt = rng.randint(1, 5_000)
        j.post(f"k{i}", random_date(rng), "transfer", [
            ("Assets:Cash", "debit", amt, "INR", amt),
            ("Assets:Bank", "credit", amt, "INR", amt)])
        assert j.net_worth() == before, "transfer changed net worth"
    # a "transfer" to the same account is not a transfer: rejected
    try:
        j.post("bad", "2027-01-01", "transfer", [
            ("Assets:Cash", "debit", 100, "INR", 100),
            ("Assets:Cash", "credit", 100, "INR", 100)])
        raise AssertionError("self-transfer accepted")
    except ValidationFailure:
        pass


def p03_cc_purchase_and_repayment(rng: random.Random) -> None:
    """A card purchase reduces net worth by its amount; the repayment
    changes net worth by exactly zero."""
    j = fresh(rng)
    for i in range(50):
        amt = rng.randint(1, 100_000)
        before = j.net_worth()
        j.post(f"buy{i}", "2027-01-05", "expense", [
            ("Expenses:Food", "debit", amt, "INR", amt),
            ("Liabilities:CC", "credit", amt, "INR", amt)])
        assert j.net_worth() == before - amt, "purchase must cost net worth"
        before = j.net_worth()
        j.post(f"pay{i}", "2027-01-06", "transfer", [
            ("Liabilities:CC", "debit", amt, "INR", amt),
            ("Assets:Bank", "credit", amt, "INR", amt)])
        assert j.net_worth() == before, "repayment must be net-worth neutral"
    assert j.balance("Liabilities:CC") == 0


def p04_reversal_exact_opposite(rng: random.Random) -> None:
    """A complete reversal produces the exact opposite financial effect:
    after posting an entry and voiding it, every account is back to its
    pre-entry balance."""
    j = fresh(rng)
    for i in range(50):
        amt = rng.randint(1, 10_000)
        snap = {a: j.balance(a) for a in j.accounts}  # BEFORE the entry
        t = j.post(f"k{i}", "2027-02-05", "expense", [
            ("Expenses:Transport", "debit", amt, "INR", amt),
            ("Assets:Cash", "credit", amt, "INR", amt)])
        j.void(t.guid, "reversal test", "2027-02-06")
        for a in j.accounts:
            assert j.balance(a) == snap[a], \
                f"entry + void did not restore {a}"
        # and the void cannot be repeated with a different payload
        try:
            j.void(t.guid, "different reason", "2027-02-07")
            raise AssertionError("double void accepted")
        except ModelError:
            pass


def p05_refunds_capped(rng: random.Random) -> None:
    """Refunds can never exceed the refundable remaining amount."""
    j = fresh(rng)
    for i in range(30):
        amt = rng.randint(1_000, 50_000)
        t = j.post(f"k{i}", "2027-03-01", "expense", [
            ("Expenses:Food", "debit", amt, "INR", amt),
            ("Assets:Cash", "credit", amt, "INR", amt)])
        refunded = 0
        for r in range(rng.randint(1, 4)):
            part = rng.randint(1, amt)
            if refunded + part > amt:
                try:
                    j.refund("2027-03-02", t.guid, "Assets:Cash", part,
                             key=f"r{i}-{r}")
                    raise AssertionError("over-refund accepted")
                except RefundExceeded:
                    break
            j.refund("2027-03-02", t.guid, "Assets:Cash", part,
                     key=f"r{i}-{r}")
            refunded += part
        # the category can never go below the refunded-away amount
        assert j.balance("Expenses:Food") >= 0, "category over-refunded"


def p06_fx_reconciliation(rng: random.Random) -> None:
    """FX accounts reconcile exactly under the average-cost policy, and no
    money is created or destroyed anywhere in the journal."""
    j = fresh(rng)
    usd_rates = [80, 82, 84, 79, 85, 81]
    for i in range(60):
        action = rng.choice(["buy", "spend", "sell"])
        r = rate(rng.choice(usd_rates))
        try:
            if action == "buy":
                native = rng.randint(1, 20_000)
                j.fx_buy(random_date(rng), "Assets:Bank",
                         "Assets:USD Wallet", native, r, key=f"k{i}")
            elif action == "spend":
                native = rng.randint(1, 5_000)
                j.fx_expense(random_date(rng), "Assets:USD Wallet",
                             "Expenses:Food", native, r, key=f"k{i}")
            else:
                n, _b = j.book("Assets:USD Wallet")
                if n <= 0:
                    continue
                native = rng.randint(1, n)
                j.fx_sell(random_date(rng), "Assets:USD Wallet",
                          "Assets:Bank", native, r, key=f"k{i}")
        except ModelError:
            continue  # e.g. insufficient book — fine, property still holds
        j.check_fx_consistency()
        assert j.equity_identity_gap() == 0, "money created or destroyed"
    j.check_fx_consistency()
    assert j.equity_identity_gap() == 0


def p07_idempotency(rng: random.Random) -> None:
    """Duplicate idempotency keys can never create duplicate postings."""
    j = fresh(rng)
    for i in range(50):
        amt = rng.randint(1, 5_000)
        lines = [("Expenses:Food", "debit", amt, "INR", amt),
                 ("Assets:Cash", "credit", amt, "INR", amt)]
        first = j.post(f"dup{i}", "2027-04-01", "expense", lines)
        snapshot = j.balance("Expenses:Food")
        # retry with the same payload -> same entry, nothing new
        again = j.post(f"dup{i}", "2027-04-01", "expense", lines)
        assert again.guid == first.guid
        assert j.balance("Expenses:Food") == snapshot
        # same key, different payload -> rejected
        try:
            j.post(f"dup{i}", "2027-04-01", "expense", [
                ("Expenses:Food", "debit", amt + 1, "INR", amt + 1),
                ("Assets:Cash", "credit", amt + 1, "INR", amt + 1)])
            raise AssertionError("key reuse with new payload accepted")
        except DuplicateKey:
            pass
        assert j.balance("Expenses:Food") == snapshot


def p08_atomicity(rng: random.Random) -> None:
    """A rejected write leaves the journal identical — verified by deep
    comparison after every failure."""
    j = fresh(rng)
    for i in range(50):
        amt = rng.randint(1, 5_000)
        j.post(f"k{i}", "2027-05-01", "expense", [
            ("Expenses:Food", "debit", amt, "INR", amt),
            ("Assets:Cash", "credit", amt, "INR", amt)])
        snapshot = (len(j.history()), j.net_worth(),
                    [t.guid for t in j.history()],
                    [(t.guid, [(p.account, p.side, p.amount_native,
                                p.amount_base) for p in t.postings])
                     for t in j.history()])
        # attempt an invalid write (unbalanced)
        try:
            j.post(f"bad{i}", "2027-05-02", "expense", [
                ("Expenses:Food", "debit", amt, "INR", amt),
                ("Assets:Cash", "credit", amt - 1, "INR", amt - 1)])
            raise AssertionError("unbalanced entry accepted")
        except ValidationFailure:
            pass
        after = (len(j.history()), j.net_worth(),
                 [t.guid for t in j.history()],
                 [(t.guid, [(p.account, p.side, p.amount_native,
                             p.amount_base) for p in t.postings])
                  for t in j.history()])
        assert snapshot == after, "rejected write mutated the journal"


def p09_backup_round_trip(rng: random.Random) -> None:
    """Export → import reproduces identical balances and net worth."""
    j = fresh(rng)
    for i in range(40):
        kind = rng.choice(["income", "expense", "transfer", "cc"])
        amt = rng.randint(1, 20_000)
        if kind == "income":
            j.post(f"k{i}", random_date(rng), "income", [
                ("Assets:Bank", "debit", amt, "INR", amt),
                ("Income:Salary", "credit", amt, "INR", amt)])
        elif kind == "expense":
            j.post(f"k{i}", random_date(rng), "expense", [
                ("Expenses:Food", "debit", amt, "INR", amt),
                ("Assets:Cash", "credit", amt, "INR", amt)])
        elif kind == "transfer":
            j.post(f"k{i}", random_date(rng), "transfer", [
                ("Assets:Cash", "debit", amt, "INR", amt),
                ("Assets:Bank", "credit", amt, "INR", amt)])
        else:
            j.post(f"k{i}", random_date(rng), "expense", [
                ("Expenses:Transport", "debit", amt, "INR", amt),
                ("Liabilities:CC", "credit", amt, "INR", amt)])
    j.fx_buy("2027-06-01", "Assets:Bank", "Assets:USD Wallet", 15_000,
             rate(82), key="fx")
    j.fx_expense("2027-06-02", "Assets:USD Wallet", "Expenses:Food",
                 2_000, rate(84), key="fx2")
    restored = Journal.import_(j.export())
    for a in j.accounts:
        assert j.balance(a) == restored.balance(a), f"balance drift on {a}"
    assert j.net_worth() == restored.net_worth(), "net-worth drift"
    assert j.book("Assets:USD Wallet") == restored.book("Assets:USD Wallet")
    assert len(j.history()) == len(restored.history())


def p10_recurring_idempotency(rng: random.Random) -> None:
    """A rule materialises exactly once per date, even under retries —
    including process-death simulations between materialise and confirm."""
    book = RecurringBook()
    j = fresh(rng)
    payload = {"key": None, "type": "expense",
               "lines": [("Expenses:Food", "debit", 5_000 * P, "INR",
                          5_000 * P),
                         ("Assets:Bank", "credit", 5_000 * P, "INR",
                          5_000 * P)]}
    for month in range(1, 13):
        date = f"2027-{month:02d}-05"
        # simulate a crash-retry loop: materialise called 1–3 times
        for _ in range(rng.randint(1, 3)):
            book.materialise("rent", date, payload)
        # and confirm called 1–2 times (retry after process death)
        payload["key"] = f"rent:{date}"
        for _ in range(rng.randint(1, 2)):
            book.confirm("rent", date, j)
    instances = [i for i in book.instances.values()
                 if i["rule_id"] == "rent"]
    assert len(instances) == 12, "one instance per month, exactly"
    assert all(i["state"] == "confirmed" for i in instances)
    rent_posts = [t for t in j.history() if t.idempotency_key
                  and t.idempotency_key.startswith("rent:")]
    assert len(rent_posts) == 12, f"12 postings, got {len(rent_posts)}"
    assert j.balance("Expenses:Food") == 12 * 5_000 * P
    # month-end clamping: a rule on the 31st runs on 28/29/30-day months
    assert month_end_clamp(31, 2027, 2) == "2027-02-28"
    assert month_end_clamp(31, 2027, 4) == "2027-04-30"
    assert month_end_clamp(31, 2027, 1) == "2027-01-31"
    assert month_end_clamp(30, 2027, 2) == "2027-02-28"


def p11_void_never_excludes(rng: random.Random) -> None:
    """Balance queries include voided originals and their reversals —
    the pair always nets to zero. This is the property the v1 wording
    violated ('voided entries are excluded from balances'), which would
    have double-counted the mirror entry."""
    j = fresh(rng)
    amt = 2_000 * P
    t = j.post("k", "2027-07-01", "expense", [
        ("Expenses:Food", "debit", amt, "INR", amt),
        ("Assets:Cash", "credit", amt, "INR", amt)])
    cash_before_void = j.balance("Assets:Cash")
    j.void(t.guid, "test", "2027-07-02")
    # both entries still contribute to the SAME balances: net zero effect
    assert j.balance("Assets:Cash") == cash_before_void + amt, \
        "void must restore cash through the mirror entry"
    # the two entries together must net to zero on every account
    for a in j.accounts:
        s = sum((p.amount_base if p.side == "debit" else -p.amount_base)
                for tx in j.history() if tx.guid in (t.guid,
                                                     j.reversal_of[t.guid])
                for p in tx.postings if p.account == a)
        assert s == 0, f"void pair does not net to zero on {a}"


def p12_net_worth_identity(rng: random.Random) -> None:
    """Net worth == equity + income − expenses, at all times, on random
    journals (the accounting equation as an independent check)."""
    j = fresh(rng)
    for i in range(150):
        kind = rng.choice(["income", "expense", "transfer", "cc", "void"])
        if kind == "income":
            amt = rng.randint(1, 50_000)
            j.post(f"k{i}", random_date(rng), "income", [
                ("Assets:Bank", "debit", amt, "INR", amt),
                ("Income:Salary", "credit", amt, "INR", amt)])
        elif kind == "expense":
            amt = rng.randint(1, 20_000)
            j.post(f"k{i}", random_date(rng), "expense", [
                ("Expenses:Food", "debit", amt, "INR", amt),
                ("Assets:Cash", "credit", amt, "INR", amt)])
        elif kind == "transfer":
            amt = rng.randint(1, 10_000)
            j.post(f"k{i}", random_date(rng), "transfer", [
                ("Assets:Cash", "debit", amt, "INR", amt),
                ("Assets:Bank", "credit", amt, "INR", amt)])
        elif kind == "cc":
            amt = rng.randint(1, 20_000)
            j.post(f"k{i}", random_date(rng), "expense", [
                ("Expenses:Transport", "debit", amt, "INR", amt),
                ("Liabilities:CC", "credit", amt, "INR", amt)])
        else:
            posts = [t for t in j.history()
                     if t.txn_type == "expense" and not j.is_voided(t.guid)]
            if posts:
                try:
                    j.void(rng.choice(posts).guid, "x", random_date(rng))
                except ModelError:
                    pass  # defensive: double-void attempts are rejected
        q = sum(j.balance(a) for a, ac in j.accounts.items()
                if ac.type == AccountType.EQUITY)
        inc = sum(j.balance(a) for a, ac in j.accounts.items()
                  if ac.type == AccountType.INCOME)
        exp = sum(j.balance(a) for a, ac in j.accounts.items()
                  if ac.type == AccountType.EXPENSE)
        assert j.net_worth() == q + inc - exp, \
            "net worth != equity + income − expenses"


PROPERTY_TESTS = [
    ("P01  INV-1: every entry balances (200 random events)", p01_every_entry_balances),
    ("P02  transfers preserve net worth; self-transfer rejected", p02_transfers_preserve_net_worth),
    ("P03  CC purchase −NW / repayment neutral (50 cycles)", p03_cc_purchase_and_repayment),
    ("P04  reversal is the exact opposite; no double void", p04_reversal_exact_opposite),
    ("P05  refunds capped at refundable remaining", p05_refunds_capped),
    ("P06  FX average-cost reconciliation; no money lost", p06_fx_reconciliation),
    ("P07  idempotency keys never duplicate postings", p07_idempotency),
    ("P08  rejected writes leave the journal identical", p08_atomicity),
    ("P09  backup export/import round-trip identity", p09_backup_round_trip),
    ("P10  recurring materialisation once per date", p10_recurring_idempotency),
    ("P11  voided pairs stay in balances and net to zero", p11_void_never_excludes),
    ("P12  net worth == equity + income − expenses", p12_net_worth_identity),
]


def run() -> tuple[int, int]:
    passed = failed = 0
    for name, fn in PROPERTY_TESTS:
        rng = random.Random(SEED)  # same seed per test → reproducible
        try:
            fn(rng)
            print(f"  PASS  {name}")
            passed += 1
        except Exception as e:  # noqa: BLE001
            print(f"  FAIL  {name}\n        {type(e).__name__}: {e}")
            failed += 1
    return passed, failed
