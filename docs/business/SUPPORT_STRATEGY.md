# SUPPORT_STRATEGY.md

> Support for a solo-built premium product must scale through docs, design
> and community, not headcount. Quality of support is part of the premium
> promise.

## 1. Channels (in order of preference)

| Channel | Use | Response target |
| --- | --- | --- |
| GitHub issues (public repo) | Bugs, feature requests, roadmap discussion | < 48 h first response |
| Email (support address, created at Phase 11) | Private matters (billing, data problems) | < 24 h first response |
| Help centre (website pages) | Install, sideload, backup, security how-tos | Always available (self-serve) |
| Community (issue discussions) | Tips, workflows, user-to-user | Monitored, not staffed |

## 2. The help centre (seeded at launch, grown weekly)

- **Install & sideload guide** (with exact Android prompt screenshots —
  `../engineering/APK_DISTRIBUTION.md` § 3).
- **Backup & restore** (passphrase honesty article — no key escrow).
- **The guarantees** (free core, export forever, no bank credentials).
- **Cash reconciliation how-to** (journey J3 as a friendly guide).
- **Update guide** (what happens to data during updates).
- **FAQ** grown from real support volume (the top questions get articles,
  articles get links in-app).

## 3. Triage rules

1. **Accounting correctness = severity-critical:** stop feature work
   (`../engineering/TROUBLESHOOTING.md` escalation rule).
2. Data-loss reports: highest priority, owner-looped immediately.
3. Billing/refunds: fast, boring, pro-rated (policy in
   `MONETISATION.md` § 3); refunds are trust investments, not losses to
   fight.
4. Everything else: labelled (`product`/`design`/`architecture`…), batched
   into the roadmap.

## 4. Tone

Support is part of the product's calm confidence: plain language, honest
limits ("no, we can't recover your passphrase, and here's why that keeps
your data safe"), no over-promising, no corporate filler. British-English
consistency with the product voice.

## 5. Privacy of support interactions

- Users may be asked for diagnostics exports (local, user-initiated
  share) — never for their data files, never for passphrases, never
  banking details.
- Support emails are treated as personal data under DPDP principles
  (`LEGAL_AND_COMPLIANCE.md`).

## 6. Scaling rule

When the same answer is written twice, it becomes a help article; when an
article is opened often, its surface moves into the app (empty states,
tooltips). The support system feeds the design system.
