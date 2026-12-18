# VLM Visual QA — S-012 Status

> Honest status per S-012 prompt § 3 Sprint 4. Nothing fabricated.

## Environment re-probe (performed 2026-12-18, S-012)

- **VLM capability: still AVAILABLE** — `z-ai vision` CLI verified in
  S-011 (probe image correctly read); unchanged.
- **Capture path: still ABSENT** — re-probed this session: no emulator
  binary, no adb, no system-images, no AVD, and **no /dev/kvm** (a
  hardware virtualization device; Android emulators cannot run without
  it on x86 hosts). Installing SDK emulator packages would not help
  without KVM. No physical device is attached. Therefore **zero product
  screenshots/recordings exist, zero were reviewed, and none will be
  claimed.**
- No user data, PINs, passphrases, keys or tokens have been sent to the
  VLM (none existed to send).

## What S-012 verified non-visually

- Guided onboarding journey (app `7d4a8d6` + lint repair `1c1cac8`,
  CI all-jobs success run 50348111463): persisted step cursor with
  resume-after-process-death test coverage, required base-currency
  gate, PIN create/confirm validation, honest BiometricManager
  branches, auto-lock selection — 10 ViewModel tests on the real
  JournalRepository-backed settings. Suite 237 / 0; ktlint, detekt,
  Android lintDebug all clean.
- Remaining OPEN: Compose UI tests per onboarding step, TalkBack
  pass, VLM screenshot + motion review — all blocked on capture
  hardware (owner device or a KVM-capable CI runner).

## Owner action required

Attach a device (USB debugging) or provide a KVM-capable runner, then
execute the protocol in `docs/qa/VLM_VISUAL_QA_S011.md` — capture
each screen family in light/dark, representative states, IME-open,
narrow viewport, ≥1.3× font scale; submit to `z-ai vision` with the
concrete review prompts; record findings with severity + region, fix,
re-capture. Deterministic synthetic fixtures only.
