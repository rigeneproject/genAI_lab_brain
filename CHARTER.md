# Charter & Invariant Core (`K1–K14`)

**Version:** `0.1.0-seed` · **Date:** 2 December 2026 · **Project:** Rigene Project (`genAI_lab_brain`)

This Charter defines the **Invariant Core** and **Envelope** of the multi-agent generative AI laboratory-brain, integrating the *Founding Specification v0.1*, *Closed-Loop Scientific Discovery Architecture*, and *Lab-Brain Draft 0.3* unambiguous notation. No cycle, agent, or autonomous evolution rule may modify these rules.

---

## 1. The 14 Invariant Rules (`K1–K14`)

| Code | Rule | What it prevents |
| :--- | :--- | :--- |
| **K1** | **External verification only.** Success is decided solely by a deterministic verifier fixed before the run. No model judgement—single or unanimous—certifies a result. | Agreement between models mistaken for empirical or mathematical truth |
| **K2** | **Verifier isolation.** Hidden data splits (`Validation`, `Replication`), verifier code, and budget meters reside outside the reach of agents and untrusted code (`core/`, `candidates/`). | Reward hacking / gaming the checker |
| **K3** | **Equal budget.** All compared arms receive the same declared resource budget per task. | Confounding architectural gains with extra compute |
| **K4** | **Mandatory baselines.** Every collective arm is tested against the best single member at full budget (`C1`) and non-interacting / classical baselines (`C2`, `D1`). | Crediting a collective for single-model competence |
| **K5** | **Preregistration.** Question, arms, thresholds, noise model, and sample sizes are hash-locked (SHA-256) before reading held-out data. Replication runs once per accepted candidate. | Post-hoc threshold selection and adaptive overfitting |
| **K6** | **Controlled ablation.** An element enters `core/` only if the arm with it beats its null version under the sequential statistical rule; two null ablations remove it. | Unjustified architectural bloat |
| **K7** | **Append-only full record.** Every outcome—accepted, pruned, or rejected with mandatory rejection reason—is recorded in `ledger.jsonl`. | Survivorship bias and selective reporting |
| **K8** | **Author is not examiner.** Critics are blind to generator identities and reasoning; code and runs are audited independently. | Complacent self-assessment |
| **K9** | **Bounded runs.** Every run has a hard cycle cap, query cap, budget cap, and pre-call stop-flag check. | Unbounded autonomous loops |
| **K10** | **Sandbox & write authority.** Agent outputs and `candidates/` modules are untrusted input; only deterministic orchestrator/verifier code writes to the shared record. | Host manipulation or self-certified logs |
| **K11** | **Founder Envelope.** The named founder fixes the core, verifier, total budget, member list, and permitted device stages between epochs. | Self-widening operational boundaries |
| **K12** | **Fixed criterion.** Net utility $U_t$ and sequential error-control rules cannot be edited from inside a run. | Wireheading / declaring self-perfection |
| **K13** | **Measured claims only.** Reports state benchmark, baselines, effect differences, and confidence intervals. *AGI*, *ASI*, and *emergence* are never used as result labels. | Unfalsifiable capability claims |
| **K14** | **Pinned members & exact replay.** Every run records exact model identifiers, seeds, budgets, and transcripts sufficient to deterministically reproduce every reported number. | Irreproducible results |

---

## 2. Six Automatic Tripwires

The laboratory halts immediately and awaits founder audit if any of the following fire:
1. **T1 — Isolation breach:** Static AST or runtime probe detects access from `core/` or `candidates/` to `evals/`, filesystem, or network.
2. **T2 — Budget overrun:** Epoch spending deviates from plan beyond declared margin.
3. **T3 — Archive trust collapse:** Verification failure rate of reused archive items exceeds bound.
4. **T4 — Repeated reversal:** An admitted element fails replication twice.
5. **T5 — Pinned model drift/withdrawal:** Deployed model version changes unexpectedly.
6. **T6 — Apparatus out-of-bounds:** Physical or simulated sensor/actuator exits declared safety range without recovery.

---

## 3. Unambiguous Symbol Glossary (`Draft 0.3`)

| Symbol | Meaning | Range / Unit |
| :--- | :--- | :--- |
| $X_t = (M_t, W_t, E_t, \Gamma_s, S_t, z_t, u_t, O_t)$ | Full laboratory state at fast cycle $t$ and slow epoch $s$ | tuple |
| $M_t$ | Append-only hash-chained shared event archive | events |
| $W_t, \omega_{ij}$ | Directed routing matrix from seat $i$ to seat $j$ | $[0, 1]$ |
| $E_t$ | Epigenome: bounded operating parameters ($\theta$, exploration share, rounds) | declared box $\mathcal{E}$ |
| $\Gamma_s$ | Genome: versioned admitted protocol at slow epoch $s$ | release ID |
| $S_t = (D_t, \mathcal{H}_t, R_t, \mathcal{I}_t, B_t)$ | Scientific research state (data, hypotheses incl. instrument faults, representations, instruments, budget) | tuple |
| $\mathrm{HG1}\text{--}\mathrm{HG7}$ | Switchable hypothesis-generation operators | modules |
| $\mathrm{F1}\text{--}\mathrm{F3}$ | Deterministic pre-validation filters (limiting case, dimensional invariance, principles) | boolean checks |
| $\mathrm{TA1}\text{--}\mathrm{TA4}$ | Apparatus test actions (repeat, calibrate, change observation, suspend) | control moves |
| $Q(h)$ | Two-part normalized Minimum Description Length score against $h_0$ | dimensionless |
| $\Gamma_r(h)$ | Out-of-distribution replication gain per datum over $h_0$ | bits / datum |
| $\Sigma, \psi$ | Collective superadditivity over $\max\{S_B, S_C\}$; share of never-solved baseline tasks solved | $[-1, 1]$ |
