# UI_UX_REFERENCE_AUDIT.md

> Session S-004 (2026-12-18) — the continuation directive §7.1 research:
> a bounded, evidence-based audit of public Compose/finance references to
> inform the Richy Rich design system. Evidence is pinned to commit SHAs
> captured live from the GitHub API; every claim below was verified
> against repository content (manifests, dependency catalogues, source
> trees), not README descriptions. Owner directives stand: FOMO
> (fomo.family) and pump.fun are quality/interaction references only —
> no logos, screens, wording, assets, crypto or trading mechanics are
> ever copied.

## Method

- Scanned **37 repositories** (the directive's 7 named references +
  30 discovered via GitHub search across five queries: Compose expense
  trackers, money managers, personal-finance Kotlin apps, Compose
  animation libraries, wallet apps). Full table at the end.
- Deep-inspected **6 repositories** at pinned SHAs: module manifests
  (permission audit), dependency catalogues (telemetry/network audit),
  design-system file inventories, and project structure.
- Collector scripts (sandbox): `ux_research_collect.py`,
  `ux_deep_inspect.py`; raw JSON captures preserved in the session
  workspace.

## Category 1 — Official implementation references (architecture + conventions)

| Repo | SHA inspected | Licence | Activity | What we take | What we reject |
| --- | --- | --- | --- | --- | --- |
| android/nowinandroid | `2982e63cb6…` | Apache-2.0 | pushed 2026-12-17, 22.2k★ | the `core:designsystem` module pattern (single theme entry, component wrappers with previews, `LocalSnackbarController`-style composition locals); component file-per-widget conventions (Button/Chip/Tabs/LoadingWheel); token naming discipline | its network posture ENTIRELY: INTERNET + ACCESS_NETWORK_STATE permissions, Firebase BOM/Crashlytics/Perf, retrofit — Richy Rich is Option A (no INTERNET, no telemetry, ever) |
| android/compose-samples (Jetsnack/Reply/Jetchat) | HEAD 2026-12-11 (23.6k★, Apache-2.0) | Apache-2.0 | active | Jetsnack's fully custom design language on top of Material foundations (custom typography ramp, shape system, motion choreography, gradient surfaces) proves "Material 3 as foundation only" (D-007); Reply's adaptive layout patterns; the discipline of theming EVERY state, not just happy paths | sample-specific branding; sample data layers (they are demos, not products) |

## Category 2 — Design/interaction inspiration (motion & polish ideas)

| Repo | SHA/licence | Verdict |
| --- | --- | --- |
| skydoves/Orbital (1.2k★, Apache-2.0) | pinned HEAD 2025-10-15 | Compose transition-animation patterns (shared-element-style shape morphs) — concept reference for the entry-sheet → ledger choreography; we implement our own spring/tween choreography per ANIMATION_GUIDELINES.md |
| alexzhirkevich/compottie (705★, MIT) | pinned HEAD 2026-12-04 | Lottie-in-Compose rendering — CANDIDATE (MIT, no network need) for future illustration moments; defer until the visual identity defines actual motion assets |
| ingram-projects/animxyz | CSS/Vue — NOT Android | REJECTED (wrong platform; keyword-search noise, recorded for honesty) |
| mejdi14/AGSL shader playground | MIT, 313★ | AGSL effects are technically interesting for the "visual confidence" goal; REJECTED for MVP (perf cost on low-end reference device P-06; revisit post-Track 5 profiling) |

## Category 3 — Finance-domain references (what peers do, and what not to do)

