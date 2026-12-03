# Exact optimisation before heuristics on small instances

- **Kind:** procedure
- **User:** generator; coder seat
- **Extracted from:** F1, F3, F4, F8
- **Status:** candidate

1. Estimate the size of the search space first (2^n subsets, k^n configurations).
2. Below about one million candidates, search exhaustively: an exact answer is cheaper than arguing about a heuristic.
3. Above it, look for structure: a flow network (schedules with capacities), a shortest path over (state, resource) (routes with a battery), dynamic programming (separable objectives).
4. State whether the objective is separable. A product of successes minus a sum of costs is not, so steps cannot be optimised one at a time.
5. Verify feasibility of the answer against every constraint before reporting it.
