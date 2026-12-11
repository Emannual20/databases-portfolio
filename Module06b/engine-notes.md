# Module 6b — Engine notes

## Bench 1 — JSON metadata

The experiment stores vendor details in a SQLite `TEXT` column with `CHECK (json_valid(meta))`. The sample devices have optional fields, and `json_each` turns the `cnc-01` object's keys into rows. Invalid JSON was rejected, so flexible fields still have a database-enforced contract.

The query using the indexed expression `json_extract(meta, '$.vendor')` returned the Fanuc device and the plan says `SEARCH device USING INDEX ix_device_vendor`. The equivalent-looking shorthand query also returned the same answer, but its plan scans the table. SQLite's expression index is matched to the expression used to define it; using a different expression spelling can stop the planner from using that index. Evidence is in `results/json-experiment.json` and `results/json-query-plans.txt`.

## Bench 2 — Session state

The five-run experiment wrote and read 50,000 deterministic session values on Windows 11, Python 3.14.8, SQLite 3.53.1, with `shelve` using the `dbm.sqlite3` backend.

| Operation | `shelve` median | SQLite median |
|---|---:|---:|
| Write 50,000 keys | 137.164 s | 0.231 s |
| Read 50,000 keys | 0.451 s | 5.126 s |
| Total | 137.606 s | 5.350 s |
| Storage | 4,083,712 bytes | 3,489,792 bytes |

All values were checked after reading. In this environment SQLite's batched writes and storage were better, while `shelve` had faster sequential reads. The result is highly backend- and platform-specific. SQLite can also query across session rows: the test counted 500 sessions matching a user and city, a relational query that direct key-value access does not naturally provide. For this workload I would choose SQLite if writes and cross-session reports matter; for simple key lookups with a different measured backend, the choice could change.

## Bench 3 — Server contrast

No PostgreSQL connection or credentials were configured for this portfolio, and no server behavior is claimed as observed. The manual procedure and fields to record are in `server_comparison.md`. A likely comparison to discuss is that a server enables multiple network clients and central access control, while adding network, authentication, and server availability dependencies. This is a theory-based preparation point, not a record of a live connection or server stop.

## Bench 4 — Engine decision

The decision record is in `decision-record.md`. SQLite remains the provisional operational source of truth; DuckDB reads Parquet for large reports. SQLite JSON is suitable for vendor fields that change, provided frequently queried paths are validated and indexed deliberately. The session-state choice follows the local benchmark and the need for relational queries. PostgreSQL remains unassessed until the class server is actually used.

## Peer review — personal guide / expected struggles

For a peer review, I would defend each engine choice with its workload and evidence rather than say that one database is always faster. I would point to the 2-million-row aggregate timings for DuckDB, the small-write and lookup timings for SQLite, and the query plan showing that the exact JSON expression uses the index. I would also ask whether the `shelve` result is portable, whether the JSON fields that need an index are known, and how stale Parquet can be before a report is misleading.

Expected struggles are keeping ACID and BASE distinct from CAP, explaining that CAP concerns distributed systems under a network partition, and not claiming that a server comparison happened without an actual connection. The `shelve` write result is striking, but it should be interpreted with the recorded `dbm.sqlite3` backend and not generalized to all systems. These are preparation notes; replace them with actual peer comments and personal experience after the discussion.
