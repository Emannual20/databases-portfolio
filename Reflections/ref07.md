# Reflection 7 in Module 6a (19/11/2026)

> **Guiding draft:** this uses the benchmark evidence in the portfolio and the existing note about Jo Marie's explanation. The peer-review and expected-struggle sections are preparation notes; adjust them to match what actually happened.

**What is your take-away, what do you want to remember, what would be your advice?**

My takeaway is that different databases are built for different types of work. DuckDB was much faster for the 2 million row analytical queries, with a 211.3x speedup for the dashboard query and 67.2x for the monthly query in my benchmark. SQLite is still the better fit for small transactions and point lookups. I want to remember to choose the engine based on the workload, and to prove the choice with measurements instead of saying one is always faster.

**What was good?**

The POD discussion was the source of most of my takeaways. Jo Marie explained the difference between using SQLite and DuckDB for different purposes and applications. It helped connect the timing results to the way the engines store and process data. The race was also useful because it showed the large difference on the same history and query shape.

**What was difficult, where did you struggle?**

It was difficult to understand why the speedup was much larger than the estimate based only on my CPU's eight cores. I initially assumed the speed would mostly follow the core count. The columnar Parquet layout, reading only the needed columns, and DuckDB's vectorized aggregation also explain the difference. Another thing to be careful about is comparing the dashboard and monthly ratios: the monthly query formats dates for every row, so that extra work reduces DuckDB's relative lead.

> **Expected struggles / guiding reference:** A useful question to ask is whether both engines read equivalent data and return equivalent results. Another likely challenge is explaining the plan: the 2,000,000-row scan is the large input, while the aggregation returns far fewer grouped rows. I would use the actual plan and not claim that CPU cores alone caused the speedup.

**Was there any good/fun “struggling”/exploration?**  
> Any show stoppers — anything where you should reach out to peers or instructors?

Trying to predict the results before running the benchmark was interesting. The first estimate based on eight CPU cores was far below the measured result, which made me look at the storage format and the columns each engine reads. The boundary test was also surprising: SQLite handled the 20-row query in about 0.05 ms, while DuckDB took about 4.3 ms in this in-memory benchmark.

**How was your interaction with peers/instructors?**

The POD discussion helped me understand when SQLite and DuckDB are useful. For peer review, I would explain that the large scan belongs in DuckDB, while frequent small writes and point lookups fit SQLite. I would ask whether the reviewer agrees that the measurement supports the workload decision, and whether my explanation accounts for the projected columns and row counts. This paragraph is a preparation guide and should be changed if the actual discussion differed.

## Help and extra work

**Who helped you, gave feedback, was it valuable?**

Jo Marie's explanation during the POD discussion helped me distinguish the engines by workload. It was valuable because I could relate the idea to my benchmark results instead of only learning it as theory.

**Who did you help, gave feedback to?**

[Guiding prompt: add a real example if you helped a pod member. Do not treat this placeholder as a claim that a particular person was helped.]

**Did you present, implement, make a PR, or fix something that was crucial for the class in itself?**

I built and compared the 2-million-row analytical history, recorded the SQLite and DuckDB timings, and captured the DuckDB query plan. These give evidence for deciding which workload should move to Parquet.