| Repo | SHA | Licence | Privacy verdict | Domain takeaway |
| --- | --- | --- | --- | --- |
| nkuppan/expensemanager | `4b85a308f6…` | Apache-2.0 | **FAILS Richy Rich's bar**: INTERNET + ACCESS_NETWORK_STATE + CAMERA permissions; Firebase BOM 35.2.0, Crashlytics, Performance monitoring | (directive-named) 919 kt files of real finance-UI surface; their `TokenGalleryScreenshotTest`/`ComponentGalleryScreenshotTest` pattern is worth adopting for our design QA; their Firebase stack must never be imported |
| IliaVoskoboinikov/Finance-Manager | `db207de3c9…` | Apache-2.0 | mixed: INTERNET + retrofit + Firebase (commented "#Firebase" markers suggest they toggle it) | offline-first multi-module clean architecture with Compose + Navigation 3; Theme/AccentColor/ColorScheme unit-tested — the "test your tokens" habit is the takeaway |
| darkvortex144/Expenso | `0b495c9758…` | Apache-2.0 | **closest to our posture**: ZERO manifest permissions (okhttp appears in the catalogue but the app manifest is clean) | proves a Compose finance app can ship permissionless; small (27 kt files) — their Color/Spacing/Theme/Type four-file token layout is the minimal viable design-system shape |
| wisnukurniawan/Compose-Expense | `d2171949e0…` | Apache-2.0 | firebase + okhttp in catalogue; manifests clean but telemetry plugins wired | fully functional Compose expense app (236 kt files): transaction-list → detail flows, per-category visuals; reference for flow completeness, not for privacy |
| yo-gerr/perako | `3c8b13d577…` | MIT | clean (Dart/Flutter, local SQLite) | (directive-named) double-entry bookkeeping, local-first, ledger-centric — independent validation of Richy Rich's core architectural bet; UI is Flutter, so interaction patterns only |
| prof18/MoneyFlow (archived), NyotaFoundry/Mizani, gautam84/xPense, dimrnhhh/moneytopia, N3Shemmy3/Coffre | scanned at pinned HEADs | various | various | surveyed for completeness; MoneyFlow archived; GPL-3.0 entries (moneytopia, Coffre, ekspensify) are **licence-rejected** for any code study beyond reading (our code is all-rights-reserved; GPL-3 contamination risk) |

## FOMO / pump.fun — quality translation (no copying)

Qualities that legitimately transfer into a money app (per the design
principles): instant, confident feedback on every touch; bold clear
numerals and one unambiguous primary action per screen; playful motion
that respects reduced-motion; an identity that feels alive without
dark patterns. Qualities that must NEVER transfer: trading urgency,
artificial scarcity, leaderboards, casino-style reward loops, pressure
notifications, crypto mechanics. The owner's directive and
DESIGN_PHILOSOPHY.md already codify this split; this audit adds the
engineering finding that the peers above achieve "alive" mostly through
motion timing (150–350 ms springs) and typography weight contrast —
cheap on the P-06 budget, unlike shader effects.

## Rejected-references summary

- Telemetry/network-heavy finance apps as CODE references (Firebase
  BOM + INTERNET): nkuppan, Compose-Expense, Finance-Manager, nowinandroid.
- GPL-3.0 projects (moneytopia, Coffre, ekspensify): licence
  incompatibility with all-rights-reserved distribution.
- No-licence projects (MoneyFlow, several 1★ apps): unusable as
  references beyond reading.
- Wrong-platform hits from search noise (animxyz, wallpaper/crypto
  wallets): recorded, not used.

## What this means for the Richy Rich design system (S-004 next step)

1. **Module shape**: `core:designsystem` à la nowinandroid — one theme
   entry point, token files, component wrappers with light/dark previews;
   Richy Rich components named `RR*` (our own identity).
