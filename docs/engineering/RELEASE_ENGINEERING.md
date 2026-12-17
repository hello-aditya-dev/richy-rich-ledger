# RELEASE_ENGINEERING.md

> How Richy Rich builds, signs and ships releases. Direct-APK distribution
> makes the release pipeline itself the store — it must be boring,
  reproducible and verifiable. Distribution UX: `APK_DISTRIBUTION.md`.

## 1. Versioning

- **SemVer** (`MAJOR.MINOR.PATCH`) for public naming + monotonically
  increasing `versionCode` for Android updates.
- Every release gets a git tag `vX.Y.Z` and a GitHub Release with notes
  generated from the changelog (Keep-a-Changelog format, `CHANGELOG.md`).
- Data model changes always bump at least MINOR and are paired with
  migration notes.

## 2. Build pipeline (CI)

```mermaid
flowchart LR
    push[Push to main] --> build[Build + unit tests]
    build --> integ[Integration + UI tests]
    integ --> bench[Macrobenchmarks nightly]
    build -->|tag vX.Y.Z| release[Release build]
    release --> sign[Sign in CI with signing key from secrets]
    sign --> checksum[SHA-256 checksums]
    checksum --> publish[GitHub Release with APK + checksums]
```

- **Reproducible builds:** CI is the only place release APKs are built
  (provenance from commit to artifact); local builds are debug-only.
- **Signing:** the release key lives in CI secret storage only, generated
  per `SECURITY.md` rules; it is **never committed** and never present on
  developer machines; a backup copy is kept offline per the key-backup
  plan (`APK_DISTRIBUTION.md` § signing).
- **Checksums:** every artifact ships with a published SHA-256; the
  in-app updater verifies checksums before applying.

## 3. Release gates

The checklist in `TESTING_STRATEGY.md` § 6 (suites, performance, offline,
device matrix, accessibility, security, round-trips, update-install) must
be fully green before tagging. No exceptions for correctness issues.

## 4. Rollout

1. **Beta channel first** (GitHub Releases, `beta` tag) for early users.
2. **Staged website rollout** after 1–2 weeks clean.
3. **Update notifications:** in-app check against a version manifest
  (latest version, URL, SHA-256, minimum required version) — the app never
  silently auto-downloads; it informs and links.

## 5. Rollback strategy

- The version manifest can pin the previous known-good version and mark
  the newer one "do not install" — the emergency lever for a bad release.
- Android will not downgrade over an installed app: users uninstalling a
  bad version are warned that local data survives via encrypted backup
  (restore path is tested — `BACKUP_AND_RESTORATION.md`), so the rollback
  script is: pin manifest → advise backup → uninstall → install previous →
  restore. Documented in the support FAQ.

## 6. Commit hygiene for releases

- Release commit = tag; the tag message carries the changelog summary.
- Hotfixes branch from the tag, return via fast-forward-able PRs; history
  is never rewritten (repository safety rules).
