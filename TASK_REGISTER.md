# Task & Hypothesis Register (`H1–H9`)

Tracks the falsifiable hypotheses of the *Founding Specification* and their current empirical status in `genAI_lab_brain`.

| ID | Hypothesis | Falsification Criterion | Status | Evidence / Run |
| :--- | :--- | :--- | :--- | :--- |
| **H1** | **Collective superadditivity ($\Sigma > 0$)** | Collective does not beat both `C1` (best single member at full budget) and non-interacting ensemble at equal budget | **Pilot tested (1 task, single-domain)** | `CYCLE-001` (`B1-THERMOFLUID-001`): $\Sigma = 0.00$ binary ($1/1$ vs $1/1$, confirming single-discipline model prediction), $-14.0\text{ bits}$ MDL codelength gain; multi-discipline ($m \ge 3$) study pending |
| **H2** | **Disciplinary lenses & blind roles** | Removing blind critic or lens does not lower results | **Pilot signal** | `CYCLE-001`: `Blind Critic` pruned 2 algebraic duplicates (`CAND-C`, `CAND-D`), saving $33\%$ of validation holdout queries ($4/6$ vs $6/6$) |
| **H3** | **Neuroplastic routing ($W_t$)** | Adaptive routing $\omega'_{ij}$ does not beat permuted weights | **Not yet tested** | `CYCLE-001` updated $W_0 \to W_1$ ($\omega_{\text{Phys}\to\text{Crit}} = 0.575$); permutation control scheduled after Step 5 |
| **H4** | **Epigenetic regulation ($E_t$)** | Projected regulation does not beat random bounded settings | **Not yet tested** | Infrastructure implemented in `lab/state.py` |
| **H5** | **Envelope-bounded self-improvement** | Zero proposals admitted within declared window or isolation probe fails | **Harness verified** | Step 2 AST/runtime hostile probes active in `evals/isolation.py`; `core/` starts empty |
| **H6** | **Discovery operators (`HG1–HG7`, `F1–F3`)** | Gain $< 20\%$ over strong baselines on `B1` factorial study | **Pilot tested** | `CYCLE-001`: `F1+F2+MDL` blocked 5-parameter overfitted `C2-POWERLAW` ($\text{RMSE}_s = 0.01319$, OOD $\text{RMSE}_{\text{rep}} = 0.03529$) and isolated exact law (`CAND-A`, OOD $\text{RMSE}_{\text{rep}} = 0.01485$) |
| **H7** | **Apparatus & choice of move (`TA1–TA4`)** | Lindley info-gain rule does not beat `D1–D3` by $\ge 15$ pp on `B5` | **Pilot supported** | `CYCLE-001` Phase A (`B5`): `TA1 -> TA2` diagnosed sensor gain drift ($g=0.68$) at cost $3.5$ vs `D1` failure at cost $6.0$ ($-41.7\%$ cost) |
| **H8** | **Beyond-resampling capability ($\psi > 0$)** | 95% CI of $\psi$ includes $0$ | **Open** | Requires multi-competence benchmark suite ($N \ge 200$) |
| **H9** | **Mathematical-empirical co-evolution** | Dynamical model ranks candidate changes no better than historical mean | **Open** | Equations implemented in `lab/state.py` |
