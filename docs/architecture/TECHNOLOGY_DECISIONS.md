# TECHNOLOGY_DECISIONS.md

> The framework comparison and recommendation for Richy Rich, per the
> owner directive § 9. Sources are official project pages opened on
> 2026-12-17 (SRC-008 Flutter, SRC-009 React Native, SRC-010 Jetpack
> Compose). **Status: recommendation D-007 — proposed, awaiting owner
> approval.**

## 1. Context and constraints

- First shipping target is an **Android-only APK**, distributed directly
  from our website (no Play Store requirement initially).
- Non-negotiable qualities: exceptional UI/animation quality, offline-first
  SQLite persistence, a rigorously testable accounting core,
  internationalisation from day one, modest APK size, single-developer
  maintainability.
- The user's React/TypeScript experience is a real asset, but the directive
  explicitly forbids choosing React Native *because* of it; familiarity must
  not dominate the analysis.

## 2. The candidates (from their official pages, 2026-12-17)

- **Kotlin + Jetpack Compose** — "Android's recommended modern toolkit for
  building native UI"; declarative, less code, intuitive Kotlin APIs, direct
  platform API access, Material You; adopted by major apps (SRC-010).
- **React Native (TypeScript)** — "Written in JavaScript, rendered with
  native code"; primitives map to native UI building blocks; Meta-maintained;
  Expo recommended for new apps (SRC-009).
- **Flutter (Dart)** — Google-supported framework; compiles to native
  machine code; "control every pixel"; single codebase for mobile, web,
  desktop, embedded; Hot Reload (SRC-008).

## 3. Comparison (1 = weak, 5 = strong)

| Criterion (directive § 9) | Kotlin + Compose | React Native + TS | Flutter |
| --- | --- | --- | --- |
| UI quality ceiling | **5** | 3 | 4 |
| Animation capability & control | **5** | 3 | 4 |
| Runtime performance | **5** | 3 | 4 |
| Development speed (single dev) | 3 | 4 | **4** |
| Offline-first support | **5** | 4 | 4 |
| Database support (SQLite) | **5** (Room/SQLDelight) | 4 | 4 (drift) |
| Accounting-reliability tooling (JVM tests, static typing) | **5** | 4 (TS types) | 4 |
| APK size | **5** (~2–5 MB baseline) | 3 (~10–25 MB) | 3 (~8–20 MB) |
| Maintenance/ecosystem risk | 4 (Google-first) | 3 (churn) | **4** |
| Testing story | **5** (JVM domain tests) | 4 | 4 |
| Long-term scalability | **5** | 4 | 4 |
| Internationalisation | **5** | 4 | 4 |
| User's React/TS familiarity | 2 | **5** | 2 |
| Dependency/infrastructure cost | **5** (none) | 4 | 4 |

*(Size figures are indicative engineering estimates for a minimal app in
each stack, to be confirmed during Phase 1 spike; they are not cited
research.)*

## 4. Analysis

- **Why not React Native (despite familiarity):** the product's single
  hardest requirement is a pixel-perfect, animated, offline ledger with a
  provably correct core. RN's bridge/native-module overheads concentrate
  exactly where we need the most control (custom keypads, 60 fps ledgers,
  haptics), and the JS-native boundary adds a class of subtle failure to
  what must be a bulletproof journal. TypeScript's types help, but a
  pure-Kotlin domain module gives the accounting core the strongest
  static-typing + JVM-test foundation. RN is the right choice if a web
  client becomes the near-term priority — it is not.
- **Why Kotlin + Compose wins for this product:** the declared target is
  Android-only for the first phase, which removes RN/Flutter's main
  advantage (cross-platform reuse) while leaving their costs. Compose
  provides the highest UI/animation ceiling with direct platform APIs
  (Keystore, biometrics, haptics), the smallest APK, zero bridge risk, and
  an Android-first toolchain. The accounting core becomes a pure-Kotlin
  library — the most testable option available.
- **Why Flutter is the runner-up:** if iOS-from-one-codebase becomes a
  near-term priority instead of a long-term ambition, Flutter's single
  codebase, Impeller rendering and drift/SQLite stack make it a strong
  second choice. Its costs: a larger APK baseline, Dart's smaller talent
  pool, and no direct transfer of the user's existing skills.

## 5. Recommendation — the complete stack (Phase 0.1 finalisation)

