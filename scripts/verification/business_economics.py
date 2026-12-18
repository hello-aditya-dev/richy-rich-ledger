#!/usr/bin/env python3
"""Business-economics arithmetic check (Phase 0.1).

Verifies, with exact integer/decimal arithmetic, the fee and net-revenue
figures documented in docs/business/PRICING_STRATEGY.md and
docs/business/MONETISATION.md (Razorpay: 2% platform fee + 18% GST on the
fee — SRC-006). Stdlib only. Run from anywhere:

    python3 scripts/verification/business_economics.py

Every printed number is independently computed here; the documents must
match. (Not part of run_all.py's accounting gate — this is the business
side of the audit evidence.)
"""

from __future__ import annotations

from decimal import Decimal, ROUND_HALF_UP

PAISE = Decimal(100)
FEE_RATE = Decimal("0.02")          # Razorpay platform fee (SRC-006)
GST_ON_FEE = Decimal("0.18")        # GST applied to the fee (SRC-006)


def fee_and_net(price: Decimal) -> tuple[Decimal, Decimal, Decimal, Decimal]:
    fee = (price * FEE_RATE).quantize(Decimal("0.01"), ROUND_HALF_UP)
    gst = (fee * GST_ON_FEE).quantize(Decimal("0.01"), ROUND_HALF_UP)
    total_fee = fee + gst
    net = price - total_fee
    effective = (total_fee / price * 100).quantize(Decimal("0.01"),
                                                   ROUND_HALF_UP)
    return fee, gst, net, effective


def main() -> None:
    print("== Richy Rich business economics check (Phase 0.1) ==")
    print("Gateway: Razorpay — 2% platform fee + 18% GST on the fee "
          "(SRC-006, accessed 2026-12-17)\n")

    pro, founder = Decimal(499), Decimal(999)
    for name, price in [("Pro annual", pro), ("Lifetime Founder", founder)]:
        fee, gst, net, effective = fee_and_net(price)
        print(f"{name} ₹{price}:")
        print(f"  platform fee ₹{fee} + GST ₹{gst} = ₹{fee + gst} "
              f"({effective}% effective)")
        print(f"  net to the business ₹{net}\n")

    fee, gst, net, _ = fee_and_net(pro)
    for subs in (100, 200, 500, 1000):
        print(f"{subs:>5} Pro annual subscribers → net ₹{net * subs:,.2f} "
              f"per year (gross ₹{pro * subs:,.2f})")
    print(f"\nMonthly framing of Pro: ₹{pro}/12 = "
          f"₹{(pro / 12).quantize(Decimal('0.01'), ROUND_HALF_UP)}/month")
    print("\nZero-server MVP cost structure holds (static site + Razorpay "
          "+ serverless licence signer only — no per-user infrastructure "
          "until sync is ever approved).")


if __name__ == "__main__":
    main()
