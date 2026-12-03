# PRJ-001 — Verifiable applied tasks and the initial skill corpus of the laboratory-brain

Submitted on 3 December 2026 by the founder. Status: **macro-phase 1 completed** (mathematical and
simulated, in the building agent's cloud workspace); **macro-phase 2 not started** (local machine).
Nothing in this project is admitted, and nothing here measures a member of the laboratory.

## 1. The request, and what the project makes of it

The founder asked for a project that the laboratory can work on which (a) helps the laboratory-brain
develop along the measurable path that the reference documents give to "toward AGI and the
technological singularity", (b) creates the initial corpus of skills, and (c) is useful to
companies, research bodies and governments in generative agentic AI, IoT, robotics,
nanotechnology, smart cities, the ecological footprint and climate change, the Agenda 2030 goals
and digitalisation.

The reference documents fix what (a) can mean. By K13 no result is labelled AGI, ASI or
singularity. The definition of AGI and ASI measures **coverage** of a declared task space against
human references, by domain. The singularity draft defines, for a bounded laboratory, a
**micro-singularity test** (its section 8.4): a preregistered capability index K measured at equal
budget per cycle, an estimate of the returns exponent m with its interval, and three arms (the
self-modifying loop, a loop whose improvements are not fed back, and random modification).

Both need the same scarce input: **fresh tasks with deterministic verifiers, across several
domains and at increasing lengths**. The test laboratory has 496 held-out tasks, enough for two
admission experiments. This project builds that input in the fields the founder named, and the
skills that solving it produces.

## 2. Record of the submission (step 1 of the procedure)

| Field | Content |
|---|---|
| Question | Can the laboratory raise, at equal budget, its verified success on applied decision tasks in eight fields, by skills extracted from its own work, and can that rise be measured well enough to apply the micro-singularity test? |
| What counts as an answer | Shares of tasks solved, judged by the suite's deterministic verifiers, with intervals; an estimate of m with its interval and the number of doublings it rests on |
| Verifiers | One per family, in `suite/`. Each recomputes the quality of any submitted answer from the public data (feasibility, optimality, reported value). Hidden data stays in the key file |
| Disciplines | Building physics; energy and power systems; emissions accounting and life-cycle assessment; instrumentation and causal reasoning; robotics and motion planning; operations research; public statistics and indicator methodology; quantum physics and materials chemistry; reliability engineering and agent design |
| Falsifier | In macro-phase 2: the skills do not raise success over their null version at equal budget; or the measurement design cannot reach the power it was designed for |

## 3. The suite: eight families of verifiable tasks

| Family | Fields | What a task asks | Competences | Verifier |
|---|---|---|---|---|
| F1 | smart city, climate | Choose insulation options and heating system under a budget for least annual CO2 | building physics, emissions, optimisation | recomputes emissions; any optimal choice passes |
| F2 | IoT, smart city | Diagnose each sensor among five causes, or answer "undetermined" where causes are confounded | instrumentation, statistics, causal reasoning | hidden cause per sensor |
| F3 | smart city, energy, climate | Schedule electric-vehicle charging under a site cap for least emissions | power systems, network optimisation, emissions | feasibility and optimum by min-cost flow |
| F4 | robotics | Least-energy path of a battery-limited robot with chargers | motion planning, graph search, energy | path legality and optimum |
| F5 | Agenda 2030, digitalisation | Indicators 7.1.1, 17.8.1 and 11.6.2 (simplified definitions given) from district data with missing values | statistics, indicator methodology, data | values within 0.006 |
| F6 | nanotechnology | Quantum-dot radius for a target emission wavelength (Brus model) | quantum physics, materials, numerics | radius within 0.01 nm |
| F7 | IoT, ecological footprint | Carbon payback and lifetime net saving of IoT energy-management deployments | life-cycle assessment, IoT, energy | option and values |
| F8 | agentic AI | Retries and checks of a multi-step agent pipeline for the best utility | reliability, decision theory, agent design | optimum by exhaustive search |

Difficulty has eight levels; each level doubles the size of the task and the **assumed** human
time (5 minutes at level 1, 640 at level 8). No human reference has been measured, so the suite
can report shares solved and a horizon in assumed minutes, never a percentile of people.

Seeds below 1,000,000 are for calibration and worked examples; held-out tasks use seeds from
1,000,000 on and each is used once. `python -m suite.cli export` writes the member file and the
key file; `python -m suite.cli verify` scores answers against the key.

## 4. The initial skill corpus

24 candidate skills, listed with the fields of reference sheet 17 in `skills/manifest.json`.

| Kind | Skills | Status |
|---|---|---|
| Tools | SK-T01 energy and emissions; SK-T02 exact optimisation (subsets, assignments, min-cost flow, shortest path with a battery); SK-T03 indicators with a missing-data rule; SK-T04 root finding and the Brus model; SK-T05 reliability of agent steps and carbon payback; SK-T06 identifiability and diagnosis | Candidate. 19 tests by the same author; tools pass the verifier on 1,600 of 1,600 tasks once composed. Tests by a tester that did not write them are still due (K8) |
| Procedures | PR01 build a task family with a verifier; PR02 units before arithmetic; PR03 identifiability before diagnosis; PR04 exact before heuristic; PR05 protocol of a model run; PR06 power before measurement; PR07 governing text word for word; PR08 tests that separate close variants; PR09 reserve the complete path; PR10 skill hygiene | Candidate. Enter only after a trial against the text in force |
| Worked examples | One verified example per family (seed 0, level 2) | Candidate. Verified records |

Four procedures come from earlier work of the project (runs M0 to M9 of GenAI_Lab, pilots P0 and
P1); the rest were extracted from this submission. The extraction record is
`extraction/EXTRACTION-001.json`. Describing the whole corpus to a seat would cost about 6,600
tokens per call: the corpus must be retrieved by sub-problem and never listed whole.

## 5. What macro-phase 1 found

Run R1, with its expectations and outcomes, is in `runs/R1/README.md`. In short:

1. The suite is sound as an instrument: 1,600 of 1,600 reference answers pass, 1,599 of 1,600
   mutated answers fail, no junk passes, nothing hidden leaks into the member view.
2. The run found a defect in one of its own skill tools, which was corrected and covered by a test.
3. With the two local members (assumed error correlation 0.4) **interaction is not predicted to
   pay** on these three-competence tasks unless integration efficiency is at least 0.91.
4. **The micro-singularity test needs an adaptive measurement schedule and about 10,000 fresh
   tasks** to certify m = 1.2 at about 88 % power (37,000 for m = 1.5). With a fixed schedule a fast
   takeoff is not estimable at all.
5. **A closed suite saturates** at about 1.6 doublings of the index, below the 4 the test needs.
   The loop stays open only if new families and levels keep entering, which is a decision of the
   envelope.

## 6. Macro-phase 2: what crosses to the local machine

The package is `package/`: predictions locked by hash (`PREDICTIONS.json`), a draft
preregistration of the first two local experiments (`PREREG-DRAFT.md`), and the hand-off manifest
with the SHA-256 of every file (`HANDOFF.json`). Before anything runs locally:

1. A session on another model reads this project (K8), as the procedure requires.
2. The founder decides the points of section 8.
3. The suite and the tools pass the harness gates of the laboratory (sandbox, static checks).

## 7. Usefulness outside the laboratory

What exists now, and what it is not:

- **A benchmark for agentic AI on sustainability and digitalisation decisions**, with exact
  verifiers, eight fields and scalable difficulty. Companies, research bodies and public
  administrations can use it to test whether an agentic system gets such decisions right before
  trusting it. The data are synthetic, and some definitions are simplified (the Agenda 2030
  indicators are the simplified forms stated in each task, not the official methodology).
- **Verified calculators**: retrofit emissions, EV charging for least emissions, carbon payback of
  IoT deployments, indicator aggregation with missing data, quantum-dot sizing, sensor diagnosis
  with confounded causes, reliability of agent pipelines. They are exact for the models stated;
  the models are simplifications of real systems.
- **Procedures** for building verifiable tasks in a new domain (PR01) and for measuring an
  improvement before claiming it (PR05, PR06): these transfer to any organisation evaluating AI.

## 8. Decisions for the founder

1. **Independent review of the suite.** The suite and the skill tools were written by the same
   session. Under the three conditions of the founding specification for generated benchmarks,
   the suite may measure members and the collective (H1), but it cannot admit *these* tools. Either
   a session on another provider re-derives the verifiers of the families the tools cover, or the
   tools are admitted on families written by another session.
2. **Where the second execution of a run happens**: a second cloud workspace (as here) or the
   notebook.
3. **The task space**: whether the eight families enter the envelope, and whether new families
   may be added between epochs to keep the loop open.
4. **The measurement design** of the micro-singularity test (adaptive schedule, about 8
   measurements per doubling, tasks per measurement), to be preregistered.

## 9. Evaluation of the four systems

Term of comparison: the state described in the reference sheets this morning, before this
project. Functioning is "not assessable" where nothing ran on real members.

| System | Structure | Functioning |
|---|---|---|
| Laboratory | **Positive**: a generator of fresh verified tasks in eight fields, with a member/key split and a command line for the local phase | **Positive in the model**, not assessable on members: the audit passed and the run caught a defect in its own tool |
| Brain system | Unchanged | Not assessable. In the model, interaction is predicted not to pay with two correlated members: a **negative** prediction to test |
| Genetic and epigenetic system | **Positive**: the skills module has its first contents, with manifest, hashes, scope and falsifiers | Not assessable: no skill has been through a trial |
| Evolutionary model | **Positive**: the micro-singularity test now has a measurement design and a cost | **Negative in the model**: a closed suite saturates below the test's window; the loop needs the envelope to open the task space |

## Layout

```
suite/        verifier side: common.py, families/f1..f8, cli.py   (never imported by skills/)
skills/       tools/, tests/, procedures/, examples/, manifest.json
runs/R1/      run_r1.py, posthoc_adaptive_schedule.py, make_corpus_records.py, results, README
extraction/   EXTRACTION-001.json
package/      PREDICTIONS.json, PREREG-DRAFT.md, HANDOFF.json
```

Standard library only; Python 3.10 or later. Suggested place in the repositories:
`genAI_lab_brain/projects/PRJ-001/`.
