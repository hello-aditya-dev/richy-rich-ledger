# IMPLEMENTATION_BACKLOG.md

> The ordered task backlog from blueprint to MVP — the Phase 0.1 bridge
> from the roadmap (`../product/PRODUCT_ROADMAP.md`) to the first day of
> the development repository. Every task carries its verification
> criterion; a task is done only when its verification passes. Track
> order mirrors `../../engineering/IMPLEMENTATION_SEQUENCE.md` with the
> Phase 0.1 amendments (spike first; harness as baseline; no-network
> checks throughout).

## Track 0 — Validation spike (3 days, before anything)

| # | Task | Verification |
| --- | --- | --- |
| 0.1 | Development repository created (separate from this planning repo); CI from first commit | Build + unit tests green on push; docs-integrity equivalent if docs are added |
| 0.2 | Compose ledger prototype scrolling 10k rows | 60 fps, zero jank frames > 32 ms, on the low-end reference device (P-06) |
| 0.3 | Port E1–E33 + P01–P12 to `core:domain` (pure Kotlin) | The ported suite reproduces `scripts/verification/run_all.py`'s 46/46 output exactly |
| 0.4 | Measure APK size + cold start on the spike build | ≤ 25 MB (P-12); ≤ 2 s (P-01); results recorded as ADRs |

**Gate 0:** all four pass → Track 1 begins; any failure → stack decision
revisited with evidence (Flutter runner-up documented).

## Track 1 — Accounting engine and database (strictly sequential)

| # | Task | Verification |
| --- | --- | --- |
| 1.1 | `Money` type: minor units + per-currency exponent; formatting | Unit tests incl. JPY=0, BHD=3, overflow guards — **DONE (S-003 `ecdde16`; MoneyTest 10/10)** |
| 1.2 | Journal model: entries, postings, links (`reverses` UNIQUE, `refund_of`, `supersedes`, `payload_json`) | Property tests INV-1/2/3 on random journals — **DONE (see TRACK_1_ENGINEERING_AUDIT.md; P01 + E9/E14 + DB UNIQUE tests)** |
| 1.3 | Validation gate (E13 rules incl. FX:\* transfer rule, self-transfer) | Every invalid shape rejected with typed errors — **DONE (E13 + ValidationGateRulesTest 8/8, S-004 `2779b12`)** |
| 1.4 | Void/reversal/refund mechanics incl. cumulative caps | E9–E11, E16–E18, E28–E33 pass — **DONE (harness green; DB triggers tested)** |
| 1.5 | FX average-cost engine (outflow release, explicit gains/losses, rounding residual) | E12, E24–E27, E33 + P06 replay consistency — **DONE (harness green)** |
| 1.6 | Schema v0.2 in SQLDelight + migrations + `txn_events` + `recurring_instance` | Migration tests; schema matches `DATABASE_SCHEMA.md` — **DONE (S-003 `102764c` + S-004 CI repair `275ceaf`: generateSchemaSnapshot + committed 1.db + MigrationBaselineTest)** |
| 1.7 | Repository: atomic writes, idempotency (UUID keys, retry-safe), posting immutability triggers | E14/E15 + P07/P08 as DB integration tests incl. kill-mid-write — **DONE (S-004 `40ecdaf`: JournalRepositoryTest 12/12 on real SQLite)** |
| 1.8 | Derived queries: balances (`v_posted_posting`), running balances, net worth at book value | Query results == domain-computed values (property) — **DONE (S-004 `40ecdaf`: DerivedQueryParityTest 5/5)** |

**Gate 1 (Track 1 exit):** the full E1–E33 suite green in `core:domain`
CI; property tests green; nothing downstream starts before this gate.
**PASSED 2026-12-18 (S-004)** — all criteria green, CI green
(run 50157413378 chain); the two hardware-only Track 0 measurements stay
explicitly open (dev ADR-0001).

## Track 2 — Application infrastructure

