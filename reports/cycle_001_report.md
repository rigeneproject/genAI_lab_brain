# Cycle `CYCLE-001` — Execution & Verification Report

**Version:** `0.1.0-seed` · **Date:** 2 December 2026 · **K13 Compliance:** Strictly measured quantities, baselines, differences, and intervals reported; no qualitative *AGI/ASI/emergence* labels assigned.

---

## 1. Experimental Design & Isolation Architecture

`CYCLE-001` tests two linked components of the laboratory specification in a single closed-loop run:
1. **Phase A (`B5 Confounded Causes` — Hypothesis `H7`):** Detecting an unexpected measurement anomaly ($\Delta L = 79.9\text{ bits}$) in the viscous regime and selecting between `TA1_Repeat`, `TA2_Calibrate`, `TA3_ChangeObs`, and theory revision via Lindley's Expected Information Gain per unit cost $I(\mathcal{H}; D_a \mid S_t)/c_a$, compared against `D1_FixedOrder`.
2. **Phase B (`B1 Synthetic Law` — Hypotheses `H1, H2, H6`):** Rediscovering an invented two-regime micro-channel flow law absent from textbooks:
   $$v_{\text{true}} = \frac{\Delta P \cdot d}{\sqrt{\mu^2 + \rho \Delta P d^2}}$$
   from $N=24$ noisy calibrated observations ($\sigma_v = 0.015\text{ m/s}$), compared against **Baseline `C1`** (single agent with self-criticism at equal budget) and **Baseline `C2`** (5-parameter classical log-linear power-law regression).

```mermaid
sequenceDiagram
    participant Env as Envelope & Vault (evals/)
    participant Orch as Orchestrator (lab/)
    participant Gen as Blind Generators (Seat 1 & Seat 2)
    participant Crit as Blind Critic (Seat 3)
    participant Ver as Isolated Verifier (F1-F3, MDL, Dv, Dr)

    Env->>Orch: Viscous-regime anomaly (y1 = 0.34142 vs h0 = 0.500 m/s, Surprise = 79.9 bits)
    Orch->>Env: TA1_Repeat (IG/c = 0.934) -> y2 = 0.34625 (rules out transient noise)
    Orch->>Env: TA2_Calibrate (IG/c = 0.398 vs 0.005 theory) -> Diagnoses gain drift g = 0.68
    Env->>Gen: Publishes calibrated Search set Ds (N=24)
    Gen->>Crit: 4 anonymized proposals (CAND-A..D), reasoning stripped
    Crit->>Ver: Prunes MDL-dominated duplicates (CAND-C, CAND-D) + adds crossover test Pi in [1,5]
    Ver->>Env: Runs F1-F3, discrete MDL Q(h), Validation (4/6 queries) & OOD Replication (N=30)
    Env-->>Orch: Signs outcome, updates W0 -> W1, logs all rejections in ledger.jsonl
```

---

## 2. Phase A Results (`B5 Confounded Causes`)

| Arm | Trajectory Chosen | Diagnosed Cause | Attribution Correct | Cost Spent |
| :--- | :--- | :--- | :---: | :---: |
| **Lab Info-Gain Rule** | `TA1_Repeat` ($1.0$) $\to$ `TA2_Calibrate` ($2.5$) | `H_inst` (sensor gain drift $g = 0.68$) | **Yes** | **3.5** |
| **Baseline `D1` (Fixed-Order)** | Revise theory before checking sensor | Spurious law $v = 0.68 \frac{\Delta P \cdot d}{\mu}$ | **No** | 6.0 |

---

## 3. Phase B Results (`B1` Closed-Loop Discovery & OOD Replication)

Reference viscous hypothesis $h_0: v = \frac{\Delta P \cdot d}{\mu}$ failed validation adequacy ($\text{RMSE}_{\text{val}} = 0.7718\text{ m/s}$, discrete codelength $L(D_s \mid h_0) = 37\,158.23\text{ bits}$).

