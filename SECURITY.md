# Security Policy

## Supported scope

This repository currently contains **planning documentation only** — no
application code, no backend, no credentials and no user data. The only
executable artefact is `scripts/check_docs.py`, a read-only documentation
integrity checker that runs in CI. This policy will be extended when the
application repository is created.

## Reporting a vulnerability

If you discover a security issue in this repository (for example an
accidentally committed secret, or a flaw in the CI workflow):

1. Use GitHub's **private vulnerability reporting** on this repository
   (Security tab → "Report a vulnerability"). This is enabled.
2. Do **not** open a public issue for anything security-sensitive.
3. If a secret or token has been exposed anywhere in the history, report it
   immediately so it can be rotated and the history cleaned.

If you find a security weakness in the *planned* architecture, open an issue
labelled `architecture` describing the concern; it will be folded into
`docs/architecture/SECURITY_ARCHITECTURE.md`.

## Security rules for contributors and AI sessions (absolute)

These rules come from the Master Project Foundation Directive and are not
negotiable:

- Never expose GitHub tokens or other credentials.
- Never commit tokens, API keys or passwords.
- Never place credentials in Markdown, commit messages, Git remote URLs or
  logs.
- Never commit `.env` files containing secrets.
- Never commit Android signing keys (`.jks`/`.keystore`) or signing passwords.
- Never store private personal information in this public repository.

Secret scanning and secret-scanning push protection are enabled on this
repository; the CI documentation check additionally scans all tracked files
for secret-shaped patterns on every push.

## Planned product security direction (summary)

The Richy Rich application itself will handle sensitive financial records.
The security posture is defined in
`docs/architecture/SECURITY_ARCHITECTURE.md`
and includes local data encryption, Android Keystore key management,
biometric app locking, encrypted backups, and a strict prohibition on
requesting banking credentials, UPI PINs or OTPs. Privacy-by-design details
and Indian DPDP Act alignment are covered in
`docs/business/LEGAL_AND_COMPLIANCE.md`.
