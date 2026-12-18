# VLM Visual QA — S-011 Status

> Honest status record per the S-011 master prompt § 6. No VLM review was
> fabricated; no screenshot was claimed that was not captured.

## Environment capability audit (performed 2026-12-18, S-011)

- **Server-side VLM: AVAILABLE and VERIFIED** — the `z-ai vision` CLI
  (ZAI server-side vision model) was probed with a synthetic image and
  correctly read embedded text. Prompts, images and findings flow
  through it as designed.
- **Screen-capture path: NOT AVAILABLE in this environment** — the
  sandbox is JVM-only (no Android emulator, no AVD/system images, no
  attached device). App screenshots require an emulator or physical
  device; CI likewise runs only JVM unit/static jobs. **Therefore zero
  product screenshots exist to review, and zero were submitted to the
> VLM.** This is a capture-pipeline gap, not a VLM gap.
- No real user financial data, PINs, tokens or keys were sent to any
  VLM service (none existed to send).

## What S-011 actually verified (non-visual)

- FTS5 search correctness at JVM level: backfill, atomicity, restore
  parity, hostile-input safety, 10k-corpus benchmark (see session log
  S-011 entries; app `afcb3b6`/`4c72491`).
- Static gates: 226 unit tests / 0 failures; ktlint + detekt clean;
  no-network manifest/APK audit green in CI.
- Instrumented SQLCipher FTS5 gate COMPILES but is not executed here
  (hardware gate, OPEN).

## The per-screen VLM QA protocol (ready to execute on hardware)

When an emulator or device is available (owner action or a future
CI-with-emulator change), run per screen family and state:

1. Capture light + dark themes; empty/populated/error/validation/
   destructive-confirmation states; IME-open; narrow viewport; ≥1.3×
   font scale. Use deterministic synthetic fixtures ONLY.
2. `z-ai vision -p "<checklist>" -i <screenshot.png> -o <finding.json>`
   with the concrete checklist: hierarchy, spacing, alignment, clipping,
   readability, contrast, touch affordances, semantic clarity, platform
   fit — require issue locations and severities.
3. For motion: capture a frame sequence or screen recording and send
   sampled frames with timestamps; check continuity, stability,
   easing impression, collisions, gesture feedback.
4. Record each finding in this file (screen ID, artifact, prompt,
   finding by severity, repro, fix commit, re-review). Cross-check
   with Compose UI tests and accessibility scans — VLM findings are
   perceptual input, not the only gate.
5. No false all-clear: an issue stays open until fixed and re-reviewed.

Screen families requiring coverage (from the S-011 prompt § 5):
welcome/onboarding/currency/first-account/PIN/biometric; dashboard;
accounts list/detail/history; entry + split entry; ledger/filters/
search; transaction detail/void; recurring; category/tag/payee
management; insights; settings/security/data/backup/restore; all
empty/loading/locked/first-use states.

## Open issues

- **VLM_VISUAL_QA_S011: NOT EXECUTED** — no captures exist in this
  environment. Remains OPEN until hardware/emulator capture is
  available. No screen or motion finding can be claimed until then.
