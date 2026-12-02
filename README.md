# `genAI_lab_brain`

**Seed Architecture & Executed Closed-Loop Simulation (`v0.1.0-seed`)**  
*Rigene Project — Multi-Agent Generative AI Laboratory & Digital Brain*

`genAI_lab_brain` implements the foundational seed architecture and first executed closed-loop pilot cycle (`CYCLE-001`) specified in:
- *Founding specification for a multi-agent generative AI laboratory: organisation, mathematical model, discovery method and capability yardstick* (`v0.1`, Dec 2026)
- *A closed-loop multi-agent architecture for computational scientific discovery: heuristic operators, external verification and minimum description length selection* (Dec 2026)
- *Building an autonomous GenAI lab-brain — Draft 0.3* (unambiguous symbol schema & tiered holdout accounting)

---

## Core Design Principles

1. **External Verification Only (`K1`, `K2`):** Language models propose and critique; they never certify truth. Only the isolated deterministic verifier in `evals/` accesses hidden `Validation` and out-of-distribution `Replication` splits or signs outcomes.
2. **Strict Process & Import Isolation (`K10`, Tripwire `T1`):** Modules in `core/` and `candidates/` are AST-scanned prior to execution and can import **only** `lab/` (no path to `evals/`, filesystem, subprocesses, network, or dynamic `eval`/`exec`).
3. **Envelope-Bounded Evolution (`K11`, `K12`):** Three-timescale dynamics (`Fast` Boltzmann proposal selection, `Medium` verified-reuse routing plasticity $W_t$ and bounded epigenetic projection $E_t$, `Slow` paired-task protocol admission $\Gamma_s$) operate inside an immutable Founder Envelope.
4. **Two-Level Closed-Loop Discovery:**
   - **Instrument & Observation Control (`TA1–TA4`, Benchmark `B5`):** When surprise $\Delta L$ fires, the orchestrator maximizes Lindley's expected information gain per unit cost $I(\mathcal{H}; D_a \mid S_t)/c_t$, explicitly modeling sensor faults alongside physical hypotheses.
   - **Hypothesis Generation, Filtering & MDL Selection (`HG1–HG7`, `F1–F3`, Benchmark `B1`):** Blind generators and blind critics propose and prune symbolic laws scored by discrete two-part Minimum Description Length $Q(h)$ and tested once on fresh OOD replication data.

---

## Repository Layout

```text
genAI_lab_brain/
├── CHARTER.md                       # Invariant Core (K1–K14), Tripwires T1–T6 & Draft 0.3 Glossary
├── TASK_REGISTER.md                 # Hypotheses H1–H9 and current evidentiary status
├── prereg/
│   └── prereg_cycle_001.json        # SHA-256 hash-locked preregistration for CYCLE-001
├── lab/                             # Shared runtime (the ONLY package importable by core/ & candidates/)
│   ├── types.py                     # Seat, HypothesisRecord, Epigenome, EnvelopeConfig, LabState
│   ├── budget.py                    # BudgetMeter, verification reserve & pre-call STOP flag guard
│   ├── record_store.py              # Append-only SHA-256 hash-chained event ledger M_t
│   └── state.py                     # 3-timescale updates + Heterogeneity, Eigen & Composition laws
├── evals/                           # Trusted Envelope evaluation & verification harness
│   ├── isolation.py                 # AST static & hostile-probe scanner (Tripwire T1)
│   ├── apparatus.py                 # Stage-0 thermo-fluidic simulator + Phase A (B5) controller
│   ├── filters.py                   # F1 (viscous limit), F2 (SI unit invariance), F3 (principles)
│   ├── mdl.py                       # Safe AST formula evaluator & discrete two-part MDL Q(h)
│   ├── baselines.py                 # DeterministicStubMember & C2 5-param log-linear power law
│   └── verifier.py                  # IsolatedVerifier, HoldoutLedger & Clopper–Pearson bound
├── core/                            # Admitted elements (empty at seed start per K6 / §10)
├── candidates/                      # Candidate operator specs under test (imports only lab/)
│   └── cycle_001_operators.py
├── artifacts/cycle_001/             # Recorded subagent transcripts, Ds, ledger & signed outcome
├── reports/
│   └── cycle_001_report.md          # Detailed scientific report, Status Card & Capability Card
├── scripts/
│   └── run_cycle_001.py             # Deterministic end-to-end runner & K14 transcript replay
└── tests/
    └── test_harness_and_cycle001.py # Hostile probe, invariant core & dual-execution replay tests
```

---

## Quickstart

Requires **Python 3.10+** (zero external dependencies):

```bash
# 1. Run Step 2 Harness acceptance tests (including hostile isolation probes & dual replay)
python -m unittest discover -s tests -t . -v

# 2. Re-execute Cycle 001 end-to-end and regenerate signed artifacts
python scripts/run_cycle_001.py
```

---

## Summary of `CYCLE-001` Results

See [`reports/cycle_001_report.md`](reports/cycle_001_report.md) for the full data and cards:
- **Phase A (`B5 Confounded Causes`):** Surprise ($\Delta L = 79.9\text{ bits}$) triggered `TA1_Repeat` $\to$ `TA2_Calibrate`, isolating a sensor gain fault ($g = 0.68$) at cost `3.5` vs baseline `D1` failure at cost `6.0` ($-41.7\%$ cost).
- **Phase B (`B1 Synthetic Law`):**
  - `Gen-Physics` (`HG5+HG6`) discovered the exact zero-parameter governing law $v = \frac{\Delta P \cdot d}{\sqrt{\mu^2 + \rho \Delta P d^2}}$ (`CAND-A`, $Q_{\text{MDL}} = 0.98981$, OOD $\text{RMSE}_{\text{rep}} = 0.01485\text{ m/s}$ matching sensor noise $\sigma_v = 0.015\text{ m/s}$, $\Gamma_r = 3431.7\text{ bits/datum}$).
  - `Blind Critic` identified exact algebraic equivalence classes (`CAND-A == CAND-C`, `CAND-B == CAND-D`), pruning MDL-dominated duplicates and saving $33\%$ of the validation holdout query budget ($4/6$ used).
  - Classical 5-parameter power-law regression (`C2-POWERLAW`) overfit the search noise ($\text{RMSE}_s = 0.01319\text{ m/s}$) but was blocked pre-validation by `F1` and `F2`, preventing a $+138\%$ OOD error degradation ($\text{RMSE}_{\text{rep}} = 0.03529\text{ m/s}$).
  - Consistent with Eq. (11) of the *Founding Specification* on single-discipline tasks, single-agent baseline `C1` also found the valid law ($\Sigma = 0.00$ binary), with `CAND-A` achieving a $-14.0\text{ bit}$ shorter MDL codelength (`79.29` vs `93.29` bits).
