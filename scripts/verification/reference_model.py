#!/usr/bin/env python3
"""Independent double-entry reference model — Richy Rich accounting
specification (Phase 0.1 critical audit).

This module is deliberately independent of the prose in
``docs/architecture/ACCOUNTING_ENGINE.md``: the worked examples are asserted
against the arithmetic THIS module computes from first principles. It is
specification tooling, not application code (D-002), and ships in the
planning repository so the accounting model is reproducibly verifiable:

    python3 scripts/verification/run_all.py

Design rules encoded here (the "model v2" semantics):

1. Append-only journal. A committed posting is never mutated or deleted.
   Corrections are new linked entries (reversal / repost).
2. Balances are the sum of ALL postings in the journal — no status filter.
   Voids and corrections remain in the journal; their reversal entries
   offset them. "Voided" is a derived display state, never a balance filter.
3. Draft/pending entries carry NO postings; postings exist only for
   journal-committed entries.
4. Every journal entry balances in base-currency minor units (INV-1).
5. Foreign-currency asset accounts are carried at weighted-average cost:
   out-flows release base value at the account's average rate at that
   moment; the difference against the transaction-date rate is a realised
   FX gain/loss posted explicitly. In-flows enter at the transaction rate.
6. Refunds are partial reversals: the original expense account is credited
   at the ORIGINAL posting's base amount; the destination account receives
   the refund at the refund-date rate; any difference is an explicit FX
   gain/loss posting.
7. All arithmetic uses integers and exact rational rates (fractions) — no
   binary floating point anywhere.

Money is integer minor units (paise). Dates are local calendar strings
('YYYY-MM-DD'). Rates are exact rationals.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from enum import Enum
from fractions import Fraction


# ---------------------------------------------------------------------------
# Errors (typed, mirroring the domain-layer contract)
# ---------------------------------------------------------------------------

class ModelError(Exception):
    """Base class for all model rejections (never swallowed)."""


class ValidationFailure(ModelError):
    """Zero/negative amounts, unknown accounts, unbalanced entries, ..."""


class DuplicateKey(ModelError):
    """An idempotency key was reused with a different payload."""


class LinkError(ModelError):
    """A link target (reversal/refund) is invalid."""


class AlreadyReversed(LinkError):
    """A reversal already exists for this entry (no double reversal)."""


class RefundExceeded(ValidationFailure):
    """Cumulative refunds would exceed the refundable amount."""


# ---------------------------------------------------------------------------
# Accounts and postings
# ---------------------------------------------------------------------------

class AccountType(str, Enum):
    ASSET = "asset"
    LIABILITY = "liability"
    INCOME = "income"
    EXPENSE = "expense"
    EQUITY = "equity"


DEBIT_NORMAL = {AccountType.ASSET, AccountType.EXPENSE}
CREDIT_NORMAL = {AccountType.LIABILITY, AccountType.INCOME, AccountType.EQUITY}


@dataclass(frozen=True)
class Account:
    name: str
    type: AccountType
    currency: str = "INR"


@dataclass(frozen=True)
class Posting:
    txn: str          # txn guid
    account: str
    side: str         # 'debit' | 'credit'
    amount_native: int  # minor units, > 0, in `currency`
    currency: str
    amount_base: int   # minor units in base currency (INR), > 0


@dataclass
class Txn:
    guid: str
    date: str                 # local calendar date 'YYYY-MM-DD'
    txn_type: str             # income|expense|transfer|adjustment|refund|reversal
    idempotency_key: str | None
    status: str = "posted"    # draft|pending|posted — only 'posted' has postings
    reverses: str | None = None    # void/reversal link
    refunds: str | None = None     # refund link
    supersedes: str | None = None  # correction chain link
    void_reason: str | None = None # present on reversal entries
    seq: int = 0              # insertion order (tiebreak for same-date)
    note: str | None = None
    postings: list[Posting] = field(default_factory=list)


def round_half_up(x: Fraction) -> int:
    """Exact half-up rounding of a rational to an integer."""
    return (x.numerator * 2 + x.denominator) // (x.denominator * 2)


def rate(num: int, den: int = 1) -> Fraction:
    """An exchange rate as an exact rational (den >= 1)."""
    if den <= 0 or num < 0:
        raise ValidationFailure("rates must be non-negative with positive denominators")
    return Fraction(num, den)


# ---------------------------------------------------------------------------
# The journal
# ---------------------------------------------------------------------------

class Journal:
    """An append-only double-entry journal with derived balances."""

    def __init__(self, base_currency: str = "INR"):
        self.base_currency = base_currency
        self.accounts: dict[str, Account] = {}
        self.txns: list[Txn] = []
        self.by_guid: dict[str, Txn] = {}
        self.by_key: dict[str, Txn] = {}
        self.reversal_of: dict[str, str] = {}   # original guid -> reversal guid
        self.events: list[dict] = []
        self._seq = 0

    # -- account management -------------------------------------------------

    def add_account(self, name: str, acct_type: AccountType,
                    currency: str = "INR") -> Account:
        if name in self.accounts:
            raise ValidationFailure(f"duplicate account: {name}")
        acct = Account(name, acct_type, currency)
        self.accounts[name] = acct
        return acct

    def require(self, name: str) -> Account:
        if name not in self.accounts:
            raise ValidationFailure(f"unknown account: {name}")
        return self.accounts[name]

    # -- balance queries (pure, derived) -------------------------------------

    def balance(self, account: str, as_of: str | None = None) -> int:
        """Displayed balance in BASE minor units, derived from postings."""
        self.require(account)
        dr = cr = 0
        for t in self.txns:
            if as_of is not None and t.date > as_of:
                continue
            for p in t.postings:
                if p.account == account:
                    if p.side == "debit":
                        dr += p.amount_base
                    else:
                        cr += p.amount_base
        if self.accounts[account].type in DEBIT_NORMAL:
            return dr - cr
        return cr - dr

    def native_balance(self, account: str) -> int:
        """Balance in the account's own currency (native minor units)."""
        acct = self.require(account)
        dr = cr = 0
        for t in self.txns:
            for p in t.postings:
                if p.account == account:
                    if p.side == "debit":
                        dr += p.amount_native
                    else:
                        cr += p.amount_native
        if acct.type in DEBIT_NORMAL:
            return dr - cr
        return cr - dr

    def net_worth(self, as_of: str | None = None) -> int:
        """Σ assets − Σ liabilities at book value, in base minor units."""
        total = 0
        for name, acct in self.accounts.items():
            if acct.type == AccountType.ASSET:
                total += self.balance(name, as_of)
            elif acct.type == AccountType.LIABILITY:
                total -= self.balance(name, as_of)
        return total

    def equity_identity_gap(self) -> int:
        """A − L − (Q + I − E) must be 0 for the whole journal at any time."""
        a = l = q = i = e = 0
        for name, acct in self.accounts.items():
            b = self.balance(name)
            if acct.type == AccountType.ASSET:
                a += b
            elif acct.type == AccountType.LIABILITY:
                l += b
            elif acct.type == AccountType.EQUITY:
                q += b
            elif acct.type == AccountType.INCOME:
                i += b
            elif acct.type == AccountType.EXPENSE:
                e += b
        return (a - l) - (q + i - e)

    def touches_income_or_expense(self, guid: str) -> bool:
        for p in self.by_guid[guid].postings:
            if self.accounts[p.account].type in (AccountType.INCOME,
                                                 AccountType.EXPENSE):
                return True
        return False

    # -- FX carrying (weighted average cost) ----------------------------------

    def book(self, account: str) -> tuple[int, int]:
        """(native, base) book value of an FX asset account by replay.

        The independent replay: inflows add native and base as posted;
        out-flows must have posted a base amount equal to the average-cost
        release (checked by check_fx_consistency()).
        """
        self.require(account)
        native = base = 0
        for t in self.txns:
            for p in t.postings:
                if p.account != account:
                    continue
                sign = 1 if p.side == "debit" else -1
                native += sign * p.amount_native
                base += sign * p.amount_base
        return native, base

    def check_fx_consistency(self) -> None:
        """Assert every FX-account out-flow released base at average cost."""
        for name, acct in self.accounts.items():
            if acct.currency == self.base_currency:
                continue
            if acct.type != AccountType.ASSET:
                continue
            native = base = 0
            for t in self.txns:
                for p in t.postings:
                    if p.account != name:
                        continue
                    if p.side == "debit":
                        native += p.amount_native
                        base += p.amount_base
                    else:
                        if native <= 0:
                            # out-flow with no book: not allowed for FX books
                            raise ModelError(
                                f"{name}: out-flow with non-positive book")
                        release = round_half_up(
                            Fraction(p.amount_native * base, native))
                        if release != p.amount_base:
                            raise ModelError(
                                f"{name}: out-flow base {p.amount_base} != "
                                f"average-cost release {release}")
                        native -= p.amount_native
                        base -= p.amount_base
                    if native < 0:
                        raise ModelError(f"{name}: native balance negative "
                                         "during replay")

    # -- posting (validation gate + atomic commit) -----------------------------

    def post(self, idempotency_key: str | None, date: str, txn_type: str,
             lines: list[tuple], *, reverses: str | None = None,
             refunds: str | None = None, supersedes: str | None = None,
             void_reason: str | None = None, note: str | None = None,
             guid: str | None = None, expect_duplicate_ok: bool = True
             ) -> Txn:
        """Post an entry. `lines` are (account, side, native, currency, base).

        Validation happens fully BEFORE any mutation: a rejection leaves the
        journal structurally identical (E13/E15 semantics).
        """
        # Idempotency (E14): same key + same payload -> same result;
        # same key + different payload -> rejection.
        payload = json.dumps([date, txn_type,
                              [list(x) for x in lines]], sort_keys=True)
        if idempotency_key is not None and idempotency_key in self.by_key:
            existing = self.by_key[idempotency_key]
            if existing._payload == payload:
                return existing
            raise DuplicateKey(f"idempotency key reused with new payload: "
                               f"{idempotency_key}")

        # -- validation gate (E13) -------------------------------------------
        if not lines:
            raise ValidationFailure("empty entry")
        accounts_in: dict[str, int] = {}
        for account, side, native, currency, base in lines:
            acct = self.require(account)
            if side not in ("debit", "credit"):
                raise ValidationFailure(f"bad side: {side}")
            if native <= 0 or base <= 0:
                raise ValidationFailure("zero or negative amount rejected")
            if currency != acct.currency and currency != self.base_currency:
                raise ValidationFailure(
                    f"posting currency {currency} is neither the account's "
                    f"({acct.currency}) nor the base ({self.base_currency})")
            accounts_in[account] = accounts_in.get(account, 0) + 1
        dr = sum(base for _, s, _, _, base in lines if s == "debit")
        cr = sum(base for _, s, _, _, base in lines if s == "credit")
        if dr != cr:
            raise ValidationFailure(f"unbalanced: debit {dr} != credit {cr}")
        if txn_type == "transfer":
            if len(accounts_in) < 2:
                raise ValidationFailure("transfer to the same account rejected")
            for a in accounts_in:
                acct_type = self.accounts[a].type
                # Money moves between money-place accounts (assets and
                # liabilities: bank, cash, wallets, cards, loans). The only
                # non-money accounts allowed on a transfer are the reserved
                # FX realisation accounts (FX:*), which absorb basis
                # differences on cross-currency conversions.
                if (acct_type not in (AccountType.ASSET, AccountType.LIABILITY)
                        and not a.startswith("FX:")):
                    raise ValidationFailure(
                        "transfer must only touch asset/liability accounts "
                        "(plus FX realisation accounts)")

        # -- link validation ---------------------------------------------------
        if reverses is not None:
            target = self.by_guid.get(reverses)
            if target is None or target.status != "posted":
                raise LinkError("reversal target must be a posted entry")
            if reverses in self.reversal_of:
                raise AlreadyReversed(
                    "an entry can be reversed exactly once (no double void)")
        if refunds is not None:
            target = self.by_guid.get(refunds)
            if target is None or target.status != "posted":
                raise LinkError("refund target must be a posted entry")
            if target.txn_type == "refund":
                raise LinkError("a refund may not itself be refunded here")
            if target.txn_type == "reversal":
                raise LinkError("cannot refund a reversal entry")
        if supersedes is not None and supersedes not in self.by_guid:
            raise LinkError("supersedes target must exist")

        # -- refund cap (cumulative, native units) -----------------------------
        if refunds is not None:
            original = self.by_guid[refunds]
            self._check_refund_cap(original, lines)

        # -- atomic commit ------------------------------------------------------
        self._seq += 1
        txn = Txn(guid=guid or f"t{self._seq:06d}",
                  date=date, txn_type=txn_type, idempotency_key=idempotency_key,
                  status="posted", reverses=reverses, refunds=refunds,
                  supersedes=supersedes, void_reason=void_reason,
                  seq=self._seq, note=note)
        txn._payload = payload  # type: ignore[attr-defined]
        txn.postings = [
            Posting(txn=txn.guid, account=a, side=s, amount_native=n,
                    currency=c, amount_base=b)
            for a, s, n, c, b in lines
        ]
        self.txns.append(txn)
        self.by_guid[txn.guid] = txn
        if idempotency_key is not None:
            self.by_key[idempotency_key] = txn
        if reverses is not None:
            self.reversal_of[reverses] = txn.guid
        self.events.append({"event": "posted", "txn": txn.guid,
                            "type": txn_type, "date": date})
        return txn

    # -- refund cap ----------------------------------------------------------

    def refunded_base(self, original_guid: str, account: str) -> int:
        """Total base already refunded against one original, per account."""
        total = 0
        for t in self.txns:
            if t.refunds == original_guid:
                for p in t.postings:
                    if p.account == account and p.side == "credit":
                        total += p.amount_base
        return total

    def _check_refund_cap(self, original: Txn,
                          lines: list[tuple]) -> None:
        """Refund credits may never exceed the original's base amounts."""
        for account, side, _native, _cur, base in lines:
            if side != "credit":
                continue
            if self.accounts[account].type not in (AccountType.EXPENSE,
                                                   AccountType.INCOME):
                continue
            already = self.refunded_base(original.guid, account)
            original_base = sum(p.amount_base for p in original.postings
                                if p.account == account)
            if original_base == 0:
                raise RefundExceeded(
                    f"refund credits {account}, which the original did not touch")
            if already + base > original_base:
                raise RefundExceeded(
                    f"refund would exceed refundable amount on {account}: "
                    f"{already + base} > {original_base}")

    # -- corrections ------------------------------------------------------------

    def void(self, original_guid: str, reason: str, date: str) -> Txn:
        """Append the mirror (counter) entry; the original stays in the journal."""
        target = self.by_guid.get(original_guid)
        if target is None:
            raise LinkError("void target not found")
        if target.txn_type == "reversal":
            raise LinkError("cannot void a reversal entry")
        lines = [(p.account,
                  "credit" if p.side == "debit" else "debit",
                  p.amount_native, p.currency, p.amount_base)
                 for p in target.postings]
        return self.post(idempotency_key=f"void:{original_guid}",
                         date=date, txn_type="reversal", lines=lines,
                         reverses=original_guid, void_reason=reason)

    def correct(self, original_guid: str, new_lines: list[tuple],
                date: str, reason: str = "correction") -> tuple[Txn, Txn]:
        """Edit = void (mirror) + repost; both linked, audit trail intact."""
        original = self.by_guid[original_guid]
        reversal = self.void(original_guid, reason, date)
        repost = self.post(
            idempotency_key=f"edit:{original_guid}:{date}",
            date=original.date,  # corrected entry keeps the original date
            txn_type=original.txn_type, lines=new_lines,
            supersedes=original_guid)
        return reversal, repost

    # -- FX entry helpers ---------------------------------------------------

    def fx_outflow(self, account: str, native_out: int,
                   txn_rate: Fraction) -> tuple[int, int]:
        """(base_release, fx_gain) for taking `native_out` out of an FX
        asset account, where the value consumed is native_out × txn_rate.

        base_release follows weighted-average cost; the difference is a
        realised FX gain (>0) or loss (<0), both in base minor units.
        """
        n, b = self.book(account)
        if n <= 0 or native_out > n:
            raise ValidationFailure("insufficient FX book for out-flow")
        release = round_half_up(Fraction(native_out * b, n))
        value = round_half_up(Fraction(native_out) * txn_rate)
        return release, value - release

    def fx_expense(self, date: str, wallet: str, expense: str, native: int,
                   txn_rate: Fraction, key: str | None = None) -> Txn:
        """Foreign-currency purchase: expense at transaction rate; wallet
        releases at average cost; explicit realised FX gain/loss."""
        release, gain = self.fx_outflow(wallet, native, txn_rate)
        value = round_half_up(Fraction(native) * txn_rate)
        lines = [(expense, "debit", value, self.base_currency, value),
                 (wallet, "credit", native,
                  self.accounts[wallet].currency, release)]
        if gain > 0:
            lines.append(("FX:Realised gain", "credit", gain,
                          self.base_currency, gain))
        elif gain < 0:
            lines.append(("FX:Realised loss", "debit", -gain,
                          self.base_currency, -gain))
        return self.post(key, date, "expense", lines)

    def fx_sell(self, date: str, wallet: str, destination: str, native: int,
                txn_rate: Fraction, key: str | None = None) -> Txn:
        """Convert FX back into base at `txn_rate` (cross-currency transfer)."""
        release, gain = self.fx_outflow(wallet, native, txn_rate)
        proceeds = round_half_up(Fraction(native) * txn_rate)
        lines = [(destination, "debit", proceeds, self.base_currency, proceeds),
                 (wallet, "credit", native,
                  self.accounts[wallet].currency, release)]
        if gain > 0:
            lines.append(("FX:Realised gain", "credit", gain,
                          self.base_currency, gain))
        elif gain < 0:
            lines.append(("FX:Realised loss", "debit", -gain,
                          self.base_currency, -gain))
        return self.post(key, date, "transfer", lines)

    def fx_buy(self, date: str, source: str, wallet: str, native: int,
               txn_rate: Fraction, key: str | None = None) -> Txn:
        """Buy foreign currency from a base-currency account at txn_rate."""
        base_amount = round_half_up(Fraction(native) * txn_rate)
        lines = [(wallet, "debit", native,
                  self.accounts[wallet].currency, base_amount),
                 (source, "credit", base_amount, self.base_currency,
                  base_amount)]
        return self.post(key, date, "transfer", lines)

    def fx_refund(self, date: str, original_guid: str, wallet: str,
                  native: int, refund_rate: Fraction,
                  key: str | None = None) -> Txn:
        """Foreign-currency refund.

        The refund reverses a FRACTION of the original, measured in the
        original's out-flow from `wallet` (wallet currency minor units).
        The original's category accounts are credited at their ORIGINAL
        base amounts pro-rata; the wallet re-enters the returned money at
        the refund-date rate; the difference is an explicit FX gain/loss.
        """
        original = self.by_guid[original_guid]
        if original.txn_type not in ("expense", "income"):
            raise LinkError("FX refund target must be an expense/income entry")
        out_native = sum(p.amount_native for p in original.postings
                         if p.account == wallet and p.side == "credit")
        if out_native <= 0:
            raise LinkError(f"original did not pay from {wallet}")
        if native > out_native:
            raise RefundExceeded("refund exceeds original out-flow")
        fraction = Fraction(native, out_native)
        credits: dict[str, int] = {}
        for p in original.postings:
            if self.accounts[p.account].type not in (AccountType.EXPENSE,
                                                     AccountType.INCOME):
                continue
            amt = round_half_up(p.amount_base * fraction)
            credits[p.account] = credits.get(p.account, 0) + amt
        wallet_base = round_half_up(Fraction(native) * refund_rate)
        lines = [(wallet, "debit", native,
                  self.accounts[wallet].currency, wallet_base)]
        for account, amt in credits.items():
            lines.append((account, "credit", amt, self.base_currency, amt))
        diff = wallet_base - sum(credits.values())
        if diff > 0:
            lines.append(("FX:Realised gain", "credit", diff,
                          self.base_currency, diff))
        elif diff < 0:
            lines.append(("FX:Realised loss", "debit", -diff,
                          self.base_currency, -diff))
        return self.post(key, date, "refund", lines, refunds=original_guid)

    # -- refunds (same currency) ---------------------------------------------

    def refund(self, date: str, original_guid: str, destination: str,
               amount: int, key: str | None = None) -> Txn:
        """Same-currency refund: credits the original's category accounts at
        their original base amounts, debits the destination."""
        original = self.by_guid[original_guid]
        if original.txn_type not in ("expense", "income"):
            raise LinkError("refund target must be an expense/income entry")
        total = sum(p.amount_native for p in original.postings
                    if self.accounts[p.account].type in (AccountType.EXPENSE,
                                                         AccountType.INCOME))
        if amount > total:
            raise RefundExceeded("refund exceeds original amount")
        # pro-rata native allocation and exact original-rate base allocation
        alloc: dict[str, int] = {}
        alloc_base: dict[str, int] = {}
        for p in original.postings:
            if self.accounts[p.account].type not in (AccountType.EXPENSE,
                                                     AccountType.INCOME):
                continue
            share = round_half_up(Fraction(amount * p.amount_native, total))
            alloc[p.account] = alloc.get(p.account, 0) + share
            alloc_base[p.account] = alloc_base.get(p.account, 0) + round_half_up(
                Fraction(p.amount_base * amount, total))
        lines = [(destination, "debit", amount,
                  self.accounts[destination].currency, amount)]
        for account, native_share in alloc.items():
            lines.append((account, "credit", native_share,
                          self.accounts[account].currency,
                          alloc_base[account]))
        return self.post(key, date, "refund", lines, refunds=original_guid)

    # -- derived display states ----------------------------------------------

    def is_voided(self, guid: str) -> bool:
        """Display state: an entry with an active reversal reads as voided."""
        return guid in self.reversal_of

    def is_corrected(self, guid: str) -> bool:
        return any(t.supersedes == guid for t in self.txns)

    def history(self) -> list[Txn]:
        return list(self.txns)

    # -- backup round-trip ------------------------------------------------------

    def export(self) -> dict:
        return {
            "base_currency": self.base_currency,
            "accounts": [{"name": a.name, "type": a.type.value,
                          "currency": a.currency}
                         for a in self.accounts.values()],
            "txns": [{
                "guid": t.guid, "date": t.date, "txn_type": t.txn_type,
                "status": t.status, "reverses": t.reverses,
                "refunds": t.refunds, "supersedes": t.supersedes,
                "void_reason": t.void_reason, "seq": t.seq,
                "postings": [{"account": p.account, "side": p.side,
                              "amount_native": p.amount_native,
                              "currency": p.currency,
                              "amount_base": p.amount_base}
                             for p in t.postings],
            } for t in self.txns],
        }

    @classmethod
    def import_(cls, data: dict) -> "Journal":
        j = cls(base_currency=data["base_currency"])
        for a in data["accounts"]:
            j.add_account(a["name"], AccountType(a["type"]), a["currency"])
        for td in data["txns"]:
            t = Txn(guid=td["guid"], date=td["date"],
                    txn_type=td["txn_type"], idempotency_key=None,
                    status=td["status"], reverses=td["reverses"],
                    refunds=td["refunds"], supersedes=td["supersedes"],
                    void_reason=td["void_reason"], seq=td["seq"])
            t.postings = [Posting(txn=td["guid"], account=p["account"],
                                  side=p["side"],
                                  amount_native=p["amount_native"],
                                  currency=p["currency"],
                                  amount_base=p["amount_base"])
                          for p in td["postings"]]
            j.txns.append(t)
            j.by_guid[t.guid] = t
            if t.reverses:
                j.reversal_of[t.reverses] = t.guid
        j.txns.sort(key=lambda t: t.seq)
        j._seq = max((t.seq for t in j.txns), default=0)
        return j