**Primary: Kotlin + Jetpack Compose.** The full stack, each choice with
its one-line justification (all *proposed*, D-007/D-008, pending owner
approval; nothing here is implementation — it is the approved-shape
blueprint the implementation phase follows):

| Area | Choice | Why this and not the alternative |
| --- | --- | --- |
| Language | Kotlin (JVM 21 toolchain); accounting core in **pure Kotlin, zero Android imports** | JVM-domain testability at milliseconds; the accounting correctness must run in CI without a device |
| UI | Jetpack Compose + **Material 3 as a foundation only** — the custom design system (`../design/DESIGN_SYSTEM_PLAN.md`) is the real skin | Highest animation/typography ceiling; direct platform APIs (Keystore, biometric, haptics) |
| Database | SQLite via **SQLDelight** (schema as SQL, JVM-testable queries, KMP optionality) over Room | Room's annotation magic hides SQL; the accounting journal deserves schema-as-reviewed-SQL and JVM-query tests. Room remains acceptable if the Phase 3 spike surfaces a blocking SQLDelight issue — same underlying SQLite |
| min / target SDK | **minSdk 26 (Android 8.0)** · targetSdk/compileSdk = latest stable at Phase 3 start | API 26 covers the essentially-entire 2026 Indian Android base; below it, Keystore/biometric/back-compat shims begin to dominate. BiometricPrompt runs via androidx for 26/27 |
| DI | Hilt (app level only); `core:domain` uses plain constructors | Wiring at the shell, testability everywhere else |
| Async | Coroutines + Flow | Reactive UI over SQLDelight queries; structured concurrency |
| Navigation | Navigation-Compose, single activity | Deep links (`richy://…`), back-stack state preservation |
| Crypto | Android Keystore (+ StrongBox where available), platform AES-256-GCM, standard Argon2id | `SECURITY_ARCHITECTURE.md` — no custom cryptography |
| Biometrics | BiometricPrompt (androidx) | Never custom biometric code |
| Testing | JUnit + kotlin.test (unit/property: `kotlin.test` + the verification harness ported), Turbine (Flow), kotlinx-coroutines-test, Robolectric (light Android), Compose UI testing, Espresso/UiAutomator (E2E), Macrobenchmark (P-0x budgets) | The pyramid in `../engineering/TESTING_STRATEGY.md` |
| Build | Gradle version catalog + lockfile; convention plugins per module | Reproducible, reviewable dependency sets |
| CI | GitHub Actions: build + unit on every push; integration/UI nightly; Macrobenchmark + matrix pre-release; docs-integrity on every push (already active) | Free tier covers the whole plan; releases built only in CI |
| APK signing | Keystore generated once, CI secret storage only, offline owner backup; v2/v3/v4 schemes | `../engineering/RELEASE_ENGINEERING.md`; keys never in any repository |
| Build reproducibility | CI-only release builds from the tagged commit; published SHA-256 per artifact | Bit-identical APKs are best-effort (signing timestamps defeat byte-identity); provenance + checksums are the practical guarantees |

**Runner-up: Flutter** (activate only if iOS becomes a near-term goal).
**Not recommended now: React Native** (revisit only if a web client takes
priority over native quality).

## 6. Budgets that pin the stack to reality

- **APK size ≤ 25 MB baseline** (P-12), memory ≤ 200 MB steady state
  (P-11) — both measured on the low-end reference device class.
- **Cold start ≤ 2 s to ledger-ready** (P-01) on the concrete reference
  set in `../engineering/DEVELOPMENT_PREREQUISITES.md` (a named ~2020
  budget device, 4 GB RAM — not an abstraction).
- The **3-day validation spike** (§ 7 below) must reproduce these numbers
  on hardware before Phase 3 commits the stack.

## 7. Validation procedure (for the implementation phase, per directive § 19)

If the owner wants implementation confidence before committing: a 3-day
spike that (a) builds a Compose ledger screen scrolling 10k rows at 60 fps,
(b) ports the worked-example suite to the Kotlin core, (c) measures APK
size and cold start. Success criteria: all three pass the NFR-01/03/04
targets (`../product/PRODUCT_REQUIREMENTS.md`).

## 8. Decision records

Framework: D-007 (proposed). Database: D-008 (proposed). Money
representation and the double-entry core: D-005/D-006 (proposed). All await
owner approval — see `docs/context/PENDING_DECISIONS.md`.
