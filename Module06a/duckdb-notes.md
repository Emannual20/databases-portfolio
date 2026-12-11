# Module 6a — The Analytical Engine (DuckDB)

## Task 1 — Build and convert

`prepare.py` creates ten copies of the 200,000-row Module 5 report, offset by 91 days each: 2,000,000 rows total. A 91-day shift is thirteen complete weeks, so the weekday pattern is preserved. `to_parquet.py` expands the same base data and validates the analytical copy before benchmarking.

The validation reports 2,000,000 rows and a total `part_price` of 21,000,000.00. The SQLite history database is about 13.8 MB and the Parquet file about 1.6 MB on this run. Matching row counts and totals help establish that the comparison is meaningful; the conversion script also checks dates and selected query results.

## Task 2 — The race

The scripts warmed each engine and interleaved five runs. These are the medians on this Windows 11 / Python 3.14.8 / DuckDB 1.5.6 machine; brackets show the min–max spread.

| Query | SQLite median (spread) | DuckDB median (spread) | SQLite / DuckDB |
|---|---:|---:|---:|
| Dashboard | 8,412.5 ms (8,257.6–9,212.0) | 39.8 ms (39.2–49.3) | 211.3× |
| Monthly | 3,100.6 ms (3,056.6–3,183.9) | 46.1 ms (37.1–58.2) | 67.2× |

DuckDB was much faster for these large scans. The speedup is greater than the eight-fold estimate based only on CPU core count: storage layout, vectorized execution, and the amount of data read also matter. The monthly query formats a date for every row, so per-row function work takes a larger share of DuckDB's runtime and reduces the ratio. `date_trunc('month', done_on)` avoids some formatting work. These measurements are specific to this dataset, machine, cache state, and query shape.

A small indexed SQLite lookup is a different workload. Filtering by one `job_id` with a B-tree index can return a handful of rows without scanning two million records. That is where SQLite can beat reading a Parquet file, which has a fixed file and scan setup cost.

## Task 3 — Explain the plan

The captured `EXPLAIN ANALYZE` output is in [`benchmark-results/explain-analyze.txt`](benchmark-results/explain-analyze.txt), with a summary in [`benchmark-results/explain-summary.json`](benchmark-results/explain-summary.json). The monthly plan's `TABLE_SCAN` reads 2,000,000 rows from Parquet and projects only `done_on`, `machine_id`, and `part_price`. The aggregation reduces these to 1,500 month/machine rows. The large scan is the dominant input work; the projection demonstrates column pruning. `EXPLAIN ANALYZE` executes the query and reports actual rows and timings, unlike SQLite's `EXPLAIN QUERY PLAN`, which describes the access strategy.

## Task 4 — Transactional boundary

The in-memory test used seven runs of 1,000 inserts/lookups. Median milliseconds:

| Workload | SQLite | DuckDB |
|---|---:|---:|
| 1,000 individual inserts | 1.8 | 4,998.1 |
| 1,000 repeated inserts with `executemany` | 1.2 | 4,652.6 |
| 1,000 point lookups | 2.9 | 1,901.0 |
| Selective 20-row query | 0.05 | 4.3 |

The results are in [`benchmark-results/boundary-results.json`](benchmark-results/boundary-results.json). Batching did not close the gap for this specific Python API loop. DuckDB's overhead per small statement made it a poor fit here, while it performed well on large aggregates. Because both databases were in memory, this experiment does not measure durable writes, disk behavior, or concurrent clients.

## Task 5 — Workload placement and freshness

Keep transactional ingest, constraints, and mutable operational records in SQLite. Use DuckDB to query a Parquet snapshot for month-end and dashboard aggregates. Build the SQLite and Parquet outputs together from one source snapshot, check counts, date bounds, totals, and selected results, then publish the new snapshot. A nightly refresh is a reasonable starting point for month-end reporting; the report should show its snapshot time, and urgent reports should query a fresher source. This introduces duplicated storage, refresh work, monitoring, and an explicit staleness window, but keeps analytical scans away from the operational workload.

## Pod discussion — personal guide / peer-review preparation

Jo Marie explained the difference between SQLite and DuckDB, and that the pod discussion was the source of the main takeaways. A useful peer-review point is that an engine should be chosen for its access pattern: DuckDB for large scans and aggregates, SQLite for frequent small writes and point access. We struggled as a pod in separating the effect of columnar storage and vectorized execution from CPU core count, and explaining why the monthly speedup is smaller.