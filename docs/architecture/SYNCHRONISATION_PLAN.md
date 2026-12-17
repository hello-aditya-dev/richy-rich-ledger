# SYNCHRONISATION_PLAN.md

> Cloud synchronisation is **not in the MVP and not committed to** — it is
> a future, paid, opt-in capability that requires a separate cost and
> security assessment (D-011, pending decision 6). This document frames that
> assessment so the MVP does not preclude the option.

## 1. Why not now

- The product's promise is privacy and local ownership; sync adds the only
  surface where data can leave the device — it must earn its place.
- Sync carries permanent infrastructure cost (see lifetime-plan caution,
  `../business/MONETISATION.md`), which a one-time ₹999 purchase would
  subsidise indefinitely — economically dangerous without analysis.
- A solo developer's first release has higher-value gaps than sync.

## 2. What the MVP already does to stay sync-ready

- Every entry has a client **guid + idempotency key** (E14).
- The journal is **append-only** — the ideal shape for replication.
- Reference data (payees/tags) merges by name; metadata conflicts never
  touch money.
- The repository interface (`API_ARCHITECTURE.md` § 1) is the seam where a
  sync engine would attach — nothing above it would change.

## 3. The candidate design (if approved later)

- **Model:** append-only journal replication between devices + server.
- **Privacy target:** **end-to-end encryption** — the server stores
  ciphertext it cannot read; keys derived from the user's backup
  passphrase (same trust model as local backups).
- **Conflict policy:** journal entries never conflict (append-only, guid
  identity); the unit of conflict is metadata only (payee/tag merges).
- **Cost drivers:** server type + storage + traffic per user — the
  assessment must price a realistic user base and cap it.

## 4. Assessment gate (checklist before any commitment)

1. **Security review:** threat model including the server operator as an
   adversary; key recovery UX (a lost passphrase must not mean lost
   devices' history silently).
2. **Cost model:** per-user monthly cost at 1k/10k/100k users vs the Pro
   price; lifetime-plan exposure quantified.
3. **Regulatory review:** DPDP obligations when acting as a Data Fiduciary
   processing personal data in India (`../business/LEGAL_AND_COMPLIANCE.md`).
4. **User value validation:** measured demand from real users before
   building.

## 5. Interim alternatives (already in the product)

- Backup → restore on a new device (manual but complete).
- Export → import for partial moves.

Sync approval requires the owner's explicit decision after the assessment
gate passes (pending decision 6 in `docs/context/PENDING_DECISIONS.md`).
