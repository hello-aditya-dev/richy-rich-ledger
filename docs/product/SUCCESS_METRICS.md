# SUCCESS_METRICS.md

> How Richy Rich will know it is succeeding. Targets marked **hypothesis**
> are starting points to validate, not promises — the directive forbids
> inventing conversion rates, so no un-researched number is stated as fact.
> Metrics instrumentation must respect the privacy principle: no tracking
> without explicit opt-in (`../business/LEGAL_AND_COMPLIANCE.md`), so the
> primary loop is *local* and product-observable, with opt-in anonymised
> aggregates only if the owner approves them.

## Product adoption (from direct-APK distribution)

| Metric | Definition | Initial target (hypothesis) |
| --- | --- | --- |
| Installs | APK downloads (GitHub Releases + website, via checksum page hits) | Growth trend matters more than a number |
| Activation | First entry recorded within 24 h of install | ≥ 60% of installs (validate) |
| Setup completion | At least one account + opening balance entered in first session | ≥ 70% |

## Habit quality (the real signal for a bookkeeping product)

| Metric | Definition | Initial target (hypothesis) |
| --- | --- | --- |
| Entry cadence | Entries per active user per week | ≥ 10 for retained users |
| D7 retention | App opened ≥ once on day 7 (local proxy where possible) | ≥ 40% |
| D30 retention | Active in week 4 | ≥ 25% |
| Ledger trust | Share of users who never void corrections vs. use them properly | Qualitative via feedback |

## Quality gates (non-negotiable)

| Metric | Target |
| --- | --- |
| Crash-free sessions | ≥ 99.5% (opt-in crash reporting only) |
| Accounting test suite | 100% pass on every release — no exceptions |
| Backup/restore round-trip | Verified on every release build |
| Time-to-entry (measured, task test) | ≤ 10 s / ≤ 3 taps |

## Commercial (after Pro launch — Phase 11+)

| Metric | Definition | Initial target (hypothesis) |
| --- | --- | --- |
| Free → Pro conversion | Of monthly-active users, share subscribed | Validate with real data before setting targets |
| First paying customers | Absolute count | The initial objective per the directive: real users and first paying customers |
| Refund rate | Refunds / purchases | Monitor; keep pricing honest |
| Churn | Subscription cancellations | Monitor |

Revenue scenarios with explicit assumptions are modelled in
`../business/MONETISATION.md`; no growth numbers are invented here.

## How metrics are collected without betraying privacy

1. **Local-first:** metrics a user can see about themselves (entry streaks,
   backup health) live on-device only.
2. **Opt-in only:** crash reporting and anonymised aggregate telemetry are
   off by default and ask clearly.
3. **Countable without tracking:** downloads (GitHub Releases page),
   checksum page hits, purchases (payment processor), support volume.

## Review cadence

- Weekly during beta (Phases 10–11); monthly after launch.
- Metrics reviews feed `../business/CUSTOMER_ACQUISITION.md` experiments
  and update the hypotheses in this file.