# ---------------------------------------------------------------------------
# Recurring materialisation (run-book semantics, schema parity)
# ---------------------------------------------------------------------------

class RecurringBook:
    """Idempotent materialisation of recurring rules.

    Mirrors the recurring_instance table: UNIQUE(rule_id, scheduled_date)
    makes a retried or interrupted materialisation impossible to double-post.
    """

    def __init__(self):
        self.instances: dict[tuple[str, str], dict] = {}

    def materialise(self, rule_id: str, scheduled_date: str,
                    payload: dict) -> dict:
        key = (rule_id, scheduled_date)
        if key in self.instances:
            return self.instances[key]     # idempotent: existing instance
        instance = {"rule_id": rule_id, "date": scheduled_date,
                    "state": "pending", "payload": payload, "txn": None}
        self.instances[key] = instance
        return instance

    def confirm(self, rule_id: str, scheduled_date: str,
                journal: Journal) -> Txn:
        instance = self.instances[(rule_id, scheduled_date)]
        if instance["state"] == "confirmed":
            return journal.by_guid[instance["txn"]]  # idempotent
        p = instance["payload"]
        txn = journal.post(p["key"], scheduled_date, p["type"], p["lines"])
        instance["state"] = "confirmed"
        instance["txn"] = txn.guid
        return txn

    def skip(self, rule_id: str, scheduled_date: str) -> dict:
        instance = self.instances[(rule_id, scheduled_date)]
        if instance["state"] == "confirmed":
            raise ModelError("cannot skip an already-confirmed instance")
        instance["state"] = "skipped"
        return instance


def month_end_clamp(day_of_month: int, year: int, month: int) -> str:
    """Materialisation date for a monthly rule: 31st clamps to month length."""
    import calendar
    last = calendar.monthrange(year, month)[1]
    return f"{year:04d}-{month:02d}-{min(day_of_month, last):02d}"