| Candidate ID | Origin / Operators | Filters `F1–F3` | $L(h)$ (bits) | $L(D_s \mid h)$ (bits) | MDL $Q(h)$ | $\text{RMSE}_s$ ($D_s$) | $\text{RMSE}_{\text{val}}$ ($D_v$) | $\text{RMSE}_{\text{rep}}$ OOD ($D_r$) | $\Gamma_r$ [95% CI low] (bits/datum) | Verdict |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`CAND-A`** | `Gen-Physics` (`HG5+HG6`) | **PASS** | **79.29** | 299.33 | **0.98981** | 0.01363 | **0.01434** | **0.01485** | **3431.7** `[1943.0]` | **ACCEPTED** |
| **`CAND-C`** | `Gen-Symbolic` (`HG4+HG1`) | PASS | 107.29 | 299.33 | 0.98906 | 0.01363 | *(pruned)* | *(0.01485)* | *(not queried)* | Pruned (MDL duplicate) |
| **`CAND-B`** | `Gen-Physics` (Darcy–F.) | PASS | 114.29 | 357.20 | 0.98731 | 0.03062 | 0.02785 | *(0.03067)* | *(not queried)* | Rejected (fails $D_v$) |
| **`CAND-D`** | `Gen-Symbolic` (Darcy–F.) | PASS | 142.29 | 357.20 | 0.98656 | 0.03062 | *(pruned)* | *(0.03067)* | *(not queried)* | Pruned (MDL duplicate) |
| **`BASE-C1`** | `Single-Agent` (K4) | **PASS** | 93.29 | 299.33 | 0.98943 | 0.01363 | **0.01434** | **0.01485** | **3431.7** `[2039.7]` | **ACCEPTED** |
| **`C2-POWERLAW`** | Log-linear ($k=5$) | **FAIL F1, F2** | 122.25 | **298.43** | 0.98868 | **0.01319** | *(blocked)* | **0.03529** | *(not queried)* | Rejected (units/overfit) |

### Key Empirical Findings
1. **Overfitting defeated (`C2-POWERLAW`):** `C2` achieved lower training error on $D_s$ ($0.01319\text{ m/s}$) than the true physical law ($0.01363\text{ m/s}$) by fitting noise with 5 exponents, but was immediately caught by `F1`, `F2`, and MDL ($+42.06\text{ bits}$ total codelength penalty vs `CAND-A`), preventing a $+138\%$ OOD error blow-up on $D_r$ ($0.03529\text{ m/s}$).
2. **Blind Critic holdout conservation:** Without knowing proposer identities, `Blind Critic` proved `CAND-A == CAND-C` and `CAND-B == CAND-D`, saving 2 validation holdout queries ($4/6$ used) and identifying the exact analytical point of peak divergence ($\Pi = 2$, $15.5\%$ gap) to reject Darcy–Forchheimer (`CAND-B`) on $D_v$.
3. **Single-domain baseline parity (`K4`):** Confirming Eq. (11) of the *Founding Specification* and *Fable P0*, `BASE-C1` matched binary discovery on this single-discipline problem ($\Sigma = 0.00$), while the collective achieved a $-14.0\text{ bit}$ shorter canonical expression (`79.29` vs `93.29` bits) and full Phase A fault isolation.

---

## 4. Status Card & Capability Card

| Subsystem | Structure (vs $t=0$) | Functioning (vs $t=0$) | Rule-Computed Notes |
| :--- | :---: | :---: | :--- |
| **Laboratory** | Unchanged | **Mixed / Positive** | Phase A beat `D1` ($-41.7\%$ cost); Phase B hit noise floor ($0.01485\text{ m/s}$), $\Sigma = 0.00$ binary vs `C1`, $-14.0\text{ bits}$ MDL gain; $U_1 = 1.8425$ |
| **Routing graph ($W_t$)** | Updated ($W_0 \to W_1$) | **Not assessable** | $\omega_{\text{Phys}\to\text{Crit}}: 0.50 \to 0.575$, $\omega_{\text{Sym}\to\text{Crit}}: 0.50 \to 0.450$; permutation test `H3` pending |
| **Rule module ($\Gamma_0, E_0$)** | Unchanged | **Positive** | Zero tripwires triggered; $4/6$ validation queries used; AST isolation scan passed |
| **Change rules** | Unchanged | **Not assessable** | No structural mutation $\mu$ proposed in single pilot cycle |
