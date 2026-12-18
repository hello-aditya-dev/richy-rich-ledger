# LAUNCH_PLAN.md

> The phased path from private alpha to general availability. Every phase
> has entry criteria, exit criteria and a kill/iterate decision. No
> purchases or paid services start before the owner approves them
> (planning-phase rule).

## Phase L0 — Private alpha (pre-launch)

- **Who:** 5–10 hand-picked users from the target segments (the personas'
  real-world counterparts).
- **What:** MVP build via GitHub Releases, private link.
- **Goal:** prove the everyday loop (entry speed, onboarding completion)
  and the accounting trust (integrity surfaces) with real books.
- **Exit criteria:** every alpha user recorded ≥ 20 entries; zero
  correctness bugs open; task-test entry time met.
- **Iterate or kill:** if alpha users do not return daily, fix the loop
  before anything else — no public launch on an unloved core.

## Phase L1 — Public beta (GitHub Releases, free)

- **What:** open beta page (repo Release notes + a simple landing README
  with install instructions, sideload guidance and checksums —
  `../engineering/APK_DISTRIBUTION.md`).
- **Announce:** community channels per `GO_TO_MARKET.md` § 2.
- **Measure:** activation, D7/D30 retention, crash-free rate, community
  feedback volume (`../product/SUCCESS_METRICS.md`).
- **Exit criteria:** crash-free ≥ 99.5%; D30 retention trend supports the
  habit hypothesis; top-10 feedback items triaged.
- **Decisions at exit:** Pro scope confirmation; pricing validation read
  (`PRICING_STRATEGY.md` § 3); whether the website is needed yet.

## Phase L2 — General availability (website + payments)

- **Prerequisite:** owner approves website hosting/domain spend.
- **What:** static product website (landing, download with checksums,
  help/FAQ, honest privacy page) + Razorpay checkout for Pro
  (2% platform fee + 18% GST on fee — SRC-006).
- **Launch sequence:** website live → beta channel folds into stable →
  announcement round 2 → Pro activation begins.
- **First commercial milestone (per the directive):** the first paying
  customers — count them, talk to them, keep them.

## Phase L3 — Steady state

- Regular release cadence from `../engineering/RELEASE_ENGINEERING.md`;
  quarterly metric reviews update the hypotheses in
  `../product/SUCCESS_METRICS.md`; roadmap P2/P3 items get prioritised by
  measured demand.

## Launch-day checklist

1. Release gates 1–8 green (`../product/MVP_SCOPE.md`).
2. APK + SHA-256 published; version manifest live.
3. Install instructions + sideload help article live.
4. Community posts drafted (honest, product-first), replies ready.
5. Support inbox live (`SUPPORT_STRATEGY.md`), issue templates triaged.
6. Rollback lever drilled (`../engineering/RELEASE_ENGINEERING.md` § 5).

## What would delay launch

- Any open accounting-correctness issue (severity-critical rule).
- Update-install test failing on any device class.
- A privacy regression (any data leaving the device uninvited).
