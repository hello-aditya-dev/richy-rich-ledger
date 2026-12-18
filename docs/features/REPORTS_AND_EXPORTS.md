# REPORTS_AND_EXPORTS.md

> Feature specification: reports and exports. Priority P0 CSV (Free) · P2
> PDF/reports (Pro). Personas: Mihir (spreadsheets) most.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Data locked in an app is data held hostage; users demand ownership |
| Value proposition | The ledger, faithfully yours — CSV always free, PDF and rich reports in Pro |
| Complexity | Medium |
| Risks | Export fidelity; CSV variance across consumer tools; large exports |
| Dependencies | Ledger filters, reporting engine, share-sheet integration |
| Testing | Round-trip export→import identity; checksums of exported ledger vs DB |

## Exports (P0, Free — a right, not a feature)

- **CSV of any filtered ledger view** — the export is exactly what the
  filter shows, with columns: date, type, account, category, payee, note,
  amount (signed), balance, currency.
- **Full-journal export** from settings: complete data (accounts, entries,
  tags, payees) for user ownership — this doubles as the data-freedom
  guarantee in `../business/MONETISATION.md`.
- Export runs offline, streamed, with a completion summary (row count,
  file size) and never truncated.

## Reports (P2, Pro)

- Period statements (opening balance, flows, closing balance) per account or
  consolidated; monthly and annual registers.
- PDF rendering of statements and filtered views; clean, print-quality
  typography with the product's visual identity.

## Integrity rules

- Export fidelity is tested by checksum: exported values must equal
  ledger-derived values for the same query (MVP gate 7 in
  `../product/MVP_SCOPE.md`).
- Import (P1, Free) uses explicit column mapping with preview; import never
  partially commits (all-or-nothing) and validates against the same rules as
  manual entry.

## Acceptance criteria

1. Export → fresh install → import reproduces identical balances (round-trip
   gate).
2. Filtered export equals filtered view byte-for-byte in content terms.
3. 10k-entry export completes in ≤ 5 s with accurate row count.
