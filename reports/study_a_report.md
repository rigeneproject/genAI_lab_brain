# Study A (`STUDY-A-B5-001`) & Step 0 Commissioning Report

**Specification Version:** `0.3.0` · **Date:** 2 December 2026 · **Track:** A (`genAI_lab_brain`, decoupled research-policy testbed)  
**Preregistration SHA-256:** `e9de96240ee7252c0d2223bf7bf13f0d7603618d76276110a59ecfdb2782b6ba`

---

## 1. Commissioning Scope (`Step 0` + `Benchmark B5`)

Following Specification `v0.3` (§8, Appendix D), Study A evaluates the laboratory's diagnostic **choice-of-move controller** (`TA1–TA4`) across **50 randomized episodes** spanning all five confounded-cause families of Benchmark `B5` ($10$ episodes per family, budget cap $B = 8.0$ units/episode), together with **Step 0 pairwise failure-correlation screening** ($\hat{\rho}_{\text{err}}, \hat{n}_{\mathrm{eff}}$) and a **live blinded frontier-LLM informational-parity panel** (`D3_Frontier_LLM_Parity`).

---

## 2. Step 0 — Pairwise Error Correlation ($\hat{\rho}_{\text{err}}$) & Canary Drift Gate

- **Provider-Drift Canary (`Tripwire T5`):** $32/32$ exact hash matches (`mismatch_rate = 0.0`, `tripwire_T5_drift = false`).
- **Step 0 Failure Correlation (`n = 4` distinct policy/ablation seats across 50 shared tasks):**
  - Mean pairwise failure correlation: $\hat{\rho}_{\text{err}} = \mathbf{0.3688} \le 0.80$ (**Gate Passed**)
  - Effective independent judgements: $\hat{n}_{\mathrm{eff}} = \frac{4}{1 + 3(0.3688)} = \mathbf{1.899}$
  - Empirical common-failure floor across non-optimal policies: $16.0\%$

---

## 3. Study A (`B5`) Stratified Results & Single-Component Ablations ($N = 50$)

| Policy / Ablation Arm | Overall Accuracy | Mean Cost | `system_drift` | `instrument_fault` | `missing_variable` | `unforeseen_fault` | `control_noise` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **`Lab_Full_Rule`** *(Lindley IG/c + `H_inst` + `int` + Adequacy)* | **96.0%** | $5.02$ | **1.00** | **1.00** | **1.00** | **0.80** | **1.00** |
| **`D1_FixedOrder`** *(Revise theory first)* | 20.0% | $3.50$ | 1.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| **`D2_Random`** *(Uniform random admissible)* | 26.0% | $3.92$ | 0.30 | 0.20 | 0.30 | 0.10 | 0.40 |
| **`D3_NoRule_Parity`** *(Structured heuristic, no IG/c)* | 62.0% | $4.35$ | 1.00 | 1.00 | 0.70 | 0.00 | 0.40 |
| **`Abl1_NoAdequacyCheck`** *(Drops residual adequacy gate)* | 76.0% | $5.20$ | 1.00 | 1.00 | 1.00 | **0.00** | 0.80 |
| **`Abl2_NoInstrumentHyp`** *(Drops `H_inst` from $\mathcal{H}$)* | 76.0% | $3.52$ | 1.00 | **0.00** | 1.00 | 0.80 | 1.00 |
| **`Abl3_NoInterventionMark`** *(Drops Pearl `obs/int` tag)* | 56.0% | $4.33$ | 1.00 | **0.20** | **0.50** | **0.20** | 0.90 |

### Paired Bootstrap Comparisons & Holm (1979) Multiplicity Adjustment

| Paired Comparison (`Lab_Full_Rule` minus Comparator) | $\Delta$ Accuracy | 95% Paired Bootstrap CI | $p_{\text{Holm}}(\Delta > 0)$ | $p_{\text{Holm}}(\Delta > +0.15)$ |
| :--- | :---: | :---: | :---: | :---: |
| **vs. `D1_FixedOrder`** | **+76.0 pp** | $[+64.0\%,\ +88.0\%]$ | `0.00150` | **`0.00075`** |
| **vs. `D2_Random`** | **+70.0 pp** | $[+56.0\%,\ +82.0\%]$ | `0.00150` | **`0.00075`** |
| **vs. `D3_NoRule_Parity`** *(best heuristic baseline)* | **+34.0 pp** | $[+22.0\%,\ +48.0\%]$ | `0.00150` | **`0.00125`** |
| **vs. `Abl1_NoAdequacyCheck`** | **+20.0 pp** | $[+10.0\%,\ +32.0\%]$ | `0.00150` | — |
| **vs. `Abl2_NoInstrumentHyp`** | **+20.0 pp** | $[+8.0\%,\ +32.0\%]$ | `0.00150` | — |
| **vs. `Abl3_NoInterventionMark`** | **+40.0 pp** | $[+26.0\%,\ +54.0\%]$ | `0.00150` | — |

---

## 4. Key Scientific Insights

1. **Selective surgical failure of each ablation:** Every element of the v0.3 choice rule isolates a distinct failure mode—removing the absolute adequacy check (`Abl1`) leaves known parametric families intact ($1.00$) while collapsing to **$0.00$** on `unforeseen_fault`; removing instrument hypotheses (`Abl2`) collapses exclusively on `instrument_fault` (**$0.00$**); removing Pearl's `observational`/`interventional` causal tag (`Abl3`) causes the steepest drop (**$-40.0\text{ pp}$**), confounding instrument bias with phenomenon drift.
2. **Live Blinded Frontier-LLM Informational-Parity Panel (`D3_Frontier_LLM_Parity`):** When an isolated frontier reasoning model receives **strict informational parity** (identical explicit $\sigma = 0.05\text{ Hz}$ error models, action costs, and `obs`/`int` causal tags in structured text; see [`artifacts/study_a/d3_llm_parity_transcript.json`](../artifacts/study_a/d3_llm_parity_transcript.json)), it achieves **$10/10$ ($100\%$) attributions** and **$3/3$ ($100\%$) optimal single-step moves** (`TA1_Repeat` $\to$ `TA2_Calibrate` $\to$ `TA3_ChangeRegime`). This confirms two complementary conclusions:
   - *Epistemic driver:* Explicitly representing instrument error models and interventional tags in $S_t$ is the decisive structural ingredient.
   - *Engineering advantage:* The deterministic `Lab_Full_Rule` achieves frontier-LLM diagnostic accuracy in **sub-millisecond Python arithmetic at zero LLM token cost** and with strict reproducibility.
3. **Fixed-Horizon Bootstrap vs. Anytime-Valid e-Process Sample Sizing:** On $N = 50$ episodes, fixed-horizon Holm-adjusted paired bootstrap certifies $\Delta > +15\text{ pp}$ at $p_{\text{Holm}} = 0.00125$, whereas the anytime-valid Ville betting martingale against the stringent composite null $\Delta \le +0.15$ reaches $\mathcal{E}_{1,50} = 10.38$ (peak $14.84$) toward the anytime threshold $1/\alpha_1 = 32.90$—illustrating why anytime-valid optional-stopping guarantees require roughly $1.6\text{--}2\times$ the sample size ($N \approx 80\text{--}100$) of fixed-horizon tests.
