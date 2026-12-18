# DEVELOPMENT_PREREQUISITES.md

> What a development environment needs before Phase 3 begins. Assumes the
> recommended stack (D-007, pending owner approval); adjust if the owner
> selects Flutter instead.

## Tools

| Tool | Version guidance | Purpose |
| --- | --- | --- |
| JDK | LTS (21 at time of writing) | Kotlin/Gradle toolchain |
| Android Studio | Latest stable | IDE, SDK manager, Compose tooling |
| Android SDK | Latest stable + minSdk per device matrix | Build targets |
| Git | ≥ 2.40 | Version control; commits authored with the owner's identity |
| A device or emulator | See device matrix below | Real-world performance and sideload testing |

## Device matrix (reference set — concrete, not abstract)

Performance budgets are only measurable against named devices. These are
**reference classes**: the specific model may be substituted for an
equivalent (same era, same RAM class, same API level) — but every budget
claim must name the class it was measured on.

| Class | Reference device (example) | API level at test | Role |
| --- | --- | --- | --- |
| Low-end reference | Redmi 9A / 9i class (Helio G25/G35, 4 GB RAM, eMMC) | 29–30 | **Performance floor** — P-01..P-12, Argon2id calibration, encryption spike |
| Mid-range reference | ~2022 mid-range (e.g. Pixel 6a class, 6 GB RAM) | 33+ | Default tuning target |
| High-end | Current flagship | latest | Animation polish ceiling |
| Tablet/foldable | One of each | latest | Responsive layouts, two-pane ledger |

- **minSdk 26** (Android 8.0) per the finalised stack
  (`../architecture/TECHNOLOGY_DECISIONS.md` § 5); targetSdk = latest
  stable at Phase 3 start.
- Sideloading must be tested physically on all four classes (APK install,
  update over previous version, restricted-settings prompts — SRC-004).

## Project bootstrap checklist (Phase 3, day 1)

1. Create the development repository (separate from this planning
   repository; keep this repo as the memory).
2. Gradle multi-module skeleton per `../architecture/APPLICATION_STRUCTURE.md`.
3. CI from the first commit (build + unit tests on every push).
4. Editorconfig, ktlint/detekt, conventional commits — before the first
   line of feature code (`CODING_STANDARDS.md`).
5. Seed `core:domain` with the worked-example test suite
   (`../architecture/ACCOUNTING_ENGINE.md` § 9) — the engine grows inside a
   green test harness.

## Non-tool prerequisites

- **Approvals in place:** D-005/D-006/D-007/D-008 approved by the owner
  (Phase 1 exit) — a developer must not guess these.
- **Design tokens frozen** for MVP screens (Phase 2 exit, OQ-08).
- **Signing strategy decided** (key generation, offline backup location) —
  see `RELEASE_ENGINEERING.md`; the signing key must never touch any
  repository.