| # | Task | Verification |
| --- | --- | --- |
| 2.1 | App shell: navigation (4 tabs + hero add), theming from tokens, Hilt wiring | Navigation smoke test; light/dark render | **DONE (S-005 `cb50104`)**: four-tab shell + central hero-add + entry sheet + Hilt/KSP wiring; RRTabTest 3/3 unit; instrumented navigation smoke added (device-pending); light/dark theming via `core:designsystem`; CI run 50227238229 green |
| 2.2 | App lock (PIN/pattern + BiometricPrompt) + FLAG_SECURE | Lock bypass attempt test (security suite) | **DONE (S-006 `3135ccd`)**: PIN verification with no stored PIN material (dev ADR-0002: Keystore-wrapped random seed + HMAC record), lockout ladder with persisted deadlines, BiometricPrompt, FLAG_SECURE follows lock state, `onStop` relock; 13 unit + 7 instrumented Keystore tests (bypass/tamper/no-plaintext); CI run 50233954909 green. PIN setup UI + biometric enrolment surface land with the settings/onboarding work (2.5/3.1) |
| 2.3 | Encryption spike decision: SQLCipher-style vs Keystore-wrapped file + Argon2id calibration on low-end reference | ADR with measurements; ≤ 500 ms derivation; cold-open within budget | **SPIKE LANDED (S-006 `f2d66d6`, dev ADR-0003)**: measured harness committed (AES-GCM 133/66 ms @ 10k entries/4.79 MB; Argon2id 411 ms @ m=64/t=3, 97 ms @ m=32/t=2 → provisional backup KDF m=32 MiB t=2 p=1 in header); provisional selection = Keystore-wrapped file (native-free, steady-state untouched); on-device numbers OPEN (owner, methodology in ADR); CI run 50235564224 green (429 rerun) |
| 2.4 | Backup/restore service (RICHY-BACKUP v1 container) + integrity self-check (8 checks) | Round-trip gate; wrong-passphrase; bit-flip; kill-mid-restore | **DONE (S-006 `75a06bd`, CI 50240447566 green)**: pure-Kotlin core:backup — Argon2id+AES-GCM container with key_check fast rejection, verify-then-apply restore, version refusal; 8 container tests incl. round-trip identity on a real journal + all-bit-flip/truncation gates; integrity self-check = 8 SET-03 checks over real DB (4 tests). App-facing backup/restore UI + SAF file pickers land with 2.5/3.1 settings surfaces |
| 2.5 | Settings surfaces + base-currency setup | Persistence across restart; validation before first account | **DONE (S-007 `f71a824`)**: SettingsRepository (DB settings table — travels with the book), first-run base-currency gate (zero-accounts only, F-006; immutable after first account), BackupService + atomic rebuildFromJournal (one-transaction restore; failure rolls back), SettingsScreen six groups with live previews + SAF backup/restore + explicit destructive confirm + integrity self-check results, FirstRunBaseCurrencyScreen, theme drives Compose immediately; 11 new tests on real SQLite (persistence-reload, gate, orthogonality, export completeness, round-trip identity, container round-trip, failed-restore rollback); repo total 143/0. On-device SAF round-trip + biometric enrolment + PIN setup UI = device/Track-3 work |
| 2.6 | **No-network enforcement:** CI manifest diff against the permission matrix + no-socket egress test | CI red if any permission/network path appears | **DONE (S-007 `b1ab1a5`, CI run 50254994590 all-green)**: the CI audit now gates the BUILT artifacts — merged debug+release manifests (no network/privacy permission), the real APK permission set via aapt2 against the approved matrix (USE_BIOMETIC/USE_FINGERPRINT/own signature-permission only), full debug+release dependency graphs scanned for network/telemetry artifacts (none), main-source scan (no java.net/okhttp/ConnectivityManager imports); + NoEgressTest (3 unit tests: structural source scan, manifest posture, OS-guarantee documentation). Local verification: merged release manifest clean; aapt2 dump on the real APK matches the matrix |
| 2.7 | **Live database at-rest encryption (explicit gap):** encrypt the live database at rest with full lifecycle handling + tests; on-device measurement stays OPEN | SQLite never plaintext at rest; wrong-key/tamper/kill/restart tests green; beta gated on it | **DONE at the JVM level (S-008 `ab1528e` + S-009 audit fixes `68a9b57`; CI runs 50256446193 → 50300018106 green):** Candidate B demoted by threat model (plaintext+WAL residue after force-kill — ADR-0003 Rev.1) and REPLACED by **SQLCipher 4.22.0 page-level encryption** wired through SQLDelight's `AndroidSqliteDriver(SupportOpenHelperFactory)`: unique 256-bit CSPRNG key per book wrapped by an Android Keystore key (StrongBox when available) in `DatabaseKeyManager`; backup passphrase key stays separate/portable. Legacy plaintext migration rewritten (detect SQLite magic header → copy at distinct `.enc` path in one transaction → per-table row parity → atomic swap; failure leaves plaintext untouched + retryable). Instrumented suite exists (ciphertext bytes, canary absence, wrapped-blob, round-trip, wrong-key-refusal) — **compiled but NOT executed on hardware; that gate + abrupt process-death checks + on-device performance remain OPEN (owner device)**. `EncryptedDatabase` (S-007 `b3beecc`) remains the hardened container engine for backup-at-rest |

## Track 3 — Features (order matters; UI after engine)

