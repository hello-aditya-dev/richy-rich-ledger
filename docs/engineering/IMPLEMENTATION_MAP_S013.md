# Implementation Map — S-013 (categories, tags, payee capture)

Written before substantial code changes, per the S-013 protocol § 8
Phase A. Facts verified against source at app `1c1cac8`, not inferred
from docs.

## What already exists (reuse, do not duplicate)

| Area | Fact | Source |
| --- | --- | --- |
| Category storage | Categories ARE accounts (`type IN ('income','expense')`) with `parent_id`, `sort_order`, `archived_at` on the same table | `account.sq` |
| Category assignment | The secondary posting account on income/expense entries (`EntryDraft.secondaryAccount`); postings are immutable (INV-7, DB triggers) | `BookService.postEntry`, `posting.sq` |
| Starter seeding | `BookViewModel.ensureDefaultCategories` seeds `Expenses:*`/`Income:*` per-name with `runCatching` (dupes swallowed), gated on "no expense accounts yet" | `BookViewModel.kt:245` |
| Payee column | `txn.payee_id` exists in the schema but `JournalRepository.post` hardcodes `payee_id = null` | `txn.sq`, `JournalRepository.kt` |
| Tag tables | `tag(id,name UNIQUE)` + `txn_tag(txn_id,tag_id, PK pair)` exist; no repository writes anywhere | `tag.sq` |
| Search index | Contentless FTS5 `search_index(txn_id,note,payee,category,tag)`; category = posting account names joined; payee/tag inserted as `""`; delete needs exact old values (`deleteIndexRow`); atomic rebuild exists (`rebuildSearchIndex`, `ensureSearchIndexBackfilled`) | `search_index.sq`, `JournalRepository.kt` |
| Migrations | None in use (create-only schema; restore = wipe + journal rebuild). Backup export is name/type/currency only — restore does not reconstruct tags/payees/merges today (existing limitation, documented, not silently changed) | `JournalRepository.rebuildFromJournal` |
| Entry UI | `EntrySheet`: amount-first, segmented type, dropdown pickers fed by `BookViewModel.categoryAccounts()` (no type awareness, no search, no recents) | `EntrySheet.kt` |
| Ledger | `BookViewModel.state.ledger` from `JournalRepository.ledger()`; no filters | `BookViewModel.kt` |
| Free column | `account.subtype` is never written for real accounts (always null) — safe carrier for merge mapping without a migration | `account.sq`, grep |

## Design decisions (recorded as ADR-0004 in the app repo)

1. **Merge = view-level folding.** Reclassification would need new journal
   entries (changing transaction counts) or posting edits (forbidden by
   INV-7). Folding maps archived source → target at query/report/filter
   level via `subtype = 'merged_into:<id>'` + `archived_at` set;
   reversible, journal untouched, aggregates identical by construction.
2. **Payee/tags ride the atomic post transaction** via a `PostMetadata`
   parameter on `JournalRepository.post` (get-or-create with
   trim + Kotlin-casefold dedupe; SQLite UNIQUE is BINARY and NOCASE is
   ASCII-only, so normalization happens in Kotlin). Journal
   `payloadOf` (idempotency) stays date/type/postings-only — metadata is
   not journal identity; a retry with different tags replays the same
   entry (documented behavior).
3. **FTS on rename:** rename reindexes affected index rows via the
   contentless delete (exact old values) + reinsert with new values.

## Vertical slice order

1. Repository: category ops + validation + idempotent `ensureDefaultCategories` + tests
2. Repository: `PostMetadata` (payee + tags, atomic) + tag ops + FTS text/reindex + tests
3. ViewModel/UI: category management screen (More entry), entry picker (type-aware, recent-first, searchable, ≤ 2 levels), tag chips, payee field, ledger filters
4. Gates + docs; Compose UI tests compiled (no device in sandbox — OPEN)
