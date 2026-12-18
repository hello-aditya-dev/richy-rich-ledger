# APK_DISTRIBUTION.md

> The complete plan for distributing Richy Rich as a directly installed
> Android APK — from a user's first discovery to their fifth update.
> Sources cited by SRC ID (all opened/read 2026-12-17). Distribution
> mechanics: `RELEASE_ENGINEERING.md`.

## 1. Strategy (owner-directed)

- **Direct APK from the product website** once it exists (Phase 11).
- **GitHub Releases for beta** (free, files up to 2 GiB each, 1000 assets
  per release, no bandwidth cap — SRC-005).
- Play Store is **not required initially** (owner directive); it can be
  revisited later as a distribution addition, not a dependency.

## 2. The user's journey (documented end-to-end)

| Step | User action | Product's job |
| --- | --- | --- |
| Discover | Lands on the website / beta page | Honest pitch; the guarantee visible (free core, export forever) |
| Download | Taps download | Direct APK; SHA-256 published next to the button |
| Install | Opens APK | Android warns about unknown apps; our help page shows the exact prompt screenshots |
| First run | Installs | Onboarding J1; no account |
| Update | In-app check | Version manifest informs; user taps; installs over previous — **data survives** (tested) |
| Restore | New device | Backup file + passphrase; integrity verified before applying |

## 3. Sideload reality (researched)

- Android requires enabling "Install unknown apps" **per source** (the
  browser or file manager), not globally — our instructions say exactly
  that.
- **Restricted settings** (Android 13+): sideloaded apps are blocked from
  accessibility and similar sensitive permissions until the user
  explicitly allows them via Settings → Apps → [app] → More → Allow
  restricted settings; Google cautions only to allow this for trusted
  developers (SRC-004). Richy Rich does not need those permissions for
  its core, which keeps trust friction low — but the help page documents
  the flow for users who expect it.
- **Trust signals for direct distribution:** published checksums, the
  signing key staying constant across versions, HTTPS-only downloads, and
  plain-language "what we will never ask for" copy
  (`../business/SUPPORT_STRATEGY.md` FAQ).

## 4. Application identity and versioning

- **Application ID (package name): permanent after first install** —
  changing it orphans every installed copy. Recommendation (owner may
  substitute at Phase 3 day 1, never after): `io.github.helloadityadev.richyrich`
  (the GitHub-namespaced convention, valid for a project without a
  purchased domain; dashes in the username are dropped because Java
  package segments allow only letters, digits and underscores).
  Alternative if the owner prefers the future website's domain:
  `app.richyrich.ledger` — but that presumes eventual ownership of
  `richyrich.app` or similar, so it must not be chosen casually.
- **Versioning:** SemVer for public naming + a monotonically increasing
  integer `versionCode` (never reused, never decremented — Android
  refuses downgrades over an installed app). Data-model changes bump at
  least MINOR and pair with migration notes
  (`../engineering/RELEASE_ENGINEERING.md`).
- **Signing-key ownership:** the key that signs the first public APK is
  the app's identity forever — losing it means users cannot update; it
  is generated once in CI secret storage with an **offline owner-held
  backup** (encrypted drive and/or print in a safe). Never in any
  repository.

## 5. Signing (never commit keys)

- Release signing (v2/v3/v4 schemes) in CI only; the keystore is generated
  once, stored in CI secret storage, with an **offline backup** (owner-held,
  e.g. encrypted drive/print in a safe) — losing it means losing update
  capability for existing installs.
- `SECURITY.md` and repository rules already prohibit committing `.jks`/
  `.keystore` files or passwords; secret scanning with push protection is
  enabled (Stage A).

## 6. Update mechanism (design constraints)

- The app **declares no INTERNET permission** (Option A,
  `OFFLINE_FIRST_ARCHITECTURE.md`), so it cannot fetch anything itself.
  "Check for updates" is an honest browser hand-off: the button deep-links
  to the website's download page, where the current version, its
  SHA-256 and the changelog are always published.
- A **version manifest** (JSON: version, versionCode, URL, SHA-256,
  minVersion, notes URL) is published on the website for power users and
  tooling — but it is fetched by the browser/page, never by the app.
- Android verifies signature continuity automatically when installing an
  update over an existing install (same signing key = same app identity);
  our published SHA-256 lets users verify the artifact itself.
- Update installs must be forward-only (Android enforces versionCode
  monotonicity); downgrade is the documented uninstall+restore path
  (`RELEASE_ENGINEERING.md` § 5) — and the help page says plainly that
  uninstalling keeps data only via backups.

## 7. Upgrade compatibility (data protection during updates)

- Database migrations forward-only and tested from every version;
  update-install test on the full device matrix is a release gate.
- Encrypted backups are the user's safety net; the updater nudges a fresh
  backup before major upgrades.

## 8. Website hosting options (Phase 11 decision)

Static site on free/cheap static hosting (GitHub Pages initially, custom
domain later when the owner approves purchases); the download itself can
link to GitHub Releases assets (free bandwidth, SRC-005) or website-hosted
files. Decision deferred to Phase 11 — no purchases in the planning phase.

## 9. Acceptance criteria (when implemented)

1. A user with no technical background installs, updates and restores,
   guided only by the help page (task test).
2. Every published APK has a published SHA-256 that matches on download.
3. Update over prior version preserves data on all four device classes.
4. The version manifest rollback lever works in a drill.
