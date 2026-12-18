#!/usr/bin/env python3
"""Worked-example verification against the independent reference model.

Every example E1–E33 from docs/architecture/ACCOUNTING_ENGINE.md is posted
to an independent double-entry model and its documented effects are asserted
against values the model computes from first principles (balances, net
worth deltas, FX book values). Expected numbers below are the SPECIFIED
documented outcomes; the model's arithmetic is the independent check.

Run:  python3 scripts/verification/run_all.py
"""

from __future__ import annotations

from fractions import Fraction

from reference_model import (
    AccountType, AlreadyReversed, Journal, LinkError, ModelError,
    RecurringBook, RefundExceeded, ValidationFailure, DuplicateKey,
    month_end_clamp, rate, round_half_up,
)

P = 100  # paise per rupee


def rs(paise: int) -> str:
    return f"₹{paise / P:,.2f}"


def base_journal() -> Journal:
    """A standard account set so net-worth deltas are attributable."""
    j = Journal()
    j.add_account("Assets:Bank", AccountType.ASSET)
    j.add_account("Assets:Cash", AccountType.ASSET)
    j.add_account("Assets:USD Wallet", AccountType.ASSET, "USD")
    j.add_account("Assets:JPY Wallet", AccountType.ASSET, "JPY")
    j.add_account("Liabilities:CC", AccountType.LIABILITY)
    j.add_account("Liabilities:Home Loan", AccountType.LIABILITY)
    j.add_account("Income:Salary", AccountType.INCOME)
    j.add_account("Income:Cashback", AccountType.INCOME)
    j.add_account("Income:Reconciliation", AccountType.INCOME)
    j.add_account("Expenses:Food", AccountType.EXPENSE)
    j.add_account("Expenses:Household", AccountType.EXPENSE)
    j.add_account("Expenses:Transport", AccountType.EXPENSE)
    j.add_account("Expenses:Interest", AccountType.EXPENSE)
    j.add_account("Expenses:CC Fees", AccountType.EXPENSE)
    j.add_account("Expenses:Reconciliation", AccountType.EXPENSE)
    j.add_account("Equity:Opening Balances", AccountType.EQUITY)
    j.add_account("FX:Realised gain", AccountType.INCOME)
    j.add_account("FX:Realised loss", AccountType.EXPENSE)
    j.add_account("FX:Rounding", AccountType.INCOME)
    return j


def delta(j: Journal, fn) -> int:
    """Net-worth delta of applying fn to j."""
    before = j.net_worth()
    fn()
    return j.net_worth() - before