2. **Token testing**: unit-test the token values (Finance-Manager's
   habit) and later add screenshot token galleries (nkuppan's pattern)
   once device infrastructure exists.
3. **Privacy red line**: no reference's dependency posture may enter —
   Option A audit already runs in CI and stays.
4. **Money typography**: tabular (monospaced) figures for every amount
   (aligns in columns); grouping/exponent from `core:domain` Money.
5. **Motion budget**: spring-based 150–350 ms choreography; no AGSL in
   MVP; reduced-motion support from day one.

## Appendix — the 37 scanned repositories

| Repo | Stars | Licence | Last push | Lang | Archived | Description |
| --- | ---: | --- | --- | --- | --- | --- |
| [android/compose-samples](https://github.com/android/compose-samples) | 23613 | Apache-2.0 | 2026-12-11 | Kotlin | no | Official Jetpack Compose samples. |
| [android/nowinandroid](https://github.com/android/nowinandroid) | 22213 | Apache-2.0 | 2026-12-17 | Kotlin | no | A fully functional Android app built entirely with Kotlin and Jetpack Compose |
| [ingram-projects/animxyz](https://github.com/ingram-projects/animxyz) | 2513 | MIT | 2026-11-20 | CSS | no | The first truly composable CSS animation library. Built for Vue, React, SCSS, and CSS, AnimXYZ will bring your |
| [skydoves/Orbital](https://github.com/skydoves/Orbital) | 1204 | Apache-2.0 | 2025-10-15 | Kotlin | no | 🪐 Jetpack Compose Multiplatform library that allows you to implement dynamic transition animations such as sha |
| [chrisbanes/skills](https://github.com/chrisbanes/skills) | 1197 | Apache-2.0 | 2026-12-17 | Python | no | Skills for Kotlin, Jetpack Compose, and Android development |
| [Kamel-Media/Kamel](https://github.com/Kamel-Media/Kamel) | 793 | Apache-2.0 | 2026-12-10 | Kotlin | no | Kotlin asynchronous media loading and caching library for Compose.  |
| [alexzhirkevich/compottie](https://github.com/alexzhirkevich/compottie) | 705 | MIT | 2026-12-04 | Kotlin | no | Compose Multiplatform library for rendering Lottie animations with a custom pure Kotlin renderer |
| [varunest/TheGlowingLoader](https://github.com/varunest/TheGlowingLoader) | 390 | Apache-2.0 | 2022-07-09 | Java | no | TheGlowingLoader is the highly configurable library to indicate progress and is natively created for Android P |
| [prof18/MoneyFlow](https://github.com/prof18/MoneyFlow) | 365 | none | 2026-04-20 | Kotlin | ⚠ yes | MoneyFlow is a Kotlin Multiplatform personal finance app targeting Android and iOS with Compose Multiplatform. |
| [mejdi14/Android-AGSL-Shader-Playground](https://github.com/mejdi14/Android-AGSL-Shader-Playground) | 313 | MIT | 2026-11-22 | Kotlin | no | Android AGSL Shader effect library |
| [wisnukurniawan/Compose-Expense](https://github.com/wisnukurniawan/Compose-Expense) | 185 | Apache-2.0 | 2026-12-16 | Kotlin | no | A fully functional Android Expense Tracker app built entirely with Kotlin and Jetpack Compose |
| [nkuppan/expensemanager](https://github.com/nkuppan/expensemanager) | 179 | Apache-2.0 | 2026-12-16 | Kotlin | no | Enable users to store their expense & incomes and keep track of their finances. |
| [darkvortex144/Expenso](https://github.com/darkvortex144/Expenso) | 72 | Apache-2.0 | 2026-07-07 | Kotlin | no | A offline-first expense tracker and money management android application built with Kotlin, Jetpack Compose. |
| [dimrnhhh/moneytopia](https://github.com/dimrnhhh/moneytopia) | 70 | GPL-3.0 | 2026-11-27 | Kotlin | no | Moneytopia is a fully functional personal expense tracker built with Jetpack Compose and Material 3. With its  |
| [furqanullah717/expense-tracker-android](https://github.com/furqanullah717/expense-tracker-android) | 43 | none | 2025-01-13 | Kotlin | no | Expense Tracker app developed using Kotlin, jetpack Compose, Hilt, MVVM, RoomDB |
| [N3Shemmy3/Coffre](https://github.com/N3Shemmy3/Coffre) | 30 | GPL-3.0 | 2026-05-08 | Kotlin | no | Personal finance made simple |
| [dilipsuthar264/ekspensify-android](https://github.com/dilipsuthar264/ekspensify-android) | 26 | GPL-3.0 | 2025-03-25 | Kotlin | no | Welcome to Ekspensify, your personal finance tracking app made with Kotlin and Jetpack Compose! This project i |
| [IliaVoskoboinikov/Finance-Manager](https://github.com/IliaVoskoboinikov/Finance-Manager) | 24 | Apache-2.0 | 2026-12-08 | Kotlin | no | Offline-first Android personal finance app — multi-module Clean Architecture, Jetpack Compose, Navigation 3, R |
| [guger/MoneyBook](https://github.com/guger/MoneyBook) | 15 | Apache-2.0 | 2022-05-24 | Kotlin | no | Stay on top of your finances, with your personal secure finance manager. |
| [chege4179/ExpenseTrackerApp](https://github.com/chege4179/ExpenseTrackerApp) | 13 | none | 2026-10-10 | Kotlin | no | This is an android application built with Jetpack Compose to manage the users expenses and transactions and vi |
| [gautam84/xPense](https://github.com/gautam84/xPense) | 12 | MIT | 2026-05-05 | Kotlin | no | 💵 A simple expense tracker app created using MVVM architecture pattern. Built using Android-Jetpack Compose an |
| [Man0dya/BalanZ](https://github.com/Man0dya/BalanZ) | 11 | MIT | 2025-09-29 | Kotlin | no | A secure Android personal finance tracker with PIN authentication, transaction management, budget monitoring,  |
| [satyamlal/YourMoney](https://github.com/satyamlal/YourMoney) | 8 | none | 2023-05-10 | Kotlin | no | An Expense manager android app build using jetpack compose and material design 3 |
| [KhubaibKhan4/Wallpaper-Compose](https://github.com/KhubaibKhan4/Wallpaper-Compose) | 8 | none | 2023-10-02 | None | ⚠ yes | Wallpaper App using Jetpack Compose |
| [umairxdev/Expense_Tracker](https://github.com/umairxdev/Expense_Tracker) | 7 | MIT | 2026-05-25 | Kotlin | no | Pockit is an offline expense tracker app with a clean modern UI, local data storage, income & expense manageme |
| [Enes-Kayiklik/Wallet-Connect-Example](https://github.com/Enes-Kayiklik/Wallet-Connect-Example) | 6 | none | 2022-06-02 | Kotlin | no | 👛 Connect Crypto Wallet to Android App using Wallet Connect and Jetpack Compose UI Toolkit |
| [NyotaFoundry/Mizani](https://github.com/NyotaFoundry/Mizani) | 5 | Apache-2.0 | 2026-12-07 | Kotlin | no | Privacy-first Android personal finance, expense tracker and money manager built with Kotlin & Jetpack Compose. |
| [baohuyvanba/AndroidSE-xWalletWise](https://github.com/baohuyvanba/AndroidSE-xWalletWise) | 4 | none | 2025-09-16 | Kotlin | no | A personal finance management app built with Kotlin and Jetpack Compose. This project was initially developed  |
| [maliAbhijeet/MyStick](https://github.com/maliAbhijeet/MyStick) | 4 | none | 2024-10-03 | Kotlin | no | MyStick is a fun and rewarding Android gaming app built with Jetpack Compose and Kotlin, integrating Firebase  |
| [oudaykhaled/Android-Wallet-JetCompose-MVVM-Clean-Architecture-MDS3](https://github.com/oudaykhaled/Android-Wallet-JetCompose-MVVM-Clean-Architecture-MDS3) | 3 | none | 2023-12-17 | Kotlin | no | 📱 Android wallet app built with 🚀 Jetpack, adhering to 🧩 MVVM and 🧹 Clean Architecture. Ideal for 👨‍💻 develope |
| [Voltic-Pay/Voltic-App](https://github.com/Voltic-Pay/Voltic-App) | 3 | GPL-3.0 | 2026-10-21 | Kotlin | no | Voltic — a Kotlin/Jetpack Compose Android wallet for ethereum based on Arbitrum netwokr. Send ETH via QR or NF |
| [encorex32268/MoneyManagerKMP](https://github.com/encorex32268/MoneyManagerKMP) | 2 | none | 2026-12-10 | Kotlin | no | Qash — Production Android & iOS expense tracker built with Kotlin Multiplatform, Compose Multiplatform, Room K |
| [godieGH/Vaults](https://github.com/godieGH/Vaults) | 2 | Apache-2.0 | 2026-07-10 | Kotlin | no | Vaults is a deterministic mobile money PIN manager for Android. It derives unique, secure PINs for services li |
| [smeetbuilds/telesis](https://github.com/smeetbuilds/telesis) | 1 | MIT | 2026-07-07 | Kotlin | no |  |
| [rizkiyusra/MoneyManager](https://github.com/rizkiyusra/MoneyManager) | 1 | none | 2026-04-21 | Kotlin | no | A modern personal finance tracker built with Kotlin, Jetpack Compose and Features multi-asset management. |
| [mhmdjefr/money-manager-app](https://github.com/mhmdjefr/money-manager-app) | 1 | none | 2026-10-30 | Kotlin | no | A modern, privacy-focused Android Money Manager application built with Kotlin, Jetpack Compose, and Room Datab |
| [yo-gerr/perako](https://github.com/yo-gerr/perako) | 0 | MIT | 2026-09-18 | Dart | no | Ledger-based personal finance app for Android & web. Double-entry bookkeeping, local-first (SQLite/drift) with |