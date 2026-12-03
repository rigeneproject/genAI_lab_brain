# PRJ-001, run R1 — macro-phase 1, mathematical and simulated

Computed on 2026-12-03 in the building agent's cloud workspace, as the scientific procedure
requires (reference sheet 16). No member of the laboratory was called, no tokens were spent on
members, nothing is admitted. Every number below comes from `result.json` or
`result_posthoc_adaptive.json`; parameters marked *assumed* are assumptions, not measurements.

```
python -B runs/R1/run_r1.py                    # sections A to F, about 45 s
python -B runs/R1/posthoc_adaptive_schedule.py  # post-hoc check, about 2 min
python -B runs/R1/make_corpus_records.py        # worked examples, skill manifest, extraction record
```

## Expectations and outcomes

The expectations are in the header of `run_r1.py` and were written before its first execution.

| # | Expectation | Outcome | Result |
|---|---|---|---|
| E-A1 | All 1,600 reference answers pass | met | 1,600 of 1,600 |
| E-A2 | ≥ 99 % of mutants rejected; no junk accepted | met | 1,599 of 1,600 rejected (F3: 199 of 200); 0 of 4,800 junk answers accepted |
| E-A3 | Same hash on regeneration; nothing hidden in the member view | met | 1,600 and 0 |
| E-A4 | F2: 0.20 ± 0.03 of sensors are "undetermined" | met | 0.204 |
| E-B1 | Solvers built from skill tools pass ≥ 99 % in every family | **not met on the first execution**, met after a correction | first execution: F1 4 of 200 (defect in SK-T02 `best_subset`, see Deviations); after the correction 1,600 of 1,600 |
| E-B2 | No skill imports the suite | met | none |
| E-C1 | Worked example of the founding specification reproduced | met | 12.96 %, 56.52 %, 98.37 %; γ* = 0.871 |
| E-C2 | n = 2, ρ = 0.4, γ = 0.9, q = 0.6: collective ahead on fewer than half of the families | met | on **none** of the 8 (Σ_DC = −1.0 point for m = 3; γ* = 0.911) |
| E-D1 | SP14 coverage 1; SP01 and SP02 in ≥ 3 families | met | 1.0; 4 and 3 families |
| E-E1 | At m = 1, false declarations ≤ 5 % in every design | met in part | 1.0–3.0 % in five designs; 6.5 % and 7.5 % with 800 tasks per measurement |
| E-E2 | m = 1.2, 200 tasks, 4 per doubling, 6 doublings: power < 80 % | met | 35 % (estimable in 72 of 200) |
| E-E3 | m = 1.5, same design: power ≥ 80 % | **not met** | 0 %: never estimable, later doublings are shorter than one measurement interval |
| E-E4 | 4 → 8 measurements per doubling helps more than 200 → 800 tasks | met | +36 points against −19 points |
| E-F1 | Feedback > no feedback > random modification | met | log2 gain after 300 cycles 0.745, 0.675, −0.962 (sd 0.29, 0.30, 0.54; 200 replications) |
| E-F2 | No arm reaches 4 doublings | met | at most 1 doubling in any replication; model ceiling 1.63 |
| E-F3 | The random arm ends below its start | met | −0.96 log2 (7.1 harmful skills admitted per run) |

Post-hoc check (`posthoc_adaptive_schedule.py`, expectations in its header, written before its
first run): the interval between measurements shrinks so that each estimated doubling gets about
`ppd` measurements.

| # | Expectation | Outcome | Result |
|---|---|---|---|
| P-1 | m = 1: ≤ 5 % false declarations | met in part | 2.5 % and 2.0 % with 200 tasks; 6.5 % with 800 |
| P-2 | m = 1.5: estimable ≥ 90 %, power ≥ 80 % | met in part | only with 800 tasks and 8 per doubling: 96 % estimable, power 96 %, 37,292 tasks spent |
| P-3 | m = 1.2: adaptive at least as powerful as fixed | met | 62.5 % against 35 % (4 per doubling); 88.5 % against 71 % (8 per doubling) |

## What the run says

1. **The suite works as a measuring instrument.** Eight families, eight levels, exact verifiers that
   recompute the quality of any answer; mutation check passed.
2. **The tools cover the computational core of every family**, once a defect found by the run itself
   was corrected. This is what makes them skills, and it is also a risk: see "Limits".
3. **With the two local members, interaction is not predicted to pay on these families.** With error
   correlation 0.4, three competences per task and integration efficiency 0.9, the collective
   is behind the same members without interaction (Σ_DC between −1 and −11 points, q from 0.6 to 0.8).
   It would need γ ≥ 0.91. With a third member and ρ = 0.2 it is ahead at q ≤ 0.6 (+5.7 points).
4. **The laboratory-scale singularity test (sec. 8.4 of the singularity draft) is a design problem
   before it is a measurement.** With a fixed schedule a fast takeoff is invisible. With an adaptive
   schedule, certifying m = 1.2 at about 88 % power takes about 10,000 fresh tasks; m = 1.5 takes
   about 37,000. The held-out pool of the test laboratory has 496.
5. **A closed suite saturates.** With a finite set of sub-problems, skills raise the index by about
   0.7 doublings in 300 cycles and the ceiling is 1.6: the 4 doublings the test needs are out of
   reach unless new families and levels keep entering.

## Deviations

- **First execution (section B).** `SK-T02.best_subset` returned `sorted(subset)`, which raises
  `TypeError` when the items are dictionaries; F1 passed 4 of 200. Corrected to keep the order of
  the items; a test of the defect was added (`test_best_subset_accepts_dicts`). The first result is
  kept as `result_first_run.json`.
- **First execution (section E).** The Newton step of the horizon estimator had the wrong sign and
  diverged: every scenario gave m̂ = 1.257. Corrected (`x += step`); the first result is the same
  file as above.
- **Third execution.** Wall-clock seconds were removed from section A of `result.json` and printed
  instead, so that every section can be compared value for value across machines. No other value
  changed.
- **The post-hoc check** was written after the second execution had shown E-E3 not met. It is
  marked post hoc (R8) and does not change `run_r1.py`.

## Reproducibility

Executed in two fresh workspaces, Python 3.13.18 and Python 3.10 (uv), with identical output in
every section of `result.json` and in `result_posthoc_adaptive.json`. Section hashes (first 16
hexadecimal digits of the SHA-256 of the canonical JSON):

```
A_suite_audit            328cd40a500ccaea
B_skill_tools            615ebb1100d045a3
C_composition            77ac01d0d85f7dad
D_skill_economics        79b4cd35d1556be5
E_singularity_test_power 8d0f13e3809d27ad
F_skill_loop             1f4baeaf27125c0e
```

The second execution was in a second cloud workspace and not on the notebook, as the procedure of
sheet 16 proposes; the founder has not yet confirmed that change.
