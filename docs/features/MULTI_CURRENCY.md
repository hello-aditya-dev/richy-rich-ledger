# MULTI_CURRENCY.md

> Feature specification: multi-currency support. Priority P1 basic (Free) ·
> P2 advanced (Pro). Personas: Fatima (foreign clients), Mihir (RSUs).

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Money that isn't INR either gets shoehorned into rupees (lying) or tracked in a separate app (fragmenting) |
| Value proposition | Native amounts stored truthfully; base-currency reporting when wanted |
| Complexity | High |
| Risks | Rounding residuals; rate staleness; reporting confusion |
| Dependencies | Currency metadata, per-entry rate storage, net-worth conversion policy |
| Testing | Worked example 12; exponent variance (JPY=0, BHD=3); residual accounting |

## Principles (from the accounting engine)

1. **Original amounts are the truth.** An entry made in USD stores its USD
   minor units; conversion to the base currency is a stored, per-entry
   attribute (rate + base equivalent), never an overwrite.
2. **Minor-unit exponents are per currency** (ISO 4217: INR=2, JPY=0,
   BHD/KWD=3); arithmetic never mixes exponents across currencies.
3. **Carrying policy: weighted-average cost.** Foreign-currency accounts
   carry (native balance, base book value); out-flows release base at the
   account's average rate at that moment, with the basis difference booked
   immediately to `FX:Realised gain`/`FX:Realised loss`. Net worth converts
   FX accounts **at book value** — never an unjournalled market figure
   (worked examples 12, 24, 25; `../architecture/ACCOUNTING_ENGINE.md`
   § 9).
4. **Conversion residuals** (rounding differences between an entry's
   independently rounded legs) post to `FX:Rounding` — money never appears
   or disappears (worked example 33).

## Free (P1) vs Pro (P2)

- **Free:** accounts in any currency; entries in original currency; manual
  rate entry at transaction time; base-currency dashboard conversion at
  book value with the market view disclosed.
- **Pro:** historical rate register, realised/unrealised FX reporting,
  automatic rate lookup (P3 — must degrade gracefully offline).

## UI/UX requirements

- Currency selection at account level; the entry keypad shows the active
  currency's symbol and exponent behaviour (0/2/3 decimals).
- Reports state their conversion basis plainly ("net worth at book value
  (average cost); market view disclosed separately").

## Acceptance criteria

1. A JPY account (0 decimals) never renders or stores paise-like fractions.
2. Cross-currency transfers produce balanced journals including explicit
   FX gain/loss postings at average cost (worked examples 24, 25).
3. Net worth equals the sum of converted account balances at **book
   value** — verified by property test; the market view is derived and
   clearly labelled, never journalled (harness P06/P12).