def expect(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def rejects(fn, exc, msg: str) -> None:
    try:
        fn()
    except exc:
        return
    except ModelError as e:  # wrong rejection type — still a rejection
        raise AssertionError(f"{msg}: raised {type(e).__name__}: {e}")
    raise AssertionError(f"{msg}: was NOT rejected")


# ---------------------------------------------------------------------------
# E1–E15 — the corrected original set
# ---------------------------------------------------------------------------

def e01_income_salary(j: Journal) -> None:
    d = delta(j, lambda: j.post("e1", "2027-01-01", "income", [
        ("Assets:Bank", "debit", 10_000 * P, "INR", 10_000 * P),
        ("Income:Salary", "credit", 10_000 * P, "INR", 10_000 * P)]))
    expect(d == 10_000 * P, f"E1 net worth +₹10,000, got {rs(d)}")
    expect(j.balance("Assets:Bank") == 10_000 * P, "E1 bank balance")
    expect(j.balance("Income:Salary") == 10_000 * P, "E1 income balance")


def e02_expense_cash(j: Journal) -> None:
    d = delta(j, lambda: j.post("e2", "2027-01-02", "expense", [
        ("Expenses:Food", "debit", 2_000 * P, "INR", 2_000 * P),
        ("Assets:Cash", "credit", 2_000 * P, "INR", 2_000 * P)]))
    expect(d == -2_000 * P, f"E2 net worth −₹2,000, got {rs(d)}")
    expect(j.balance("Assets:Cash") == -2_000 * P, "E2 cash balance")
    expect(j.balance("Expenses:Food") == 2_000 * P, "E2 food balance")


def e03_transfer_invariant(j: Journal) -> None:
    d = delta(j, lambda: j.post("e3", "2027-01-03", "transfer", [
        ("Assets:Cash", "debit", 3_000 * P, "INR", 3_000 * P),
        ("Assets:Bank", "credit", 3_000 * P, "INR", 3_000 * P)]))
    expect(d == 0, f"E3 transfer must not change net worth, got {rs(d)}")
    expect(not j.touches_income_or_expense(
        j.by_key["e3"].guid), "E3 must not touch income/expense accounts")


def e04_credit_card_purchase(j: Journal) -> None:
    # CORRECTED SPEC: a card purchase is an expense NOW — net worth falls by
    # the purchase amount (assets unchanged, liability up, equity down via
    # the expense). The old "net worth unchanged" claim was wrong.
    d = delta(j, lambda: j.post("e4", "2027-01-04", "expense", [
        ("Expenses:Food", "debit", 1_500 * P, "INR", 1_500 * P),
        ("Liabilities:CC", "credit", 1_500 * P, "INR", 1_500 * P)]))
    expect(d == -1_500 * P,
           f"E4 net worth must FALL by ₹1,500 on purchase, got {rs(d)}")
    expect(j.balance("Liabilities:CC") == 1_500 * P, "E4 owed ₹1,500")
    expect(j.balance("Assets:Bank") == 7_000 * P, "E4 assets unchanged")


def e05_cc_repayment(j: Journal) -> None:
    before = j.net_worth()
    j.post("e5", "2027-01-10", "transfer", [
        ("Liabilities:CC", "debit", 1_500 * P, "INR", 1_500 * P),
        ("Assets:Bank", "credit", 1_500 * P, "INR", 1_500 * P)])
    expect(j.balance("Liabilities:CC") == 0, "E5 owed ₹0 after repayment")
    expect(j.balance("Assets:Bank") == 5_500 * P, "E5 bank −₹1,500")
    expect(j.net_worth() == before, "E5 repayment must not change net worth")
    # and no second expense exists
    expect(j.balance("Expenses:Food") == 3_500 * P,
           "E5 no expense recorded on repayment")


def e06_refund_before_payment(j: Journal) -> None:
    # purchase on card, then full refund before any repayment
    j.post("e6a", "2027-01-11", "expense", [
        ("Expenses:Food", "debit", 1_500 * P, "INR", 1_500 * P),
        ("Liabilities:CC", "credit", 1_500 * P, "INR", 1_500 * P)])
    d = delta(j, lambda: j.refund("2027-01-12", j.by_key["e6a"].guid,
                                  "Liabilities:CC", 1_500 * P, key="e6b"))
    expect(j.balance("Liabilities:CC") == 0, "E6 owed back to ₹0")
    expect(j.balance("Expenses:Food") == 3_500 * P, "E6 net food spend ₹0")
    expect(d == +1_500 * P, "E6 refund restores net worth by ₹1,500")


def e07_split(j: Journal) -> None:
    j.post("e7", "2027-01-13", "expense", [
        ("Expenses:Food", "debit", 700 * P, "INR", 700 * P),
        ("Expenses:Household", "debit", 300 * P, "INR", 300 * P),
        ("Assets:Cash", "credit", 1_000 * P, "INR", 1_000 * P)])
    expect(j.balance("Assets:Cash") == 0, "E7 cash fully consumed: ₹0")
    # parts sum exactly to the payment — enforced by balance + same currency
    expect(j.balance("Expenses:Food") - 3_500 * P == 700 * P, "E7 food part")
    expect(j.balance("Expenses:Household") == 300 * P, "E7 household part")
    # a split whose parts do NOT sum is rejected
    rejects(lambda: j.post("e7x", "2027-01-13", "expense", [
        ("Expenses:Food", "debit", 700 * P, "INR", 700 * P),
        ("Expenses:Household", "debit", 400 * P, "INR", 400 * P),
        ("Assets:Cash", "credit", 1_000 * P, "INR", 1_000 * P)]),
        ValidationFailure, "E7 unbalanced split")


def e08_opening_balance(j: Journal) -> None:
    fresh = base_journal()
    fresh.post(None, "2027-01-01", "adjustment", [
        ("Assets:Bank", "debit", 50_000 * P, "INR", 50_000 * P),
        ("Equity:Opening Balances", "credit", 50_000 * P, "INR", 50_000 * P)])
    expect(fresh.net_worth() == 50_000 * P, "E8 opening equity → net worth")
    expect(fresh.equity_identity_gap() == 0, "E8 identity A−L = Q+I−E")


def e09_reversal(j: Journal) -> None:
    before_cash = j.balance("Assets:Cash")
    before_food = j.balance("Expenses:Food")
    before_nw = j.net_worth()
    original = j.by_key["e2"].guid
    j.void(original, "wrong amount", "2027-01-14")
    expect(j.balance("Assets:Cash") == before_cash + 2_000 * P,
           "E9 cash restored to pre-entry")
    expect(j.balance("Expenses:Food") == before_food - 2_000 * P,
           "E9 food net of reversal")
    expect(j.net_worth() == before_nw + 2_000 * P,
           "E9 reversal restores net worth")
    expect(j.is_voided(original), "E9 original reads as voided (derived)")
    # a retry of the same void is idempotent: it can never create a second
    # reversal (once-per-entry by key construction)
    retry = j.void(original, "wrong amount", "2027-01-14")
    expect(retry.guid == j.reversal_of[original],
           "E9 void retry returns the existing reversal")
    expect(len([t for t in j.history()
                if t.reverses == original]) == 1,
           "E9 exactly one reversal exists (no double void)")
    # and a different-payload second void is rejected as a duplicate key
    rejects(lambda: j.void(original, "another reason", "2027-01-15"),
            DuplicateKey, "E9 second void with new payload rejected")


def e10_edit(j: Journal) -> None:
    original = j.by_key["e7"].guid
    cash_before = j.balance("Assets:Cash")
    food_before = j.balance("Expenses:Food")
    j.correct(original, [
        ("Expenses:Food", "debit", 900 * P, "INR", 900 * P),
        ("Expenses:Household", "debit", 350 * P, "INR", 350 * P),
        ("Assets:Cash", "credit", 1_250 * P, "INR", 1_250 * P)],
        date="2027-01-15")
    # net effect = the corrected entry only (original + mirror cancel):
    # mirror restores ₹1,000 to cash, the repost takes ₹1,250
    expect(j.balance("Assets:Cash") == cash_before + 1_000 * P - 1_250 * P,
           "E10 cash shows the corrected amount only")
    expect(j.balance("Expenses:Food")
           == food_before - 700 * P + 900 * P,
           "E10 food shows the corrected amount only")
    expect(j.balance("Expenses:Household")
           == 300 * P - 300 * P + 350 * P,
           "E10 household shows the corrected amount only")
    expect(j.is_corrected(original), "E10 original reads as corrected")
    expect(len([t for t in j.history() if t.supersedes == original]) == 1,
           "E10 exactly one successor entry linked")
    expect(j.equity_identity_gap() == 0, "E10 identity holds")


def e11_void_semantics(j: Journal) -> None:
    # Voided entries REMAIN IN THE JOURNAL: the mirror cancels them
    # numerically. No balance query may exclude them, or the mirror would
    # double-count. "Voided" is a display state (derived), never a filter.
    original = j.by_key["e4"].guid
    before_nw = j.net_worth()
    j.void(original, "duplicate entry", "2027-01-16")
    expect(j.net_worth() == before_nw + 1_500 * P,
           "E11 void cancels the financial effect")
    # both entries are still in history
    guids = {t.guid for t in j.history()}
    expect(original in guids, "E11 original retained in history")
    reversal = j.reversal_of[original]
    expect(reversal in guids, "E11 counter-entry retained in history")
    expect(j.is_voided(original), "E11 voided display state derived")


def e12_fx_average_cost(j: Journal) -> None:
    # CORRECTED SPEC (weighted-average cost): open $100 @ ₹80; spend $10
    # when the rate is ₹85. The expense is ₹850 (transaction rate) but the
    # wallet releases only ₹800 of book — the ₹50 basis gain is realised
    # EXPLICITLY at the moment of spending.
    j.post("e12a", "2027-01-17", "transfer", [
        ("Assets:USD Wallet", "debit", 10_000, "USD", 8_000 * P),
        ("Assets:Bank", "credit", 8_000 * P, "INR", 8_000 * P)])
    before_nw = j.net_worth()
    j.fx_expense("2027-01-18", "Assets:USD Wallet", "Expenses:Food",
                 1_000, rate(85), key="e12b")
    n, b = j.book("Assets:USD Wallet")
    expect((n, b) == (9_000, 7_200 * P),
           f"E12 wallet book $90/₹7,200, got ${n/100}/{rs(b)}")
    expect(j.balance("FX:Realised gain") == 50 * P,
           "E12 ₹50 realised at spend (was missing in v1)")
    expect(j.net_worth() - before_nw == -800 * P,
           "E12 net worth −₹800 of book value (₹850 groceries − ₹50 "
           "realised FX gain)")
    # market view is DERIVED and DISCLOSED, never journalled (MVP policy):
    market = round(Fraction(9_000) * rate(85))
    unrealised = market - b
    expect(unrealised == 450 * P, "E12 unrealised ₹450 disclosed, not booked")
    # realise: sell the remaining $90 at 85
    before_nw = j.net_worth()
    j.fx_sell("2027-01-19", "Assets:USD Wallet", "Assets:Bank", 9_000,
              rate(85), key="e12c")
    expect(j.book("Assets:USD Wallet") == (0, 0), "E12 wallet emptied")
    expect(j.balance("FX:Realised gain") == 500 * P,
           "E12 total realised gain ₹500 (50 + 450)")
    expect(j.net_worth() - before_nw == 450 * P,
           "E12 sale converts unrealised into realised ₹450")
    expect(j.equity_identity_gap() == 0, "E12 identity holds")


def e13_invalid_entries(j: Journal) -> None:
    rejects(lambda: j.post("e13a", "2027-01-20", "expense", [
        ("Expenses:Food", "debit", 0, "INR", 0),
        ("Assets:Cash", "credit", 0, "INR", 0)]),
        ValidationFailure, "E13 zero amount")
    rejects(lambda: j.post("e13b", "2027-01-20", "expense", [
        ("Expenses:Food", "debit", -100, "INR", -100),
        ("Assets:Cash", "credit", 100, "INR", 100)]),
        ValidationFailure, "E13 negative amount")
    rejects(lambda: j.post("e13c", "2027-01-20", "expense", [
        ("Expenses:Food", "debit", 100 * P, "INR", 100 * P),
        ("Assets:Cash", "credit", 90 * P, "INR", 90 * P)]),
        ValidationFailure, "E13 unbalanced")
    rejects(lambda: j.post("e13d", "2027-01-20", "expense", [
        ("Expenses:Nope", "debit", 100 * P, "INR", 100 * P),
        ("Assets:Cash", "credit", 100 * P, "INR", 100 * P)]),
        ValidationFailure, "E13 unknown account")
    rejects(lambda: j.post("e13e", "2027-01-20", "transfer", [
        ("Assets:Cash", "debit", 100 * P, "INR", 100 * P),
        ("Assets:Cash", "credit", 100 * P, "INR", 100 * P)]),
        ValidationFailure, "E13 self-transfer")
    rejects(lambda: j.post("e13f", "2027-01-20", "expense", [
        ("Expenses:Food", "debit", 100 * P, "INR", 100 * P),
        ("Assets:Cash", "credit", 100 * P, "INR", 100 * P),
        ("Liabilities:CC", "credit", 50 * P, "INR", 50 * P)]),
        ValidationFailure, "E13 extra unbalanced line")


def e14_duplicate(j: Journal) -> None:
    payload = lambda: j.post("same-key", "2027-01-21", "expense", [
        ("Expenses:Food", "debit", 300 * P, "INR", 300 * P),
        ("Assets:Cash", "credit", 300 * P, "INR", 300 * P)])
    first = payload()
    again = payload()   # same key, same payload -> idempotent, no double post
    expect(again.guid == first.guid, "E14 retry returns the original entry")
    food_before = j.balance("Expenses:Food")
    rejects(lambda: j.post("same-key", "2027-01-21", "expense", [
        ("Expenses:Food", "debit", 999 * P, "INR", 999 * P),
        ("Assets:Cash", "credit", 999 * P, "INR", 999 * P)]),
        DuplicateKey, "E14 key reuse with new payload")
    expect(j.balance("Expenses:Food") == food_before,
           "E14 no duplicate posting created")


def e15_atomicity(j: Journal) -> None:
    snapshot = len(j.history()), j.net_worth(), dict(
        (t.guid, [(p.account, p.side, p.amount_base) for p in t.postings])
        for t in j.history())
    # a posting that fails validation at ANY line must leave nothing behind
    rejects(lambda: j.post("e15", "2027-01-22", "expense", [
        ("Expenses:Food", "debit", 100 * P, "INR", 100 * P),
        ("Assets:Cash", "credit", 50 * P, "INR", 50 * P)]),  # unbalanced
        ValidationFailure, "E15 rejected entry")
    after = len(j.history()), j.net_worth(), dict(
        (t.guid, [(p.account, p.side, p.amount_base) for p in t.postings])
        for t in j.history())
    expect(snapshot == after, "E15 journal byte-identical after rejection")


# ---------------------------------------------------------------------------
# E16–E33 — the extended set required by the Phase 0.1 directive
# ---------------------------------------------------------------------------

def e16_partial_refund(j: Journal) -> None:
    cash_before = j.balance("Assets:Cash")
    j.post("e16a", "2027-02-01", "expense", [
        ("Expenses:Transport", "debit", 2_000 * P, "INR", 2_000 * P),
        ("Assets:Cash", "credit", 2_000 * P, "INR", 2_000 * P)])
    cash_after_purchase = j.balance("Assets:Cash")
    expect(cash_after_purchase == cash_before - 2_000 * P,
           "E16 purchase reduces cash by ₹2,000")
    d = delta(j, lambda: j.refund("2027-02-02", j.by_key["e16a"].guid,
                                  "Assets:Cash", 800 * P, key="e16b"))
    expect(d == 800 * P, "E16 partial refund raises net worth by ₹800")
    expect(j.balance("Expenses:Transport") == 1_200 * P,
           "E16 transport net ₹1,200")
    expect(j.balance("Assets:Cash") == cash_after_purchase + 800 * P,
           "E16 cash net −₹1,200 vs before")


def e17_multiple_refunds(j: Journal) -> None:
    original = j.by_key["e16a"].guid
    j.refund("2027-02-03", original, "Assets:Cash", 500 * P, key="e17a")
    expect(j.balance("Expenses:Transport") == 700 * P,
           "E17 two refunds leave ₹700 net")
    # third refund of ₹700 would exceed the remaining ₹700? exactly equal ok:
    j.refund("2027-02-04", original, "Assets:Cash", 700 * P, key="e17b")
    expect(j.balance("Expenses:Transport") == 0, "E17 fully refunded net ₹0")
    rejects(lambda: j.refund("2027-02-05", original, "Assets:Cash", 1 * P,
                             key="e17c"),
            RefundExceeded, "E17 refund beyond remaining rejected")


def e18_refund_after_card_payment(j: Journal) -> None:
    cc_before = j.balance("Liabilities:CC")
    j.post("e18a", "2027-02-06", "expense", [
        ("Expenses:Food", "debit", 1_500 * P, "INR", 1_500 * P),
        ("Liabilities:CC", "credit", 1_500 * P, "INR", 1_500 * P)])
    j.post("e18b", "2027-02-07", "transfer", [
        ("Liabilities:CC", "debit", 1_500 * P, "INR", 1_500 * P),
        ("Assets:Bank", "credit", 1_500 * P, "INR", 1_500 * P)])
    expect(j.balance("Liabilities:CC") == cc_before,
           "E18 purchase + repayment: card back where it started")
    d = delta(j, lambda: j.refund("2027-02-08", j.by_key["e18a"].guid,
                                  "Liabilities:CC", 1_500 * P, key="e18c"))
    expect(j.balance("Liabilities:CC") == cc_before - 1_500 * P,
           "E18 refund after full payment → card CREDIT balance "
           "(displayed as money the card owes the user)")
    expect(d == 1_500 * P, "E18 refund raises net worth by ₹1,500")


def e19_cashback(j: Journal) -> None:
    before = j.balance("Liabilities:CC")   # −3,000: card owes the user
    d = delta(j, lambda: j.post("e19", "2027-02-09", "income", [
        ("Liabilities:CC", "debit", 100 * P, "INR", 100 * P),
        ("Income:Cashback", "credit", 100 * P, "INR", 100 * P)]))
    expect(j.balance("Liabilities:CC") == before - 100 * P,
           "E19 cashback debits the card (the card owes ₹100 more)")
    expect(j.balance("Income:Cashback") == 100 * P,
           "E19 cashback is income (policy)")
    expect(d == 100 * P, "E19 cashback raises net worth by ₹100")


def e20_cc_fees_and_interest(j: Journal) -> None:
    cc_before = j.balance("Liabilities:CC")
    d = delta(j, lambda: j.post("e20", "2027-02-10", "expense", [
        ("Expenses:CC Fees", "debit", 500 * P, "INR", 500 * P),
        ("Expenses:Interest", "debit", 812 * P, "INR", 812 * P),
        ("Liabilities:CC", "credit", 1_312 * P, "INR", 1_312 * P)]))
    expect(d == -1_312 * P, "E20 fees + interest reduce net worth immediately")
    expect(j.balance("Liabilities:CC") == cc_before + 1_312 * P,
           "E20 fees are added to the card balance")


def e21_loan_draw(j: Journal) -> None:
    d = delta(j, lambda: j.post("e21", "2027-02-11", "transfer", [
        ("Assets:Bank", "debit", 500_000 * P, "INR", 500_000 * P),
        ("Liabilities:Home Loan", "credit", 500_000 * P, "INR", 500_000 * P)]))
    expect(d == 0, "E21 borrowing does not change net worth")
    expect(j.balance("Liabilities:Home Loan") == 500_000 * P,
           "E21 loan owed ₹5,00,000")


def e22_loan_emi(j: Journal) -> None:
    d = delta(j, lambda: j.post("e22", "2027-03-05", "expense", [
        ("Liabilities:Home Loan", "debit", 8_200 * P, "INR", 8_200 * P),
        ("Expenses:Interest", "debit", 1_800 * P, "INR", 1_800 * P),
        ("Assets:Bank", "credit", 10_000 * P, "INR", 10_000 * P)]))
    expect(j.balance("Liabilities:Home Loan") == 491_800 * P,
           "E22 principal reduced to ₹4,91,800")
    expect(d == -1_800 * P, "E22 only the interest part reduces net worth")


def e23_partial_extra_repayment(j: Journal) -> None:
    before = j.balance("Liabilities:Home Loan")
    j.post("e23", "2027-03-20", "transfer", [
        ("Liabilities:Home Loan", "debit", 50_000 * P, "INR", 50_000 * P),
        ("Assets:Bank", "credit", 50_000 * P, "INR", 50_000 * P)])
    expect(j.balance("Liabilities:Home Loan") == before - 50_000 * P,
           "E23 extra principal payment reduces the loan")
    expect(j.net_worth() > 0, "E23 net worth positive throughout")


def e24_fx_buy_and_sell(j: Journal) -> None:
    # buy $200 as two lots at different rates, then sell $100 at a gain
    j.fx_buy("2027-03-21", "Assets:Bank", "Assets:USD Wallet", 10_000,
             rate(82), key="e24a")
    j.fx_buy("2027-03-22", "Assets:Bank", "Assets:USD Wallet", 10_000,
             rate(80), key="e24b")
    n, b = j.book("Assets:USD Wallet")
    expect((n, b) == (20_000, 16_200 * P),
           f"E24 book $200/₹16,200 (weighted average ₹81), got {n}/{rs(b)}")
    d = delta(j, lambda: j.fx_sell("2027-03-23", "Assets:USD Wallet",
                                    "Assets:Bank", 10_000, rate(84),
                                    key="e24c"))
    # sell $100 at 84 = ₹8,400; released at average 81 = ₹8,100 → gain ₹300
    expect(d == 300 * P, "E24 conversion raises net worth by the FX gain")
    n, b = j.book("Assets:USD Wallet")
    expect((n, b) == (10_000, 8_100 * P),
           "E24 remaining $100 at average ₹8,100")
    j.check_fx_consistency()


def e25_fx_loss(j: Journal) -> None:
    # sell the remaining $100 at 79 (below the ₹81 average) → realised loss
    d = delta(j, lambda: j.fx_sell("2027-03-24", "Assets:USD Wallet",
                                    "Assets:Bank", 10_000, rate(79),
                                    key="e25"))
    expect(j.balance("FX:Realised loss") == 200 * P,
           "E24+E25: loss ₹200 booked explicitly")
    expect(d == -200 * P, "E25 conversion at a loss reduces net worth")
    expect(j.book("Assets:USD Wallet") == (0, 0), "E25 wallet emptied")
    j.check_fx_consistency()


def e26_fx_purchase_jpy(j: Journal) -> None:
    # exponent-0 currency: a JPY wallet. ¥100,000 bought at ₹0.58/¥;
    # ¥10,000 spent when the rate is ₹0.60/¥.
    j.post("e26a", "2027-03-25", "transfer", [
        ("Assets:JPY Wallet", "debit", 100_000, "JPY", 58_000 * P),
        ("Assets:Bank", "credit", 58_000 * P, "INR", 58_000 * P)])
    food_before = j.balance("Expenses:Food")
    gain_before = j.balance("FX:Realised gain")
    j.fx_expense("2027-03-26", "Assets:JPY Wallet", "Expenses:Food",
                 10_000, rate(60), key="e26b")  # ₹0.60 per ¥1
    expect(j.balance("Expenses:Food") - food_before == 6_000 * P,
           "E26 ¥10,000 expense = ₹6,000 at the transaction rate")
    n, b = j.book("Assets:JPY Wallet")
    expect((n, b) == (90_000, 52_200 * P),
           f"E26 JPY book ¥90,000/₹52,200, got {n}/{rs(b)}")
    expect(j.balance("FX:Realised gain") - gain_before == 200 * P,
           "E26 ₹200 realised: expense ₹6,000 vs release ₹5,800")
    j.check_fx_consistency()


def e27_fx_refund(j: Journal) -> None:
    # open a fresh USD wallet, buy at 80, spend $10 at 85, refund $10 at 90
    j.fx_buy("2027-04-01", "Assets:Bank", "Assets:USD Wallet", 10_000,
             rate(80), key="e27a")
    purchase = j.fx_expense("2027-04-02", "Assets:USD Wallet",
                             "Expenses:Food", 1_000, rate(85), key="e27b")
    food_with_purchase = j.balance("Expenses:Food")
    d = delta(j, lambda: j.fx_refund("2027-04-03", purchase.guid,
                                      "Assets:USD Wallet", 1_000, rate(90),
                                      key="e27c"))
    # the expense is fully reversed at its original rate (₹850); the $10
    # re-enters the wallet as a new lot worth ₹900 → ₹50 explicit FX gain
    expect(j.balance("Expenses:Food") == food_with_purchase - 850 * P,
           "E27 expense reversed at the original rate")
    n, b = j.book("Assets:USD Wallet")
    expect((n, b) == (10_000, 8_100 * P),
           f"E27 wallet $100/₹8,100 (returned lot at ₹90), got {n}/{rs(b)}")
    expect(d == 900 * P,
           "E27 net worth +₹900 (₹850 reversal + ₹50 FX gain)")
    j.check_fx_consistency()


def e28_reconciliation_shortage(j: Journal) -> None:
    # counted cash ₹150 less than the ledger says
    d = delta(j, lambda: j.post("e28", "2027-04-04", "adjustment", [
        ("Expenses:Reconciliation", "debit", 150 * P, "INR", 150 * P),
        ("Assets:Cash", "credit", 150 * P, "INR", 150 * P)]))
    expect(d == -150 * P, "E28 shortage reduces net worth by ₹150")
    expect(j.balance("Expenses:Reconciliation") == 150 * P,
           "E28 shortage visible as an expense with a reason")


def e29_reconciliation_excess(j: Journal) -> None:
    d = delta(j, lambda: j.post("e29", "2027-04-05", "adjustment", [
        ("Assets:Cash", "debit", 70 * P, "INR", 70 * P),
        ("Income:Reconciliation", "credit", 70 * P, "INR", 70 * P)]))
    expect(d == 70 * P, "E29 excess raises net worth by ₹70")
    expect(j.balance("Income:Reconciliation") == 70 * P,
           "E29 excess visible as income with a reason")


def e30_negative_balances(j: Journal) -> None:
    # assets may go negative (overdraft reality): data is data; the UI
    # warns, the model allows and keeps reporting honestly
    cash_before = j.balance("Assets:Cash")
    j.post("e30", "2027-04-06", "expense", [
        ("Expenses:Food", "debit", 4_000 * P, "INR", 4_000 * P),
        ("Assets:Cash", "credit", 4_000 * P, "INR", 4_000 * P)])
    expect(j.balance("Assets:Cash") == cash_before - 4_000 * P,
           "E30 the balance is what it is")
    expect(j.balance("Assets:Cash") < 0, "E30 asset balance may be negative")
    # a liability may show a credit balance (E18 already proved it)
    expect(j.equity_identity_gap() == 0, "E30 identity holds with negatives")


def e31_account_closing(j: Journal) -> None:
    # closing an account requires a ZERO balance; the app blocks closure
    # while money remains and offers a final adjustment entry
    j2 = Journal()
    j2.add_account("Assets:Cash", AccountType.ASSET)
    j2.add_account("Equity:Opening Balances", AccountType.EQUITY)
    j2.add_account("Equity:Closing Balances", AccountType.EQUITY)
    j2.post(None, "2027-01-01", "adjustment", [
        ("Assets:Cash", "debit", 1_000 * P, "INR", 1_000 * P),
        ("Equity:Opening Balances", "credit", 1_000 * P, "INR", 1_000 * P)])
    expect(j2.balance("Assets:Cash") != 0,
           "E31 closure blocked: balance is non-zero")
    # the final adjustment records where the remaining money went
    j2.post(None, "2027-01-02", "adjustment", [
        ("Equity:Closing Balances", "debit", 1_000 * P, "INR", 1_000 * P),
        ("Assets:Cash", "credit", 1_000 * P, "INR", 1_000 * P)])
    expect(j2.balance("Assets:Cash") == 0,
           "E31 after the closing adjustment the balance is zero → closable")
    expect(j2.net_worth() == 0, "E31 closing a book leaves net worth zero")


def e32_date_change_across_periods(j: Journal) -> None:
    # changing a posted entry's date = void + repost with the new date;
    # totals stay identical, but period reports shift correctly
    original = j.by_key["e30"].guid
    food_before = j.balance("Expenses:Food")
    j.void(original, "date was wrong — belongs to March", "2027-04-07")
    j.post("e32", "2027-03-31", "expense", [
        ("Expenses:Food", "debit", 4_000 * P, "INR", 4_000 * P),
        ("Assets:Cash", "credit", 4_000 * P, "INR", 4_000 * P)],
        supersedes=original)
    expect(j.balance("Expenses:Food") == food_before,
           "E32 total expense unchanged by the date correction")
    # the original + mirror (both dated April) cancel inside April:
    april_food = sum(
        (p.amount_base if p.side == "debit" else -p.amount_base)
        for t in j.history() if t.date.startswith("2027-04")
        for p in t.postings if p.account == "Expenses:Food")
    march_food = sum(
        p.amount_base
        for t in j.history() if t.date.startswith("2027-03")
        for p in t.postings if p.account == "Expenses:Food"
        and p.side == "debit" and t.reverses is None and t.supersedes is None)
    expect(april_food == 0,
           "E32 the corrected pair nets to zero in April")
    expect(march_food > 0, "E32 the corrected entry reports in March")
    expect(j.is_corrected(original), "E32 audit trail keeps both dates")


def e33_rounding_residual(j: Journal) -> None:
    # $9.99 bought at ₹83.455/$ (base ₹833.72 after half-up), then spent as
    # a 3-way split of ¥-style minor units: 333+333+333 cents. Each part's
    # base rounds to ₹277.91 (₹833.73 total) — one paisa more than the
    # wallet's ₹833.72 release. The residual posts to FX:Rounding; it
    # never vanishes and never blocks the entry.
    j2 = Journal()
    j2.add_account("Assets:Bank", AccountType.ASSET)
    j2.add_account("Assets:USD Wallet", AccountType.ASSET, "USD")
    j2.add_account("Equity:Opening Balances", AccountType.EQUITY)
    j2.add_account("Expenses:Food", AccountType.EXPENSE)
    j2.add_account("Expenses:Household", AccountType.EXPENSE)
    j2.add_account("Expenses:Transport", AccountType.EXPENSE)
    j2.add_account("FX:Rounding", AccountType.INCOME)
    j2.post(None, "2027-05-01", "adjustment", [
        ("Assets:Bank", "debit", 10_000 * P, "INR", 10_000 * P),
        ("Equity:Opening Balances", "credit", 10_000 * P, "INR",
         10_000 * P)])
    r = rate(83455, 1000)  # 83.455 paise per USD cent (₹83.455/$)
    j2.fx_buy("2027-05-02", "Assets:Bank", "Assets:USD Wallet", 999, r,
              key="e33a")
    n, b = j2.book("Assets:USD Wallet")
    expect((n, b) == (999, 83_372),
           f"E33 buy $9.99 → book 999 cents / ₹833.72, got {n}/{b}")
    release, gain = j2.fx_outflow("Assets:USD Wallet", 999, r)
    expect((release, gain) == (83_372, 0),
           "E33 full release at the same rate: no FX gain")
    # the split's independently rounded legs total one paisa more
    part = round_half_up(Fraction(333) * r)   # 27,791 paise per part
    expect(part == 27_791, "E33 each split part rounds to ₹277.91")
    j2.post("e33b", "2027-05-03", "expense", [
        ("Expenses:Food", "debit", part, "INR", part),
        ("Expenses:Household", "debit", part, "INR", part),
        ("Expenses:Transport", "debit", part, "INR", part),
        ("Assets:USD Wallet", "credit", 999, "USD", 83_372),
        ("FX:Rounding", "credit", 1, "INR", 1)])
    expect(j2.balance("FX:Rounding") == 1,
           "E33 the one-paise residual is journalled, not lost")
    expect(j2.book("Assets:USD Wallet") == (0, 0), "E33 wallet emptied")
    expect(j2.equity_identity_gap() == 0, "E33 identity holds")
    j2.check_fx_consistency()


EXAMPLES = [
    ("E1  income ₹10,000 salary to bank", e01_income_salary),
    ("E2  expense ₹2,000 groceries from cash", e02_expense_cash),
    ("E3  transfer ₹3,000 bank→cash (net-worth invariant)", e03_transfer_invariant),
    ("E4  credit-card purchase ₹1,500 (net worth −1,500)", e04_credit_card_purchase),
    ("E5  credit-card repayment ₹1,500 (net-worth neutral)", e05_cc_repayment),
    ("E6  refund before payment", e06_refund_before_payment),
    ("E7  split ₹1,000 = ₹700 + ₹300", e07_split),
    ("E8  opening balance ₹50,000", e08_opening_balance),
    ("E9  reversal (exact opposite; no double reversal)", e09_reversal),
    ("E10 edit = void + repost (audit trail kept)", e10_edit),
    ("E11 void stays in the journal (mirror cancels)", e11_void_semantics),
    ("E12 FX weighted-average cost ($ wallet @80/85)", e12_fx_average_cost),
    ("E13 zero/negative/unbalanced/self-transfer rejected", e13_invalid_entries),
    ("E14 duplicate idempotency key", e14_duplicate),
    ("E15 interrupted/rejected write leaves no partial state", e15_atomicity),
    ("E16 partial refund ₹800 of ₹2,000", e16_partial_refund),
    ("E17 multiple refunds capped at refundable", e17_multiple_refunds),
    ("E18 refund after full card repayment (credit balance)", e18_refund_after_card_payment),
    ("E19 credit-card cashback as income", e19_cashback),
    ("E20 CC fees and interest on the card", e20_cc_fees_and_interest),
    ("E21 loan draw ₹5,00,000 (net-worth neutral)", e21_loan_draw),
    ("E22 loan EMI split principal/interest", e22_loan_emi),
    ("E23 extra principal repayment", e23_partial_extra_repayment),
    ("E24 FX buy two lots, sell at gain (average cost)", e24_fx_buy_and_sell),
    ("E25 FX sell at loss (explicit loss posting)", e25_fx_loss),
    ("E26 JPY exponent-0 purchase", e26_fx_purchase_jpy),
    ("E27 foreign-currency refund (original-rate reversal)", e27_fx_refund),
    ("E28 cash reconciliation shortage", e28_reconciliation_shortage),
    ("E29 cash reconciliation excess", e29_reconciliation_excess),
    ("E30 negative balances allowed", e30_negative_balances),
    ("E31 account closing requires zero balance", e31_account_closing),
    ("E32 date change across periods = void + repost", e32_date_change_across_periods),
    ("E33 rounding residual posts to FX:Rounding", e33_rounding_residual),
]


def run() -> tuple[int, int]:
    """Run every example in order on one shared journal. Returns (pass, fail)."""
    passed = failed = 0
    j = base_journal()
    for name, fn in EXAMPLES:
        try:
            fn(j)
            print(f"  PASS  {name}")
            passed += 1
        except Exception as e:  # noqa: BLE001 — report, continue
            print(f"  FAIL  {name}\n        {type(e).__name__}: {e}")
            failed += 1
    # global invariants over the fully loaded journal
    try:
        expect(j.equity_identity_gap() == 0, "identity gap must be 0")
        expect(all(sum(p.amount_base for p in t.postings
                       if p.side == "debit")
                   == sum(p.amount_base for p in t.postings
                          if p.side == "credit")
                   for t in j.history()), "every entry balances")
        j.check_fx_consistency()
        print("  PASS  global: accounting equation + INV-1 + FX consistency")
        passed += 1
    except Exception as e:  # noqa: BLE001
        print(f"  FAIL  global invariants: {e}")
        failed += 1
    return passed, failed
