# Reflection 6 in Module 5 (12/11/2026)

# Reflection 6 (19/11/2026)

**What is your take-away, what do you want to remember, what would be your advice? Take-away can be small summary, but better outstanding points.**

- From this POD discussion, I understod how functionl dependencies work, as well ss understnding the use of cndidte ey.
- I also understood normalized vs denomralized query.
- Denormalized Query is a large book with eevery detail repeated on every page, taking up more space but contained only in one book`r`n- Normalized Query is splitting it into smallerbooks, taking less storage but wasting time to match the ID's

**What was good?**

- During our discussion, at first I thoght the assumptions for domain gaurantees were definite on my side, but i realised that there were big differences between my POD mates and I.
- For exampl,e Isa had actually ideintified a new row, creating a relationship betwen job_id and done_on, matching the job id and the date it was perfromed, which is a domain gauranteed functionl dependency as every job must have been completed on a certai n date.

**What was difficult, where did you struggle?**

- The tasks where I faced difficulty was mainly in Task 7.

> **Difficulties Faced :**

- Understanding the problem in Task 7 with the SQL Command: SELECT DISTINCT:
```sql
INSERT INTO job SELECT DISTINCT job_id, machine_id, technician, done_on
```
- The command silently assumes each job has exactly one technician.
- If historical logs assigned two technicians to one job_id, SELECT DISTINCT would return two rows for that job_id, causing SQLite's PRIMARY KEY (job_id) constraint to fail during insertion.

**Was there any good/fun â€œstrugglingâ€/exploration?**
> Any show stoppers â€“ anything where you should reach out to peers or instructors?

- The fun part of this session was exploring the coercion trap.
- In unnormalized tables, numeric attributes often degrade into text strings, requiring explicit CAST(part_price AS REAL) during 3NF extraction.

- As a pod, we tried to break printf() to test and discovered the inputs usually turned into text strings, resulting in all being accepted.

**How was your interaction with peers/instructors?**

- [Draft summary — keep only if accurate:]

- Lin helped me connect candidate keys and functional dependencies to the normalization task, including why a job could not safely use `job_id` as its only key if it could have more than one technician.
- I helped Sanjay compare normalized and denormalized data using the book example, and we discussed how the choice affects repeated data, storage, and joins.

## Help and extra work

**Who helped you, gave feedback, was it valuable?**

- Lin helped me understand the functional dependency discussion during the normalization task.
- We talked through how a candidate key determines other attributes and how a mistaken dependency can lead to a poor table split.
- His explanation helped me understand why the proposed `job_id` key could fail if one job had more than one technician.

**Who did you help, gave feedback to?**

- I helped Htete understand the DuckDB query plan for the analytical benchmark.
- We looked at the `EXPLAIN ANALYZE` output and traced how the query scanned the Parquet data and aggregated the rows.
- I explained that DuckDB's speedup came from how it reads the needed columns and processes the large dataset, not only from the number of CPU cores.
- This helped us connect the plan to the benchmark timings and discuss why DuckDB suited the analytical query.
