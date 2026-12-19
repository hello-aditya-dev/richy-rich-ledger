# PROJECT_STATE.md

> Authoritative snapshot of the current project state. Updated after every
> checkpoint (see `docs/context/CONTEXT_RECOVERY.md`). If this file
> conflicts with reality, **reality wins** — verify against the repository
> and fix this file.

- **Snapshot date:** 2026-12-19 (session S-017 — **DELIVERY**: under
  explicit owner instruction, all preserved S-015/S-016 work was
  committed with the owner identity and pushed. App `main` advanced
  `7b6f462 → 4be0f2d` (S-015 b5a3067, S-016 audit 4bd905f, S-016
  void+repost 4be0f2d — 306/306 tests and every static gate green on
  the pushed tree; fast-forward, no history rewritten). The D-003
  authorship blocker is satisfied via repo-local identity config; the
  push used a chat-pasted token ONCE via a self-deleting askpass under
  the owner's twice-given explicit instruction — the owner is on record
  to REVOKE that token (chat-exposed). CI run for the push: 50469164532
  (record its result in the S-017 session log). Between S-016 and
  S-017 the sandbox recycled and wiped both repo trees; everything was
  rebuilt byte-identically from the S-016 recovery snapshots — the
  recovery system worked as designed. Device/VLM gates remain OPEN.)
- **Planning repository:** https://github.com/hello-aditya-dev/richy-rich-ledger
  (public, branch `main`)
- **Development repository:** https://github.com/hello-aditya-dev/richy-rich-app
  (public, branch `main`) — holds all application code, tests, CI and ADRs
- **Overall phase:** Phase 1 implementation. Track 0 complete except
  two hardware-only measurements; Track 1 complete (Gate 1 passed);
  Tracks 2.1–2.7 complete; Track 3.3's edit half (void+repost) complete
  at JVM level and PUSHED; Track 3.4 (categories/tags/payees) complete at
  repo/service level; 3.7 (search) complete at JVM level; 3.8 (dashboard)
  complete at JVM level; 3.9 (CSV export) complete at JVM + UI-wiring
  level — all now pushed.

## S-014 verified state (this session)

- **Recovery:** remote HEADs == S-013 close exactly (app `d2d2c1f`,
  ledger `3e4f81a`); trees clean; no stashes, detached heads, or pending
  merges; local identity `Z User <z@container>` matches remote history.
- **Baseline re-run before any change:** 261 tests / 0 failures across
  five modules (app 117, domain 66, database 54, backup 20, designsystem
  4) — matches the S-013 record exactly. ktlint clean; pinned detekt
  1.23.8 (SHA-verified CI-identical jar) clean. One infrastructure event
  honestly recorded: the first full-`build` attempt died with the Gradle
  daemon OOM-killed at 1.9 GB RSS (4 GB sandbox, kernel log confirms) —
  NOT a code failure; the suite then ran green module-sequentially with
  `--max-workers=1`. A user-space JDK 21 (Temurin, JRE-only system Java
  lacked javac) and Android SDK (platform 37.2, build-tools 37.0.0) were
  rebuilt in the sandbox.

## What S-014 delivered (app commit `7b6f462`)

**Workstream A — backup/restore metadata parity (release gate):**
- Payload v1.1 (container format_version stays 1; every new field
  optional with defaults): account merge markers (name-form), parent
  names, archived state, sort order, icon/color; payee directory;
  tag vocabulary + txn_tag assignments; per-txn payee links;
  book-scoped settings (`book.*`, `recurring.v1.*`). Device-scoped
  settings (`app.*`, `onboarding.step`) intentionally excluded —
  documented rationale in `docs/backup/BACKUP_TABLE_INVENTORY.md`
  (the full source-to-backup/restore table mapping, A1 deliverable).
- `rebuildFromSnapshot`: one-transaction restore with two-pass txn link
  + payee backfill (reverses/refunds/supersedes links were SILENTLY
  DROPPED by the v1 restore — now restored), parents-before-children
  account insertion, merge-marker name↔id translation.
- **Two real defects found by the new tests and fixed:**
  (1) merge markers stored DB row ids, which are freshly allocated on
  restore — the payload now carries the target NAME;
  (2) repeated restore failed: the first restore's `_restore`-named
  INV-7 guard triggers blocked the second wipe (guard-off now drops
  both names).
