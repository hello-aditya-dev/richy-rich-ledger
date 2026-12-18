# CATEGORIES_AND_TAGS.md

> Feature specification: categories, subcategories and tags. Priority P0 ·
> MVP · Free. Personas: Fatima (tags for projects) most.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | "Where did my money go?" needs a vocabulary that fits the user's life, not a fixed list |
| Value proposition | Categories for structure, tags for the messiness of real life |
| Complexity | Medium |
| Risks | Migration/merge semantics losing history; over-categorisation friction |
| Dependencies | Chart of accounts (D-012), reporting queries |
| Testing | Merge/rename history preservation; category report integrity |

## Categories (as accounts — D-012)

- Income/expense **categories are accounts** in the chart of accounts,
  optionally hierarchical (subcategory = child account). This makes
  category reports journal-derived and correct by construction.
- Ships with a sensible INR-life starter set (Groceries, Rent, Transport,
  Eating out, Utilities, Salary, Freelance …), fully editable.
- **Rename** is safe. **Merge** re-parents history via journal
  reclassification entries (or view-level folding — final choice during
  Phase 3 design, see `../architecture/DATABASE_SCHEMA.md`), and the
  decision log records the trade-off. In either case, **history is never
  lost**.

## Tags

- Free-form, many per transaction; a tag is a lightweight lens (a project,
  a trip, "reimbursable"), never an accounting account.
- Tag reports join through postings; tags never affect balances.

## Payees (companion directory)

- Payee/merchant field with autocomplete, per-payee history (P1); payees
  are plain data — no scraping, no merchant databases, privacy by design.

## UI/UX requirements

- Category picker: recent-first, searchable, two levels deep maximum on the
  entry path.
- Tag chips autocomplete with user's own vocabulary only.
- Category management is a calm settings surface, not an everyday screen.

## Acceptance criteria

1. Renaming a category preserves all history and reports.
2. Merging two categories produces identical aggregate history as if entries
   had used the target category (verified by report comparison test).
3. A transaction can carry multiple tags; tag reports balance against the
   ledger.
