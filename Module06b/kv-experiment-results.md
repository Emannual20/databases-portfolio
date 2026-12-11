# Key/value versus SQLite experiment

The script compared five runs of writing and reading 50,000 deterministic session key/value pairs. It verified every value after readback. The recorded environment is Windows 11, Python 3.14.8, SQLite 3.53.1, and `shelve` backed by `dbm.sqlite3`.

| Measure | `shelve` median | SQLite median |
|---|---:|---:|
| Write | 137.164 s | 0.231 s |
| Read | 0.451 s | 5.126 s |
| Total | 137.606 s | 5.350 s |
| Storage | 4,083,712 bytes | 3,489,792 bytes |

SQLite also counted 500 session rows matching the tested user and city. This across-key query is natural in SQL but not in a simple shelf lookup. The result supports SQLite for the tested mixed workload; `shelve` read faster sequentially in this environment. Because `shelve` chooses a platform-dependent DBM backend, these timings are specific to the recorded machine and backend.

Evidence: [`results/kv-results.json`](results/kv-results.json) and [`results/kv-results.csv`](results/kv-results.csv).

## Personal peer-review guide

I would present both the write and read numbers, not only the result that supports my preferred engine. A likely struggle is understanding why `shelve` writes were so slow with this backend and avoiding a universal conclusion from one run environment. I would ask peers whether session attributes need cross-key queries, because that changes the design beyond raw get/set timing. This is a preparation guide; actual peer feedback should be added after the discussion.