- `BackupMetadataRoundTripTest` (6 tests): full metadata round trip,
  FTS/search parity (note/payee/tag/category/merged-source-and-target
  names), idempotent repeated restore, failed-restore atomicity
  including the metadata tables, v1.0-payload compatibility, and
  container-level failure paths (wrong passphrase / tampered byte /
  truncation) leaving the populated book intact.

**Workstream B — explicit CSV export contract:**
- `docs/features/CSV_EXPORT_CONTRACT.md` (schema v2): 16-column
  posting-grain schema, UTF-8 no BOM, CRLF, RFC-4180 quoting, integer
  minor units, locale-independence by construction, split/transfer/
  reversal row semantics, filtered-export == filtered-view rule,
  v1→v2 migration notes, explicit no-import stance (D-CSVIMPORT-1).
- `CsvExport` v2 with `status/account_type/category/payee/tags/note/
  reverses` columns; merged categories keep historical names
  (ADR-0004 — journal never rewritten).
- Settings → Data: "Export ledger as CSV" (SAF create-document +
  completion summary with exact row count and byte size; a failed
  write never reports success).
- `CsvExportTest` (12 tests): exact header, metadata columns, splits,
  transfers, reversals, merged history, RFC-4180 escaping (commas,
  quotes, CR/LF, Unicode, 10k-char note, amount extremes), filtered
  export == view, journal-derived value parity, 10k-entry export
  1091 ms JVM (< 5 s bound; device number remains a reference gate).

**Workstream C — QA:**
- Environment re-probed 2026-12-18: adb exists (via the user-space
  SDK) but ZERO devices, no USB bus, no system images, no AVDs,
  **no /dev/kvm** — emulator/connected tests still impossible; VLM CLI
  available but no capture path exists (no real screenshots possible;
  none fabricated). `BackupRestoreCsvUiTest` added COMPILED-ONLY with
  honest status labels (3 journeys: backup/restore service seam, CSV
  service seam, settings CSV button presence).

**Gates at `7b6f462` (local):** 276 tests / 0 failures (66 domain +
54 database + 26 backup + 4 designsystem + 126 app — +15 over
baseline); ktlint clean; pinned detekt 1.23.8 clean; `lintDebug`
clean; no-network posture green (APK permissions == approved matrix;
merged manifests clean; no network API in source). CI on the push:
see HANDOFF (recorded at close).

## Push status

S-014 pushed through the owner-authorized credential supplied with the
session directive (used once via a chmod-600 gitignored credential file;
never in URLs/args/config/commits/logs). **The credential appeared in
chat and must be ROTATED by the owner** — standing rule since S-003.

## Approved decisions

D-001, D-002 (amended), D-003, D-013, D-017 (owner-directed, S-003).
D-007/D-014 implemented as directed; formal ratification invited
(unchanged). D-012 exercised; ADR-0004 (merge fold) accepted at app
level, owner review invited.

## Known problems and blockers

1. **Owner actions:** rotate the chat-exposed credential (again — the
   S-014 one); confirm FOMO identity (PENDING-1); formal ratification
   of D-007/D-014; resolve D-REFUND-1 and D-CSVIMPORT-1; provide the
   release signing key through a secure channel when ready.
2. **Hardware-only gates OPEN** (cannot be closed from a JVM sandbox):
   instrumented SQLCipher/lock/SAF suites, FTS5 on-device gate,
   Compose connected tests (incl. S-013's three journeys and S-014's
   `BackupRestoreCsvUiTest` — compiled, not executed), P-06 10k-row
   scroll, P-01 cold start, CSV export on-device timing, VLM visual
   QA (no capture path), airplane-mode install journey.
3. **Backup format limitations (documented, intentional):**
   `txn_events` history is regenerated (one `posted` event per txn —
   original event timestamps/actors do not travel); device-scoped
   settings excluded. See `docs/backup/BACKUP_TABLE_INVENTORY.md`.
4. **Design-system tokens remain PROPOSALS** until owner review.

## Exact next actions

1. **S-015 — THE EXACT NEXT TASK:** owner device gates (or the next
   data-integrity item if hardware remains unavailable): run
   `./gradlew :app:connectedDebugAndroidTest` on a real device
   (S-013 + S-014 journeys), the SQLCipher/FTS5 instrumented suite,
   SAF backup/restore round trip, and capture screenshots/recordings
   for VLM review per `docs/qa/VLM_VISUAL_QA_S011.md`.
2. Alternatively (JVM-possible): Track 3.5 recurring UI surface
   hardening, or entry-edit (void+repost) journey polish.
3. Keep CI green on every push; update this file at every milestone.
