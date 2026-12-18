# SETTINGS.md

> Feature specification: settings. Priority P0 · MVP · Free. Personas: all
> (Dev most — themes and feel).

## Summary spec

| Field | Value |
| --- | --- |
| User problem | One-size defaults never fit: currencies, formats, themes, haptics are personal |
| Value proposition | A calm, trustworthy control room for the product's behaviour |
| Complexity | Low-Medium |
| Risks | Settings sprawl; destructive actions without clarity |
| Dependencies | All modules expose their preferences here |
| Testing | Persistence across restarts; destructive-action confirmations; format previews |

## Structure (information architecture)

1. **Profile of the ledger:** base currency, locale formats (date/number
   previews live in the row), first day of week.
2. **Appearance:** dark/light/system theme; typography scale; haptics on/
   off/minimum.
3. **Security:** app lock, biometrics, auto-lock timeout; security status
   card (`SECURITY_AND_PRIVACY.md`).
4. **Data:** backup now, automatic backup schedule, restore, integrity
   self-check, full export, import (P1).
5. **Behaviour:** duplicate-detection prompt, category auto-suggestion,
   pending-entry confirmations.
6. **About:** version, licences of third-party libraries, changelog,
   contact.

## Rules

- Every destructive action (restore over existing data) requires explicit
  confirmation naming the consequence.
- Every format setting shows a live preview in its row.
- Settings never hide core data paths: restore and export sit one screen
  from the root.
- The screen renders the same trust-quiet visual language as the rest of
  the app — settings are a product surface, not a dumping ground.

## Acceptance criteria

1. All settings persist across restart and backup/restore.
2. Restore warns explicitly and applies atomically (no partial state).
3. No setting can violate an accounting invariant (settings are orthogonal
   to the journal).
