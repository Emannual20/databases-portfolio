# Module 6a — The Analytical Engine (DuckDB)

- Previously, we used SQLite, which stores columns of records continuously. Running 2 million rows forces SQLite to read entire wors from the disk. 
> Great for finding information about an entire row as the whole ine sits together in one spot. 
> Bad for our example, SQLite stores data row-by-row on 4 KB disk pages, it has to pull 2,000,000 complete rows—including bulky text strings like site, technician to memory just to extract the prices and dates. SQLite also only allows one writer at a time, new data logging has to wait, resulting in the delay.

- Shifting to Columnar (Parquet + DuckDB), we store the same columns together with per-block compression and metadata statistics. DuckDB reads only the needed columns and skps irrelevant row groups.
> Good for Column-Oriented operation, in our example it reads only the 3 needed columns, skips irrelevant date blocks, and aggregates in parallel without locking the factory's live SQLite file.
> DuckDB can be slow when adding a new row as it means opening each column to add a new row in each, which is slow for day-to-day recording.

### Task 1 — Build and convert: Capture the dataset validation output from `prepare.py` and `to_parquet.py`.
**Disucssion in POD:**
1. Why is the row count exactly 10 X 200,000 = 2,000,000?

SQL has no matcing rule, pairing each row of data with a number between 0 to 9, utilizing Cartesian product or `CROSS JOIN`. Each `k` value tells SQL to jump the date forward by `k` quarters. This turns our one dataset of 200,000 rows into 10 quarters of history.

2. What happens if you shift by 90 days instead of 91?

91 = 13 X 7, which is the eact multplie of 7 days for 13 full weeks. Shifting by 91 keeps every Monday job on a Monday and every weekend dip on a weekend accross all 10 quarter. Shifting by 90 shifts every date backward by 1 day of the week in each quarter, messing up the weekly pattern.

3. What would `date(r.dome, '1+1 month')` (or `+3 months`) do differently?

As every month has different sizes (e.g. January 31 days, February 28/29 days) Sending `+1 month` would not have matching quarter sizes (One quarter would have 90 days while the other would have 92 days)


### Task 2 — Converting to Parquet
**Verification Check:**
``` sql
uv run python -c "import sqlite3; c=sqlite3.connect('Module06a/history.db'); print(c.execute('SELECT COUNT(*), ROUND(SUM(part_price), 2) FROM report_history').fetchone())"bases-portfolio> 
(2000000, 21000000.0)
```
[Insert image here](parquet and sqlite row comparison)

### Task 3 — The race

Python Script: [insert python file here](python file link)

Result:
``` sql
dashboard  sqlite  8779.4 ms [7217.1-9052.5]   duckdb   44.6 ms [42.4-64.6]    196.6x
monthly    sqlite  3300.6 ms [2647.1-3655.3]   duckdb   40.2 ms [32.2-70.9]     82.2x
```

Pod Discussion: (with Elijh's group )[insert Elijh's prt here]

1. Was the speedup ratio what you predicted? Why is there a massive gap?

We predicted it to speed up by 8 times, s my cpu hs 8 cores, compred t oSLIte wchih only utlizes  core. We ssume both engines scn the sme mount ofdt, nd we ssumed speed scles with CPU core count.

Due to column pruning, where DuckDB only reas the needed columns from compressed Paruet insted of full SQlite rows. The row skipping and vectorzied group skipping by Paquet metadata statsitics also contributed to the large increase in speed.

2. Why is the monthly ratio lower than dashboard (and what happens with date_trunc)?
In MONTHLY, strftime(done_on, '%Y-%m') formats a date string on every single one of the 2,000,000 rows.

Because DuckDB's Parquet scan is already down to ~5–10 ms, string formatting (strftime) becomes the new CPU bottleneck—shrinking the relative speedup ratio compared to dashboard.

Testing date_trunc('month', done_on): Replacing strftime(done_on, '%Y-%m') with date_trunc('month', done_on) in DuckDB avoids string allocation/formatting and operates purely on integer date arithmetic, cutting DuckDB's monthly runtime roughly in half and widening its lead over SQLite again.

3. What would make SQLite win this race?
Selective point lookups backed by a B-tree index: If you create an index on job_id or done_on in SQLite (CREATE INDEX idx_done_on ON report_history(done_on);) and filter down to a tiny slice—such as a single job (WHERE job_id = 1042) or one day (WHERE done_on = '2026-02-14')—SQLite jumps straight to those few rows in under 1 ms via B-tree traversal.

DuckDB querying a Parquet file has to open Parquet file metadata/footers and scan row groups, adding fixed startup overhead (~3–10 ms) that loses to an indexed SQLite lookup when only a handful of rows match.

4. Why does the first run differ from subsequent runs?
OS page cache & engine buffer warm-up: On the very first execution (even within a script), pages from history.db and report_history.parquet must be faulted from SSD/disk into OS RAM, and DuckDB initializes its thread pool and Parquet metadata cache.

Subsequent interleaved runs hit warm RAM pages, eliminating disk I/O latency—which is why race.py discards an untimed warm-up pass and takes the median across odd interleaved runs to filter out background OS jitter.

### Task 4 — Find the transactional boundary:** capture the SQLite/DuckDB workload measurements from `boundary.py`.
  - [SCREENSHOT PLACEHOLDER: upload `task-4-transactional-boundary.png` here]

### Task 5 — Placement decision:** this is a written decision and discussion evidence, not a required terminal screenshot. Add your completed decision and actual peer/pod discussion below.

- Dashboard: `[generated median, spread, speedup]`
- Monthly: `[generated median, spread, speedup]`
- Boundary: `[generated results by transactional workload]`
- Plan: `[operator and observed input/output rows from the actual DuckDB plan]`

## Discussion and personal decision

- Pod discussion / what surprised the pod: [STUDENT INPUT REQUIRED: Enter your actual pod discussion here.]
- Neighbouring-pod results: [STUDENT INPUT REQUIRED: Record actual comparison and differences here.]
- Peer defence feedback and changes: [STUDENT INPUT REQUIRED: Record actual feedback and any resulting change here.]
- What I learned, what was difficult, and what I would choose as an engineer: [STUDENT INPUT REQUIRED: Write your own reflection and defended judgment here.]
- Instructor observations, if any: [STUDENT INPUT REQUIRED: Record only observations you personally made in class.]
