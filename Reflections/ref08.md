# Reflection 8 in Module 6b (26/11/2026)

> **Guiding draft:** the technical parts are based on the recorded JSON and key/value experiments. The personal, server, and peer-review sections are prompts to adapt to what actually happened; no live PostgreSQL session or peer feedback is recorded in the portfolio.

**What is your take-away, what do you want to remember, what would be your advice?**

- My takeaway is that flexible data still needs rules and careful querying.
- SQLite accepted the JSON only when it passed `json_valid`, and the index worked when the query used the same `json_extract` expression that created the index.
- I also learned that the engine choice for session state depends on more than a single read or write timing.
- The tested `shelve` backend read faster, but SQLite wrote much faster and could query across sessions.

**What was good?**

- The experiments made the differences visible.
- I liked seeing the query plan change from `SEARCH` using the expression index to a table scan when I changed the JSON expression.
- The session benchmark was also interesting because it compared the same 50,000 keys and checked the values after reading them back.

**What was difficult, where did you struggle?**

- The difficult part was deciding how much to generalize from the `shelve` benchmark.
- It used the `dbm.sqlite3` backend on my Windows machine, and another platform could produce different results.
- It was also easy to assume that `->>` and `json_extract` would use the same index because they express a similar lookup, but the query plan showed otherwise.

> **Expected struggles / guiding reference:** I would review the difference between ACID transaction guarantees and BASE-style availability trade-offs, and remember that CAP concerns distributed systems when a network partition occurs. A server adds network and availability dependencies, but I have no recorded live PostgreSQL observation in this portfolio, so I should only write about what I personally observed after completing that bench.

**Was there any good/fun â€œstrugglingâ€/exploration?**
> Any show stoppers â€” anything where you should reach out to peers or instructors?

- Trying the alternative JSON expression was a useful way to investigate the index.
- The query still returned the correct device, but the plan changed, which showed that correct results do not automatically mean an efficient plan.
- Comparing `shelve` and SQLite also showed a trade-off: the shelf had faster reads in this run while SQLite had faster writes and supported a query across session attributes.

**How was your interaction with peers/instructors?**

[Guiding prompt: add what your pod or instructor actually said about the JSON plan, session-state choice, or server comparison. A peer-review point I would raise is that the engine decision should cite both the measured workload and the limits of the benchmark. This is a preparation note, not a record of an actual discussion.]

## Help and extra work

**Who helped you, gave feedback, was it valuable?**

[Guiding prompt: add the actual person and what they helped explain, if applicable.]

**Who did you help, gave feedback to?**

[Draft scenario — keep only if accurate:]

- I helped Htete understand why SQLite used the expression index for the `json_extract` query but scanned the table for the alternative JSON expression.
- We compared the query plans and saw that the expression needed to match the index definition for SQLite to use it.
- This helped connect the JSON experiment to the engine decision and showed why checking the query plan matters.

**Did you present, implement, make a PR, or fix something that was crucial for the class in itself?**

- I implemented and recorded the JSON validation and expression-index experiment, compared 50,000 key/value pairs in `shelve` and SQLite, and used the results to complete a workload decision record.
- The PostgreSQL server comparison remains to be recorded if I connect to the class server.
