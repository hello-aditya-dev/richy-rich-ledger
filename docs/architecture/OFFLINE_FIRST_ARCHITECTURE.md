# OFFLINE_FIRST_ARCHITECTURE.md

> Richy Rich is offline-first by principle and by construction: **the
> network does not exist** as far as the core product is concerned. This
> document defines what that means concretely and how it is kept honest.

## 1. What offline-first means here

1. **Zero network permissions are requested** for the core app — not
   "works offline" but *cannot phone home* (until the separately assessed
   Pro cloud features exist, which would be opt-in and visibly marked).
2. **Every feature is local:** accounts, entries, ledger, search,
   analytics, budgets, export, backup — airplane-mode is the default
   universe of the product.
3. **No fake states:** no spinners pretending to load, no "syncing…"
   copy, no pull-to-refresh theatre for local data
   (`../design/INTERACTION_SPECIFICATION.md` § 7).
4. **Local scheduling:** recurring materialisation, backup reminders and
   goal pacing use the OS scheduler (WorkManager), which fires without the
   network.

## 2. Why this is the right call

- **Privacy:** a ledger that cannot send data cannot leak it (the strongest
  privacy architecture is no radio).
- **Reliability:** the user's books work on a flight, in a basement, on a
  dead SIM, forever.
- **Cost:** zero server infrastructure for the entire free product
  (`../business/BUSINESS_MODEL.md` cost structure).
- **Trust:** the app's claims and its behaviour match exactly.

## 3. The honest exceptions (all user-initiated, all optional)

| Action | Network | Nature |
| --- | --- | --- |
| Pro purchase | Yes | Explicit payment flow, user-initiated |
| Crash report upload | Yes | Strictly opt-in, anonymised |
| Cloud backup (post-MVP, Pro) | Yes | Opt-in, E2EE, separately assessed |
| Automatic FX rates (P3, Pro) | Yes | Optional; manual rates always available offline |

Each exception is individually toggleable and visually marked when active
(no global "connected" concept).

## 4. Design consequences

- **Time:** all timestamps are UTC in storage, formatted locally; the
  scheduler computes run times without server truth.
- **Testing:** an airplane-mode test suite runs the full product script on
  a fresh install (`../engineering/TESTING_STRATEGY.md`) — it is a release
  gate (MVP_SCOPE).
- **Copy:** no wording anywhere implies cloud ("saved" means saved on the
  device; "backup" produces a file the user owns).

## 5. What sync would change (and why it is not now)

Cloud synchronisation is a future, paid, opt-in capability with its own
security and cost assessment (`SYNCHRONISATION_PLAN.md`); the MVP schema is
sync-compatible (guids, idempotency keys, append-only journal) without
carrying any sync code.
