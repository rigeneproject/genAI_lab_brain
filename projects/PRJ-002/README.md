# PRJ-002 — A mathematical-vector message language with stenographic briefs

Submitted on 6 December 2026 by the founder, as a question: would members of the laboratory save
tokens, energy and money by exchanging formulas and vectors instead of prose, and would the
principles of Morse code and shorthand improve such a language? Status: **macro-phase 1 completed**
(mathematical and simulated, run R1) plus a **pilot with three language-model readers**. Nothing is
admitted; no experiment under the statistical rule has been run.

## 1. What was built

| Part | File | What it does |
|---|---|---|
| Units as vectors | `mvl/units.py` | A unit is a scale and a vector of exponents over six base dimensions (length, mass, time, temperature, kg CO2e, money). Sums need equal vectors; products add them. A dimension mismatch is the language's parity check |
| Glossary | `mvl/glossary.py` | 13 formula entries (11 used by PRJ-001 tasks; ARRH and LOGIST unused, as null candidates), 7 phrase briefs, 8 word briefs, the syntax preamble and the citation rule |
| Codec | `mvl/codec.py` | Parses a message into an AST and interprets it with a whitelist; never `eval()`. Recomputes every claim from the glossary and the task data, with units; reports `dimension`, `mismatch` or `language` |
| Formats | `mvl/formats.py`, `mvl/steno.py` | The same content of a real PRJ-001 task in six formats: **T** prose, **F** maths notation, **S1** briefs with inputs written, **S2** briefs with citations (`@CdSe`, `@n_D1`), **C** vowel-dropping shorthand, **M** Morse |
| Tests | `tests/test_mvl.py` | 23 unit tests, including agreement of the glossary with the suite's own solvers |

Example, the same F1 result in T (298 tokens) and S2 (95 tokens):

```
Q: HEAT(@task, dHs=@O3.dH) = 8875.7[kWh/yr]
E: HP(@S1, Q=@Q) = 351.3[kgCO2/yr]
cost: @O3.cost + @S1.cost = 17500[EUR] <= @task.budget
pick: O3 S1
!C1
!A1
!A2
?Z1
```

## 2. Run R1 (`runs/R1/run_r1.py`)

720 admission messages and 720 evaluation messages (families F1, F6, F7, F8; levels 1–6; 30
seeds each). Tokens counted with tiktoken `cl100k_base` and `o200k_base` as proxies: the tokenizer
of Claude is not available offline. Expectations are in the header of the script, hashed before
the first execution (`runs/R1/PREREG_SHA256.txt`).

### A. Tokens per message (evaluation split, message alone, ratio to T)

| Format | median, o200k | median, cl100k | median tokens |
|---|---|---|---|
| T prose | 1.00 | 1.00 | 609 |
| F maths notation | 0.75 | 0.74 | 451 |
| S1 briefs | 0.51 | 0.50 | 294 |
| S2 briefs + citations | **0.35** | **0.35** | 189 |
| C shorthand (vowels dropped) | **1.42** | 1.40 | 865 |
| M Morse | **5.82** | 5.81 | 3,497 |

Character-level compression in the manner of Morse or shorthand *raises* the cost: a shortened
word is a rare string that the tokenizer splits. Concept-level briefs and citations lower it.

### B. Cost with the glossary counted (1 sender, 6 readers, output ×5, mean ratio to T)

The glossary costs 794 tokens in full (S2), 365–477 tokens per family.

| Messages per session | S2, full glossary, no cache | S2, full, cached | S2, per-family, no cache | S2, per-family, cached |
|---|---|---|---|---|
| 1 | 1.31 | 1.54 | 0.86 | 0.97 |
| 2 | 1.17 | 0.91 | 0.82 | 0.66 |
| 5 | 1.08 | 0.59 | 0.82 | 0.49 |
| 20 | 1.04 | **0.45** | 0.84 | **0.41** |

Without prompt caching a glossary read on every call eats the saving. With caching (write 1.25,
read 0.1) S2 costs 41–45 % of prose from 20 messages per session. Prices and energy are both taken
proportional to weighted tokens: an assumption, not a measurement.

