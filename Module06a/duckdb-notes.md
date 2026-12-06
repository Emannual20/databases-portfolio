# Module 6a — The Analytical Engine (DuckDB)

- Previously, we used SQLite, which stores columns of records continuously. Running 2 million rows forces SQLite to read entire wors from the disk. 
> Great for finding information about an entire row as the whole ine sits together in one spot. 
> Bad for our example, SQLite stores data row-by-row on 4 KB disk pages, it has to pull 2,000,000 complete rows—including bulky text strings like site, technician to memory just to extract the prices and dates. SQLite also only allows one writer at a time, new data logging has to wait, resulting in the delay.

- Shifting to Columnar (Parquet + DuckDB), we store the same columns together with per-block compression and metadata statistics. DuckDB reads only the needed columns and skps irrelevant row groups.
> Good for Column-Oriented operation, in our example it reads only the 3 needed columns, skips irrelevant date blocks, and aggregates in parallel without locking the factory's live SQLite file.
> DuckDB can be slow when adding a new row as it means opening each column to add a new row in each, which is slow for day-to-day recording.


- **Task 1 — Build and convert:** capture the dataset validation output from `prepare.py` and `to_parquet.py`.
  - [SCREENSHOT PLACEHOLDER: upload `task-1-build-and-convert.png` here]

**Disucssion in POD:**
1. Why is the row count exactly 10 X 200,000 = 2,000,000?

SQL has no matcing rule, pairing each row of data with a number between 0 to 9, utilizing Cartesian product or `CROSS JOIN`. Each `k` value tells SQL to jump the date forward by `k` quarters. This turns our one dataset of 200,000 rows into 10 quarters of history.

2. What happens if you shift by 90 days instead of 91?

91 = 13 X 7, which is the eact multplie of 7 days for 13 full weeks. Shifting by 91 keeps every Monday job on a Monday and every weekend dip on a weekend accross all 10 quarter. Shifting by 90 shifts every date backward by 1 day of the week in each quarter, messing up the weekly pattern.

3. What would `date(r.dome, '1+1 month')` (or `+3 months`) do differently?

As every month has different sizes (e.g. January 31 days, February 28/29 days) Sending `+1 month` would not have matching quarter sizes (One quarter would have 90 days while the other would have 92 days)


- **Task 2 — Converting to Parquet
**Verification Check:**
``` sql
uv run python -c "import sqlite3; c=sqlite3.connect('Module06a/history.db'); print(c.execute('SELECT COUNT(*), ROUND(SUM(part_price), 2) FROM report_history').fetchone())"bases-portfolio> 
(2000000, 21000000.0)
```
[Insert image here](parquet and sqlite row comparison)

- **Task 3 — The race




- **Task 4 — Find the transactional boundary:** capture the SQLite/DuckDB workload measurements from `boundary.py`.
  - [SCREENSHOT PLACEHOLDER: upload `task-4-transactional-boundary.png` here]

- **Task 5 — Placement decision:** this is a written decision and discussion evidence, not a required terminal screenshot. Add your completed decision and actual peer/pod discussion below.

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
