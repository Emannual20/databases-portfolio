# JSON experiment

Run `python Module06b/json_bench.py`. The script recreates `polyglot.db`, queries three sample devices using `json_extract`, `->>`, and `json_each`, creates an expression index, compares query plans, and verifies that invalid JSON is rejected.

On SQLite 3.53.1, both forms return the Fanuc device. The query written with the indexed `json_extract(meta, '$.vendor')` expression uses `SEARCH device USING INDEX ix_device_vendor (<expr>=?)`. The shorthand `meta ->> 'vendor'` plan scans the table. The indexed expression also reports a temporary B-tree for ordering. SQLite's planner matches the query expression against the indexed expression and does not necessarily treat alternate syntax as the same indexed expression.

Evidence: [`results/json-experiment.json`](results/json-experiment.json) and [`results/json-query-plans.txt`](results/json-query-plans.txt).

## Personal peer-review guide

I would explain that JSON is flexible but still has a schema contract: `json_valid` checks the document and a known hot path can have an expression index. A likely point of confusion is assuming that equivalent-looking SQL must use the same index. I would ask a reviewer to check the actual plan and result rows, and to consider which vendor fields should become ordinary typed columns. This is a guide to prepare the discussion, not a transcript of peer feedback.
