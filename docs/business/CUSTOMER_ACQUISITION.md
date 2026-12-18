# CUSTOMER_ACQUISITION.md

> How the first 1,000 users arrive, and what each channel costs beyond
> money (time, community goodwill). Consistent with `GO_TO_MARKET.md`:
> no paid acquisition without owner approval; hypotheses get measured, not
> assumed.

## 1. Acquisition funnel (direct APK reality)

```mermaid
flowchart LR
    A[Awareness: community post / word of mouth] --> B[Website or beta page]
    B --> C[Download with checksum verification]
    C --> D[Install - sideload friction is real]
    D --> E[Activation: first entry within 24h]
    E --> F[Habit: 10+ entries/week]
    F --> G[Advocacy: shares the craft]
```

- Each step is instrumented where possible without tracking (download
  counts, checksum-page hits) — no user surveillance.
- **Sideload friction (step D)** is the funnel's weak link; the help page
  with exact prompt screenshots is an acquisition asset, not just support
  (SRC-04 informed its content).

## 2. Channel experiments (one at a time, measured)

| Experiment | Cost | Success metric | Next step if it works |
| --- | --- | --- | --- |
| r/IndiaInvestments / r/personalfinanceindia honest launch post | Time | Installs per post; activation rate | Regular value-adding posts (tips, changelogs), not reposts |
| Product Hunt launch | Time | Peak visitors → installs conversion | Leverage badge on website |
| 3–5 finance educators (free Pro year for honest review) | Pro cost ≈ zero | Quality sign-ups per creator | Double down on best-fit creators |
| Design/indie-app communities (the craft story) | Time | Traffic → installs | Keep shipping visible craft updates |

Rules: one experiment at a time; every post honest and product-first;
no engagement pods; no fake urgency.

## 3. The product as acquisition

- **Export artifacts** (a beautiful PDF statement) travel with the brand.
- **The design itself** — screenshots and short clips of the ledger are
  the ad.
- **Trust surfaces** (integrity checks, the guarantees page) convert the
  sceptical meticulous-tracker, our exact segment.

## 4. Retention IS acquisition for this product

A bookkeeping tool's best marketing is a month of daily use: the user's
own ledger becomes switching cost enough that they tell friends. Retention
metrics (`../product/SUCCESS_METRICS.md` § habit quality) precede
acquisition spend in priority.

## 5. What we measure to steer

- Activation rate and D7/D30 by channel (via lightweight, anonymous,
  opt-in-if-any attribution — privacy rules first).
- Community feedback volume and sentiment per channel.
- Referral anecdotes (beta users sharing exports) — counted in support
  conversations.

## 6. Explicitly not now

Paid ads, influencer payments, ASO/Play Store launch, growth hacking
tactics that betray the trust positioning — all deferred until measured
demand justifies a paid push, and only with owner budget approval.
