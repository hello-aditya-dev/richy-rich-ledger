# OFFLINE_FIRST_ARCHITECTURE.md

> Richy Rich is offline-first by principle and by construction. This
> document resolves the Phase 0.1 finding F-009: the v1 foundation promised
> an app that "cannot phone home" (no INTERNET permission) while also
> planning in-app Pro payments, crash-report upload, cloud backup, FX-rate
> lookups and an in-app update check — **impossible together**, because
> `android.permission.INTERNET` is a *normal install-time* permission: the
> manifest either declares it (the app can always communicate) or it does
> not (no code path can ever communicate). It cannot be "requested when a
> feature needs it". The two coherent designs were compared and one was
> selected.

## 1. The accurate permission model (stated plainly)

- `INTERNET` is granted **at install time, automatically and permanently**
  if declared. There is no runtime prompt and no revocation.
- Declaring it means every line of code in the app *could* send data; the
  user's guarantee then rests on code review and the app's own behaviour,
  not on the operating system.
- **Not** declaring it is the only way an app can truthfully claim "this
  software cannot transmit your data" — a claim any user can verify
  themselves from the APK manifest.

## 2. The two coherent designs

### Option A — strictly local (no INTERNET permission) — SELECTED for MVP

| Need | How it is met without any network capability |
| --- | --- |
| Pro purchase | Browser checkout (deep link to the website) + **offline-verified signed licence key** typed or scanned back in (`PAYMENT_AND_ENTITLEMENT_ARCHITECTURE.md`) |
| Entitlement restoration / reinstall | Licence travels in backups; the website re-issues for a known order id |
| Crash reporting | **Dropped for MVP** (was opt-in P3 anyway); replaced by user-initiated diagnostics export via the share sheet, which uses no permission |
| Cloud backup (P2/Pro) | The app writes the encrypted backup file; **the user's own cloud app uploads it** via the system share sheet — the app itself never transmits |
| Automatic FX rates (P3) | Manual rate entry (Free, P1) remains; automatic lookup is deferred until/unless Option B is chosen |
| Update checks | "Check for updates" deep-links to the website's download page in the browser; published SHA-256 checksums; the app itself never downloads |
| Sync (future) | Out of scope — any future sync requires Option B and its own security/cost assessment (D-011 gate) |

### Option B — offline-first app with declared INTERNET

| Aspect | Reality |
| --- | --- |
| Payments, in-app update checks, FX lookups, crash upload, future sync | All possible in-app |
| The privacy claim | Becomes "we do not send your data" — **a promise about behaviour, not capability**; unprovable to a sceptical user |
| Attack surface | Every dependency ships with network access; a supply-chain compromise can exfiltrate |
| Complexity | Payment SDKs, TLS pinning, a real backend sooner, more permissions to audit |

### Decision — Option A, with a documented re-decision gate

**Recommendation (Phase 0.1 audit, proposed for owner ratification):
Option A for the MVP and the foreseeable roadmap.** Rationale: the
strongest differentiator of this product is a **verifiable** privacy
guarantee ("the app cannot phone home — check the manifest"), every
planned feature through P2 has an honest no-network path (table above),
and Option A keeps the MVP's infrastructure cost and attack surface at
zero. The only capability that genuinely requires Option B is
multi-device **synchronisation** (D-011) — already gated behind its own
assessment, and if ever approved it ships as a **major, clearly messaged
update** where the new permission is visible to users, with the
migration path documented in `SYNCHRONISATION_PLAN.md`.

## 3. What the selected architecture means concretely

1. **Zero network permissions** for the core app — not "works offline" but
   *cannot phone home*. Verifiable in the manifest and by the
   permission-audit test.
2. **Every feature is local:** accounts, entries, ledger, search,
   analytics, budgets, export, backup — airplane mode is the default
   universe of the product.
3. **No fake states:** no spinners pretending to load, no "syncing…"
   copy, no pull-to-refresh theatre (`../design/INTERACTION_SPECIFICATION.md`
   § 7).
4. **Local scheduling:** recurring materialisation, backup reminders and
   goal pacing use the OS scheduler (WorkManager), which fires without
   any network.
5. **Browser handoffs are honest:** when an action needs the web (buying
   Pro, checking updates), the app opens the browser with a clear
   explanation and receives nothing back except what the user pastes or
   scans (a signature-verified licence).

## 4. Permissions matrix (the complete, honest list)

| Permission | Type | Why | Opt-out |
| --- | --- | --- | --- |
| *(none)* | — | Install, ledger, entry, search, analytics, export, backup, restore — all core functions | — |
| Camera (runtime) | Runtime | Optional: scan a licence QR | Never asked unless the user taps "scan"; typing always works |
| Notifications (runtime) | Runtime | Backup reminders, recurring confirmations | Off by default per channel |
| *(never requested)* | — | INTERNET, SMS, contacts, storage, accessibility, device admin — **never**, in any release that keeps Option A | — |

Background restrictions: the app holds **no wakelocks**; the only
background work is user-scheduled (WorkManager: recurring materialisation
check, scheduled backups) — no network is needed or attempted by any of
it.

## 5. Data egress table (what leaves the device, when, why, how to disable)

| Data | Leaves? | When | Why | Disable |
| --- | --- | --- | --- | --- |
| Ledger, accounts, postings | Never | — | — | — |
| Backups | Only by the user's own action (share sheet/export) | When the user exports or shares a backup file | The user owns the file | Don't export/share |
| Diagnostics | Only by the user's own action | User-initiated bug-report export | Support | Don't export |
| Licence key | Enters the device; never leaves it | — | — | — |
| Crash data | **No** (crash reporting dropped from the MVP) | — | — | — |

## 6. Testing this architecture

- **Airplane-mode install → backup → restore → export** is a release gate
  (`../product/MVP_SCOPE.md` gate 3; `../engineering/TESTING_STRATEGY.md`).
- **Permission audit:** a CI diff of the merged manifest against the
  matrix above — any new permission fails the build.
- **Egress audit:** a CI/network test asserting no socket is ever opened
  (trivially true with no INTERNET permission, but the test documents the
  intent and catches dependency drift).

## 7. What sync would change (and why it is not now)

Cloud synchronisation remains a future, paid, opt-in capability with its
own security and cost assessment (D-011); selecting Option B for sync
would be an explicit, owner-approved major update that adds the INTERNET
permission visibly — never a silent change. The MVP schema stays
sync-compatible (guids, idempotency keys, append-only journal) without
carrying any sync code (`SYNCHRONISATION_PLAN.md`).