### C. Admission by the MDL criterion (sessions of 8 messages)

Admitted, in order: BRUS, NET, REF, CR, EMB, LIFE, PAY, PS, Z1, EXPR, HP, A2, A1, HEAT, C6, C7, C1.
Rejected: all 8 word briefs; ARRH and LOGIST (never used); BOILER (a boiler is chosen in few F1
tasks); C8. PHOTON enters with BRUS as a dependency.

| Glossary on held-out sessions | Total tokens, o200k |
|---|---|
| none (prose) | 532,452 |
| random sets of the same size, median | 460,310 |
| all 31 candidates | 265,232 |
| **admitted by MDL** | **250,352** |

The criterion that the specification already contains for grammar extension
(`lab_specification_v0.3` §4.2) works as a rule for which abbreviations pay.

### D. Error detection by the deterministic checker (S1 and S2)

| Corruption | S1 | S2 |
|---|---|---|
| Clean messages flagged (false alarms) | 0 of 720 | 0 of 720 |
| Claimed value changed by 2–10 % | 720 of 720 | 720 of 720 |
| Unit replaced by one of another dimension | 720 of 720 (all as `dimension`) | 720 of 720 |
| Entry name replaced | 720 of 720 | 720 of 720 |
| Input changed (S1 literal; S2 reference swapped) | 671 of 719 | 527 of 540 |
| Glossary formula mutated | 12 of 31 at load, 31 of 31 in total | |

Inputs that are not detected do not move the reported value beyond its rounding
(`runs/R1/posthoc_undetected.py`). Examples are the hole mass in the Brus model, the gateway power
in F7, and paybacks reported to 2 decimals (0.04 yr has one significant digit). Prose and maths
notation (T, F, C, M) have no parser: no line of them can be checked by code.

### Expectations

| # | Outcome |
|---|---|
| E-A1 to E-A4 | met (weak tests: one smoke test per family was seen before they were written) |
| E-B1, E-B2, E-B3 | met |
| E-C1, E-C2, E-C4 | met |
| E-C3 | **not met**: BOILER and C8 rejected (predicted admitted). The criterion is stricter than predicted for rare briefs |
| E-D1, E-D2, E-D3, E-D5 | met after the corrections below (E-D1 and E-D2 were not met on the first execution) |
| E-D4 | **not met**: 93.3 % of S1 input changes detected (predicted ≥ 99 %); see post-hoc above |
| E-D6 | **not met** in part: 12 of 31 mutations caught at load (predicted ≥ 50 %); 31 of 31 caught in total |

### Deviations

1. Before the first execution, a unit test found an absolute tolerance floor of 1e-12 in SI units,
   which hid every error on energies in eV (1 eV = 1.6e-19 J). Removed.
2. The first execution (`result_first_run.json`) had 8 + 12 false alarms. Two codec defects with
   negative values: a negative claim lost its rounding tolerance, and a negative labelled value could
   not be cited. A rendering defect in section C: BRUS lines wrote PHOTON without PHOTON in the
   glossary. All three fixed; second execution `result_second_run.json`.
3. Post-hoc analysis of the misses (after seeing outcomes) found that bare numbers lost their
   trailing zeros (0.9000 read as 0.9) and that the tolerance was 0.6 instead of 0.5 units of the
   last digit. Fixed; third execution `result.json`. Expectations were not changed.

## 3. Pilot with language-model readers (`runs/R1/pilot_readers.py`)

Twelve messages, six of them with one value wrong by +8 %. One reader per format (Claude Sonnet, one
read of its packet, no code), same messages. An observation, not evidence.

| | T prose | F maths | S2 briefs |
|---|---|---|---|
| Packet tokens (o200k, glossary included) | 9,167 | 7,439 | **5,404** |
| q1, value read correctly | 12/12 | 12/12 | 12/12 |
| Errors flagged on the right line | 6/6 | 6/6 | 6/6 |
| False alarms | 0 | 0 | 0 |
| Deterministic checker on S2 | — | — | 6/6, 0 false alarms |

