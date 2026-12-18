# SEARCH_AND_FILTERS.md

> Feature specification: global search and filters. Priority P0 (Free) ·
> saved filters P2 (Pro). Personas: Mihir most.

## Summary spec

| Field | Value |
| --- | --- |
| User problem | Finding "that ₹2,000 payment to the mechanic in October" means scrolling forever |
| Value proposition | Instant, forgiving retrieval across every field |
| Complexity | Medium |
| Risks | Performance at scale; over-complicated filter UI |
| Dependencies | Full-text indexing, filter pipeline, ledger rendering |
| Testing | ≤ 100 ms first results on 10k entries; filter combination matrix |

## Search (P0)

- **Global search** across: notes, payees, categories and subcategories,
  tags, amounts (exact and near), and dates (natural language like "last
  month", "October").
- Forgiving: typo-tolerant prefix matching on names; amount search supports
  ranges ("2000..3000").
- Results are ledger rows in context (account + date + amount), tappable to
  the entry detail.

## Filters (P0)

- Combinable: account, category, tag, payee, type (income/expense/transfer/
  adjustment), date range, amount range.
- The active filter set is always visible as chips; one tap clears all;
  filter state is shareable with the export button (the export is what you
  see — `REPORTS_AND_EXPORTS.md`).

## Saved filters (P2, Pro)

- Named filter sets ("Freelance project billables", "Household cash") with
  one-tap recall on the dashboard and analytics.

## Performance rules

- Index-backed: FTS over note/payee/category/tag text; amounts and dates
  indexed (`../architecture/DATABASE_SCHEMA.md`).
- First results ≤ 100 ms over 10k entries; full result ≤ 500 ms
  (NFR-03, `../engineering/PERFORMANCE_REQUIREMENTS.md`).

## Acceptance criteria

1. A search target present in the journal is found within the top 5 results
   in a task test of 20 varied queries.
2. Every filter combination renders a non-empty result iff the matching set
   is non-empty (property test).
3. Search and filter work fully offline.
