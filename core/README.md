# `core/` — Admitted Elements

Per **Invariant Rule K6** and **Founding Specification §10**, `core/` starts empty at seed foundation (`v0.1.0-seed`).
Candidate elements reside in `candidates/` and are promoted to `core/` only when a preregistered held-out admission experiment ($N \ge 200$ tasks across $\ge 4$ families, $\delta \ge 0.05$) confirms a statistically significant gain over their null version.

All modules in `core/` are scanned by `evals.isolation.scan_directory_isolation` before every run and may import **only** `lab/`.
