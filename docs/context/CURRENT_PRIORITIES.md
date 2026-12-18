# CURRENT_PRIORITIES.md

> Ordered priorities right now. Updated at every checkpoint. Pair with
> `docs/context/PENDING_DECISIONS.md` — nothing listed as "owner decision"
> there may be decided by an agent.

## S-014 (2026-12-18) — backup/restore metadata parity + CSV contract (CLOSED)

Per the S-014 master directive; all three workstreams landed in app
commit `7b6f462` (local baseline 276/0, all static gates green):

1. **Workstream A (done):** payload v1.1 metadata extension + atomic
   metadata restore; two real defects fixed (unstable merge-marker ids;
   repeated-restore trigger collision); round-trip/FTS-parity/
   idempotency/failure/v1-compat/container tests green; table
   inventory documented in the app repo.
2. **Workstream B (done):** CSV contract v2 documented; exporter
   extended with metadata columns; Settings UI wiring with SAF +
   completion summary; 12-test regression suite incl. RFC-4180
   escaping and 10k perf (1091 ms JVM).
3. **Workstream C (done to the environment's honest limit):** no
   emulator/device/KVM/capture path (re-probed); UI journeys
   compiled-only, labelled as such; no fabricated screenshots or VLM
   claims.
4. **Import stays unimplemented** (D-CSVIMPORT-1 owner-pending).

## S-015 priorities (next session)

1. **Device gates (owner hardware) — THE EXACT NEXT TASK:**
   `./gradlew :app:connectedDebugAndroidTest` (S-013 + S-014
   journeys), SQLCipher/FTS5 instrumented suite, SAF backup/restore
   round trip, CSV export timing on device, screenshot/motion capture
   for VLM review (protocol: `docs/qa/VLM_VISUAL_QA_S011.md`).
2. If hardware still unavailable: Track 3.5 recurring UI hardening or
   entry-edit (void+repost) journey polish (both JVM-testable).
3. Standing: keep CI green on every push; rotate the chat-exposed
   credential (owner); D-REFUND-1 / D-CSVIMPORT-1 / FOMO identity /
   D-007/D-014 ratification / signing key remain owner-pending.

## 0 — Housekeeping (standing)

- Rotate the chat-exposed credential (owner; the S-014 push credential
  was also shared in chat and must be rotated like every predecessor).
- Hardware gates OPEN: instrumented SQLCipher/lock/SAF suites,
  P-06/P-01 measurements, Compose connected tests, VLM capture.
