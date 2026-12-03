# Draft preregistration — first two local experiments of PRJ-001

Status: **draft**. Filled from the templates of the founding specification; to be completed,
approved and locked by hash before any held-out task is read (K5). Members, budget and cap are
those of the test laboratory as recorded on 2 December 2026.

## E-PRJ001-1 — Baselines on the suite (measurement, admits nothing)

| Item | Value |
|---|---|
| Question | Success of each member on the eight families, by level; error correlation between members; horizon in assumed minutes |
| Members | gemma3:4b and qwen3:4b, local (Ollama), pinned by digest |
| Arms | A (one member, one candidate), B (best member, full budget), C (both members, no interaction) |
| Tasks | 8 families × levels 1–4 × seeds 1,000,000–1,000,006 = 224 held-out tasks (≥ 200, ≥ 4 families) |
| Budget | Equal per task across arms, in tokens; fixed in the plan; cap 0 € |
| Metrics | Share solved by family and level with Clopper–Pearson intervals; correlation of failures between members; per-competence success q estimated from families |
| Use | Estimates q, ρ and the horizon that every prediction of R1 assumed. Checks PRED-1 to PRED-3 |

## E-PRJ001-2 — Skill tools against their null version (element test)

| Item | Value |
|---|---|
| Element | The procedural store with tools SK-T01 to SK-T06, retrieved by sub-problem, callable in the sandbox |
| Null version | The same tools with their descriptions reassigned to sub-problems at random, at the same token cost |
| Arms | B with the element; B with the null version |
| Tasks | Fresh held-out seeds, levels 1–6, at least 200 tasks from at least 4 families |
| Rule | Paired bootstrap; admit if the difference is at least 5 points and its interval excludes 0 |
| Precondition | Decision 1 of the README: tests of the tools by a tester that did not write them, and verifiers of the covered families reviewed by a session on another provider |

## Fixed before the lock

Seeds; the token budget per task; the prompt of each member (base text plus skill package
identified by hash, under the reading of K14 that the founder has to confirm); the outcome table.