E-P1 and E-P3 met; **E-P2 not met**: the prose reader found all 6 errors (predicted at most 4). An
8 % error was easy to see, and one of them pushed a probability above 1. Smaller errors, weaker
models and longer messages are untested.

## 4. What this shows, and what it does not

- Briefs and citations cut message tokens by about 65 %. Including a cached glossary, the cut is
  55–59 % from 20 messages per session. Without caching the glossary must be small (per family) to
  pay.
- Morse-like or shorthand compression of characters costs 40 % (shorthand) to 480 % (Morse) more.
- The MDL rule admits what pays and rejects what does not, including unused chemistry and biology
  entries.
- The code catches every corrupted claim and unit and 0 false alarms, on any model and at no token
  cost. A strong reader caught the same 8 % errors in prose, so the advantage of the checker is
  certainty and price, not that readers are blind.
- Not shown: effect on solved tasks, behaviour of weaker or local models, the real tokenizer of the
  members, energy in joules. These need macro-phase 2 under the statistical rule (K6).

Run from `projects/PRJ-002`:

```
python -m pytest -q tests
python -B runs/R1/run_r1.py
python -B runs/R1/posthoc_undetected.py
```

## R2: the reviews applied (waves 1–4) and a tolerance study

Script `runs/R2/run_r2.py`; expectations hashed before the first execution
(`runs/R2/PREREG_SHA256.txt`). Same evaluation corpus as R1 (720 tasks). Messages carry one guard
digit on computed values.

| Wave | What changed | R2 outcome |
|---|---|---|
| 1 | Fail-closed checker (every exception → `language`), limits 1,000 chars / 512 nodes / 500 lines, `__` names reserved, non-finite values refused, label/object collision and repeated labels → `language`, two objects giving one parameter → `language`, diagnostics with recomputed/claimed/tolerance | 16 hostile inputs: 0 crashes, 16 rejected |
| 2 | Admission gate `mvl/oracle.py`: hand-written oracle on 200 random points + metamorphic properties; no oracle, no admission | 13/13 clean entries admitted; 31/31 R1 mutations rejected (12 at load, 19 by the gate) |
| 3 | Strict citation: task-data parameters must be cited (`@obj`), not written | Clean S2: 0/720 flagged. S1 in strict mode: 720/720 flagged `language` |
| 4 | Thesis phrases bound to the family; `mvl/decision.py` hands `pick:` and final values to the suite's verifier; one guard digit | Suite accepts 720/720 clean S2 (without guard: 664/720, rounding drift along chains). Wrong pick: checker alone 0/540, checker + suite 540/540 |

Tokens: median S2/T 0.345 → 0.352 with the guard digit. S2 detection of swapped references:
515 of 524; values, units and entry names 720/720 each.

Tolerance study (measurement only, nothing adopted; S1 non-strict, every input +2 %, 6,434 changes):

| Variant | False alarms / 720 | Detected |
|---|---|---|
| a. relative floor 2e-4 (current) | 0 | 83.7 % |
| b. no floor | 27 (F6) | 93.9 % |
| c. no floor, labels bound to recomputed value | 27 (F6) | 93.9 % |
| d. no floor, one guard digit | 113 (F6) | 98.7 % |

The remaining false alarms are structural: the F6 radius is an answer rounded to 4 decimals, so
`BRUS(R) == PHOTON(lam)` holds only to ~1e-5 eV. A tolerance propagated from input rounding is
needed, not a constant.

Expectations E-R2-1 to E-R2-10 met on the first execution. **E-R2-11 not met on the first
execution** (`result_first_run.json`): variant d gave 334 false alarms in F1, F6 and F7. Cause: a
rendering defect: in S1, intermediate values cited by label were written without the guard digit,
so the next step was recomputed from a different number. Fixed in `formats.arg()`; second
execution (`result_second_run.json`, = `result.json`): all 11 met, d's false alarms all in F6.

Still open: glossary version/hash in messages, the tolerance redesign, collection operators,
a writing pilot. See SPECIFICA.md §10–11.
