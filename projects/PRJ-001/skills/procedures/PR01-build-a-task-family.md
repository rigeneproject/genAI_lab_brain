# Build a task family with a deterministic verifier

- **Kind:** procedure
- **User:** builder; coder seat
- **Extracted from:** PRJ-001, families F1 to F8
- **Status:** candidate

1. Write the statement so that the answer is fully determined by it and by the data: give every constant, every definition and the exact answer format (JSON keys, units, rounding).
2. Generate from (family, seed, level) with a string-seeded random stream, so that the same triple gives the same task on every machine.
3. Keep a reference solver on the verifier side only. The verifier recomputes the quality of the submitted answer from the public data (feasibility, objective, reported value) instead of comparing it with one stored answer: any optimal answer passes.
4. Scale difficulty by one level parameter that doubles the assumed human time, and state that this time is an assumption until a human reference is measured.
5. Before use, run three checks: every reference answer passes; every mutated answer fails (mutation check); random or empty answers fail. Record the counts.
6. Split what a member sees (statement and public data) from what only the verifier holds, and test the split.
7. Reserve seed ranges: low seeds for calibration and worked examples, a separate range for held-out tasks that no seat has read.
