# PERFORMANCE_REQUIREMENTS.md

> Measurable performance budgets (NFR-01..04 expanded), the benchmark plan
> that enforces them, and the profiling loop. Budgets are measured on the
> **low-end reference device** (`DEVELOPMENT_PREREQUISITES.md` device
> matrix) unless stated otherwise.

## Budgets

| ID | Metric | Budget | Test |
| --- | --- | --- | --- |
| P-01 | Cold start to ledger-ready | ≤ 2.0 s | Macrobenchmark, 95th percentile over 20 runs |
| P-02 | Warm start | ≤ 800 ms | Macrobenchmark |
| P-03 | Time to record a simple entry | ≤ 10 s / ≤ 3 taps (returning user) | Task test + instrumentation |
| P-04 | First search results, 10k entries | ≤ 100 ms | Instrumented FTS benchmark |
| P-05 | Full search results, 10k entries | ≤ 500 ms | Instrumented |
| P-06 | Ledger scroll | 60 fps, zero jank frames > 32 ms over 10k rows | Macrobenchmark list |
| P-07 | Dashboard interactive, 10k entries | ≤ 200 ms | Instrumented |
| P-08 | Month summary chart first frame | ≤ 500 ms | Instrumented |
| P-09 | Export 10k entries to CSV | ≤ 5 s, streamed | Instrumented |
| P-10 | Backup creation (10k entries + attachments) | ≤ 10 s | Instrumented |
| P-11 | Memory, steady state | ≤ 200 MB on low-end reference | Profiler walk |
| P-12 | APK size (target) | ≤ 25 MB baseline before optimisation passes | Build metric |
| P-13 | Battery: idle overnight drain | ≈ 0 (no wakelocks; scheduler only) | Battery Historian walk |

## Data-scale assumptions

- Design point: **10,000 entries** as the everyday scale (heavy users
  tracking ~30/day for a year); stress point: **50,000** with graceful
  degradation (search, ledger and export must remain correct at stress
  scale; budgets may relax ×2).
- Ledger rendering uses windowed queries (paged), never full-journal loads.

## Benchmark plan

- **Macrobenchmark suite** (release variants, never debug) runs P-01/02/06
  in CI nightly and pre-release on the device matrix; regressions block
  release.
- **Instrumented budgets** (P-04..P-10) assert in CI with seeded
  fixture databases (deterministic 10k-entry fixtures committed to the
  development repository).
- **Manual profiler walks** each phase exit: Startup, Allocation and
  Render profilers; findings filed as issues with traces.

## Optimisation principles

1. Correct first, fast second — but the budgets are release gates, not
   wishes.
2. Optimise the hot loops the user actually feels: keypad latency, ledger
   scroll, search-first-frame, dashboard first paint.
3. Prefer data-structure and query fixes over micro-optimisations; cache
   derived values only with explicit invalidation.
4. No background work beyond the user-scheduled backup/reminders.

## Reporting

Performance results per release are recorded in the release notes
(checklist `../engineering/TESTING_STRATEGY.md` § 6 gate 3); a budget that
cannot be met escalates to a documented decision (relax it consciously or
fix it) — never silently.