| # | Task | Verification |
| --- | --- | --- |
| 3.1 | Accounts hub: create (INR), opening balances (E8), archive; close rule (E31) | E2E J1 completes |
| 3.2 | Entry sheet: income/expense/transfer + keypad; drafts survive death | ≤ 3 taps task test (NFR-02) |
| 3.3 | Splits, edit (void+repost), void with reason, refunds (incl. caps) | E2E mirrors E7/E10/E11/E16–E18 | **S-016 ADDITION — PUSHED (app `4be0f2d`):** the "edit" half — void + repost: `entryForRepost` journal-truth prefill (EntryDraft convention: primary = money place, secondary = category / transfer "To"), EntrySheet prefill, TxnDetailSheet "Void & repost" (reason still required), death-safe hosting, `RepostDraftTest` 6 (incl. full void→repost journey and split-refusal). Splits posting + void-with-reason from S-009. **Refunds remain D-REFUND-1 owner-blocked (not started).** OPEN: connected Compose journey + device/VLM gates |
| 3.4 | Payees, categories/tags + merge/rename history | Merge/rename tests | **DONE at repo/service level (S-013; pushed at S-017 as part of `4be0f2d` chain):** categories-as-accounts CRUD (rename/archive/reorder/hierarchy, per-name idempotent seed), merge = view-level folding (ADR-0004; aggregate-parity tests), `PostMetadata` payee/tag capture atomic with post, FTS consistency suite; UI: picker/payee/tags/category-manager/ledger-filter. OPEN: Compose connected tests + device/VLM gates; full P1 payee directory stays P1 |
| 3.5 | Recurring rules + pending confirmations (run-book semantics) | Month-edge clamp + retry/crash tests (P10 port) |
| 3.6 | Ledger views + running balances + filters | 60 fps @ 10k rows; property: balances match engine |
| 3.7 | Global search (FTS, contentless population strategy) | ≤ 100 ms first results (NFR-03) | **DONE at JVM level (S-010/S-011):** FTS5 population atomic with journal post (`db5e9f9`), sanitized MATCH, upgrade backfill `ensureSearchIndexBackfilled` at open + lifecycle suite + 10k JVM benchmark (`afcb3b6`/`4c72491`); `Fts5AvailabilityInstrumentedTest` compiles — device execution + NFR-03 reference-device measurement stay OPEN || 3.8 | Dashboard (net worth at book value, month summary, market-view disclosure) | Snapshot == engine-derived; ≤ 200 ms | **DONE at JVM level (S-009 `548d1d1`):** net worth/assets/liabilities/month flows/recent entries all journal-derived; hardware ≤200 ms measurement OPEN |
| 3.9 | CSV export + share | Export→import round-trip gate | **S-015 ADDITION (LOCAL ONLY, unpushed):** schema v3 — posting-grain categories (multi-category splits preserved exactly), U+001F tag separator with central name-safety validation, logical row counts, and the Ledger filtered-view export ("Export view as CSV"). 300/0 local suite. The S-014 line below describes the pushed state. **DONE at JVM + UI-wiring level (S-014, app `7b6f462`):** explicit CSV contract v2 (app `docs/features/CSV_EXPORT_CONTRACT.md`) — 16 posting-grain columns incl. category/payee/tags/reverses, RFC-4180/UTF-8/CRLF/integer-minor-units/locale-independent; Settings → Data export button (SAF + rows/bytes completion summary); 12-test regression suite incl. 10k-entry export 1091 ms JVM (< 5 s). **Import intentionally NOT implemented (D-CSVIMPORT-1 owner-pending)** — the old round-trip gate stays blocked on that decision (recorded, not silently dropped). Device export timing + share-sheet integration OPEN |

## Track 4 — Hardening and release

| # | Task | Verification |
| --- | --- | --- |
| 4.1 | Security pass (bypass, tamper, licence forgery, nonce discipline) | `SECURITY_ARCHITECTURE.md` § 9 suite |
| 4.2 | Performance pass on the named device matrix | All P-01..P-13 budgets |
| 4.3 | Full QA matrix (offline airplane-mode, permission/egress audits, accessibility, update-install) | MVP gates 1–8 (`../product/MVP_SCOPE.md`) |
| 4.4 | Release: CI signing, checksums, GitHub Releases beta channel | `RELEASE_ENGINEERING.md` checklist |
| 4.5 | Post-MVP tracks (P1/P2 features) | Feature docs' acceptance criteria per phase |

## Standing rules for the development repository

1. Commits authored with the owner's identity (D-003); conventional
   commits; small reviewable diffs.
2. The planning repository remains the permanent project memory — update
   `PROJECT_STATE.md`/`HANDOFF.md` here at every milestone.
3. `python3 scripts/verification/run_all.py` stays green in this
   repository whenever accounting documents change; the development
   suite must reproduce its output.
4. No secrets, no signing keys, no tokens in either repository, ever.
