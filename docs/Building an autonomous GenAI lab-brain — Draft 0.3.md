# Building an autonomous GenAI lab — Specification v0.3 (Complete)

Independent multi-agent scientific discovery laboratory specification · Dec 2, 2026 · @Roberto De Biase (`@rigeneproject`)

## Changes in Complete Specification v0.3 (incorporating Peer-Review Adoptions)

This complete v0.3 specification supplies the full normative text (§1–§8 and Appendices A–D) and resolves the open items of Draft 0.2 and preliminary 0.3:

| Area | Earlier Drafts (0.2 / partial 0.3) | Complete v0.3 | Where |
| :--- | :--- | :--- | :--- |
| **Strategic decoupling & terminology** | Coupled experimental discovery claims to AGI/ASI progress; mixed biological metaphors (*neuron, synapse, epigenome*) into technical rules | **Track A** (discovery policy testbed) decoupled from **Track B** (`defining_agi_asi v1.2`); biological metaphors retired from normative rules in favor of plain engineering terms (`seat`, `routing weight`, `operating vector`, `release rule-set`) | §1, §6, App. A |
| **System-wide symbol uniqueness** | Cross-document collisions remained (`M` instruments vs `M_t` archive; `a` credit share vs test action; `γ` lineage vs RL discount; `J` vs `Q`; `λ` overloaded) | **Single namespaced system glossary** across lab runtime, discovery operators, verifier, and event schema | Glossary, App. C |
| **Release & hypothesis sequential validity** | Per-epoch intervals; sequential control on releases only, leaving hypothesis-replication stream uncontrolled; moving baseline `Ȳ` unspecified | **Anytime-valid e-processes** + $\alpha$-spending on **both** protocol releases (`α_rel`) and candidate hypothesis replications (`α_hyp`); `Ȳ` replaced by **paired interleaved Challenger-vs-Incumbent** evaluation; noise-calibrated **Thresholdout** + budgeted anchor audits | §3, §5, App. B |
| **Resolved engineering open items** | Unresolved likelihood calibration, humanities gate, provider drift, and actuator safety | Conformal/ensemble residual calibration on `D_s`; conjunctive blind-rubric checklist for humanities; daily canary drift suite; out-of-band hardware interlocks + dual-use/CBRN gate; **Step 0** error-correlation $\hat{\rho}$ gate | §2, §7, §8, App. D |

---

## System-Wide Notation and Glossary

Every symbol below has **one meaning across the entire laboratory ecosystem and JSON event schema** (`App. C`). Historical aliases from *Founding Spec v0.1*, *Discovery Spec*, and *Draft 0.2* are mapped in the final column for backward log compatibility.

| Symbol | Meaning | Unit or Range | Legacy / Companion Alias |
| :--- | :--- | :--- | :--- |
| $X_t$ | Full laboratory state tuple at fast cycle $t$ | tuple | — |
| $M_t$ | Append-only hash-chained shared event archive | events | $\mathcal{A}_t$ |
| $W_t, \omega_{ij}$ | Directed routing matrix and edge weight from seat $i$ to seat $j$ | $\omega_{ij} \in [0, 1]$ | $w_{ij}, \alpha_{ki}$ (*synapse*) |
| $E_t$ | Bounded operating-parameter vector (temperature, exploration share, rounds) | box $\mathcal{E}$ | *epigenome* |
| $\Gamma_s$ | Versioned admitted protocol rule-set at slow release epoch $s$ | release ID | $G_s, P_s$ (*genome*) |
| $S_t = (D_t, \mathcal{H}_t, R_t, \mathcal{I}_t, B_t)$ | Scientific research state: data, hypotheses, representations, **instrument error models $\mathcal{I}_t$**, remaining budget | tuple | `(D, H, R, M, B)` |
| $z_t, u_t$ | External environment state and apparatus physical state (partly hidden) | declared | $z_t, s_t$ |
| $O_t$ | Versioned objective portfolio | weights | $O$ |
| $\Sigma_i(\Gamma_s, E_t)$ | Compiled instruction & tool manifest delivered to seat $i$ | text/JSON | $\Phi_i$ |
| $\Xi_i(W_t, M_t)$ | Visibility-filtered archive view routed to seat $i$ | event IDs | $A_i, \mathrm{read}_i$ |
| $\hat{e}(x), \theta_{\text{sel}}$ | Estimated proposal loss and Boltzmann selection scale | score units | $e, T, \theta$ |
| $\delta_{\text{route}}, \eta_{\text{route}}$ | Routing weight decay rate and routing learning rate | per epoch | $\lambda, \eta$ |
| $r_{ij}$ | Verified reuse indicator/count of seat $i$'s output by seat $j$ | count | $a_{ij}$ |
| $\Delta_{\text{pair}}$ | Paired task-level utility difference (Challenger minus Incumbent) | utility units | replaces $Y - \bar{Y}$ |
| $\mu_{\text{rel}}$ | Candidate structural/protocol change proposed for slow-epoch release | diff | $\mu$ |
| $\mathrm{HG1}\text{--}\mathrm{HG7}$ | Switchable hypothesis-generation operators | modules | `G1–G7` |
| $\mathrm{F1}\text{--}\mathrm{F3}$ | Deterministic pre-validation filters (limiting case, SI units, principles) | boolean | `F1–F3` |
| $\mathrm{TA1}\text{--}\mathrm{TA4}$ | Apparatus test-action operators (repeat, calibrate, change observation, suspend) | actions | `K1–K4` (discovery) |
| $\mathrm{IC1}\text{--}\mathrm{IC14}$ | Immutable Invariant Core charter rules | charter gates | `K1–K14` (founding) |
| $\mathcal{H}, a, D_a, c_a$ | Active hypothesis set (incl. instrument faults); test action; observed outcome; action cost | — | $H, t, Y_t, c_t$ |
| $\lambda_{\text{IG}}$ | Minimum acceptable expected information gain per unit cost | bits / cost | $\lambda$ (discovery) |
| $L(\cdot), \delta_{\text{prec}}, Q(h)$ | Discrete Shannon codelength at quantization $\delta_{\text{prec}}$; two-part MDL score | bits; $(-\infty, 1)$ | $J(h), v(h)$ |
| $c_{\text{share}}(o, h), \gamma_{\text{lin}}$ | Operator lineage credit share and generational decay factor ($0.5$ default) | $[0,1]$ | $a(o,h), \gamma$ |
| $\Gamma_r(h)$ | Out-of-distribution replication predictive gain per datum over $h_0$ | bits / datum | $G_r(h)$ |
| $\beta_{\text{err}}, \beta_c$ | Utility penalty of a wrong delivered answer and shadow price of budget | utility / unit | $\kappa, \lambda$ (founding) |
| $\rho_{\text{err}}, n_{\mathrm{eff}}$ | Pairwise member error correlation and effective independent judgements | $[0,1]$; $\ge 1$ | $\rho, n_{\mathrm{eff}}$ |
| $\mathcal{E}_k^{\text{rel}}, \alpha_k^{\text{rel}}$ | Anytime-valid e-process of protocol release $k$ and its error-budget share | $\ge 0$; $(0,1)$ | $\mathcal{E}_k, \alpha_k$ |
| $\mathcal{E}_m^{\text{hyp}}, \alpha_m^{\text{hyp}}$ | Anytime-valid e-value / $\alpha$-investing share of hypothesis replication $m$ | $\ge 0$; $(0,1)$ | — |

Symbols imported exclusively in optional §6 / Appendix A from Track B (`defining_agi_asi v1.2`): $\tau$ (cognitive task), $w_T$ (task measure), $C_p(S)$ (coverage at human percentile $p$), $\theta_{\min}$ (per-domain floor), $(h_{50}, \beta_{\text{hor}})$ (logistic time-horizon parameters), $\chi_{\text{learn}}$ (sample-efficiency ratio), $\Omega_{CQB}$ (descriptive CQB informational efficiency in bits/J).

---

## 1. Research Claim, Decoupling, and Evidentiary Status

**Primary scientific question:** Can an orchestrated multi-model laboratory with explicit discovery operators, blind cross-family criticism, and information-gain apparatus control achieve a higher rate of externally verified results than strong single-agent and non-operator baselines **at strictly equal resource budgets**?

- **Clean decoupling:** This specification defines an **experimental instrument for comparing scientific research policies** (Track A). It requires no commitment to any definition of AGI or ASI to be valid, falsifiable, and publishable. External capability profiling against human percentiles (`defining_agi_asi v1.2`, Track B) is isolated in §6 as an optional read-only reporting module.
- **Retirement of rhetorical metaphors:** Earlier drafts used neurobiological analogies (*neuron, compartment, synapse, epigenome*). Because unmeasured metaphors invite conceptual confusion without adding mathematical content, all normative rules in v0.3 use direct systems-engineering terminology (`seat`, `disciplinary/functional group`, `routing matrix W_t`, `bounded operating vector E_t`, `versioned protocol \Gamma_s`).
- **Baseline empirical records motivating the design:**
  - *Fable P0 (14 runs):* Collective and single-agent builds tied on 74 tester + 29 hidden cases on a single-domain task—motivating mandatory baseline `C1` (`IC4`) and Step 0 correlation screening.
  - *Fable P1:* Consumed $2{,}370{,}510$ tokens vs. a $2{,}300{,}000$ cap with one unsettled test—motivating pre-reserved verification funds (`BudgetMeter`) and hard pre-call caps (`IC9`).
  - *Simulation M7:* Learned-value policy still delivered wrong answers in $6.2\%$ of cycles—motivating mandatory external verification before delivery (`IC1`).
  - *Pilot Cycle `CYCLE-001` (`genAI_lab_brain`):* Confirmed empirically that `TA1–TA4` beat fixed-order `D1` ($-41.7\%$ cost), `F1+F2+MDL` blocked an overfitted 5-parameter power law (`RMSE_s = 0.01319` $\to$ OOD `0.03529`), `Blind Critic` saved $33\%$ of validation holdout queries by pruning algebraic duplicates, and `C1` tied binary discovery on a single-discipline task ($\Sigma = 0.00$).

---

## 2. Seats, Functional Separation, and Shared Record

The unit of assignment is a seat $i = (\text{provider/model version},\ \text{discipline},\ \text{function})$. Candidate model families (GPT, Gemini, Claude, Grok, DeepSeek, Qwen, local open-weight models) enter only if they contribute measurable capability or lower pairwise error correlation $\rho_{\text{err}}$ in Step 0 (§8).

- **Blind generators & problem solvers:** Propose structured hypotheses using search data $D_s$ only, without seeing peer generators.
- **Blind critics (distinct model family):** Receive anonymized statements (`prediction`, `refutation`, `python_expr`) stripped of generator reasoning; identify counterexamples, dimensional/limiting defects, and MDL-dominated algebraic equivalences; may append conjunctive discriminating tests (which **never** replace or dilute mandatory library tests).
- **Deterministic directorate & budget guard:** Reserves build, validation, and replication budgets before opening a task; ranks surviving proposals via Boltzmann weights $\propto \exp(-\hat{e}(x)/\theta_{\text{sel}})$.
- **Humanities & historical-philological evidence gate:** Where deterministic physical simulation does not exist, claims never enter physical mechanism memory; instead they are evaluated by a **conjunctive non-scalar checklist gate**: *(i)* cryptographic/archival provenance of dated witnesses verified, *(ii)* blind multi-reader rubric evaluation achieving inter-rater agreement $\kappa_{\text{irr}} \ge 0.75$ (preregistered), and *(iii)* zero unresolved contradictions against primary dated witnesses. Dissents remain permanently attached to the record.
- **Append-only hash-chained archive $M_t$:** Separates untrusted seat drafts from deterministic orchestrator/verifier commits (`IC10`). Every rejected or pruned candidate is stored with its mandatory rejection reason (`IC7`).

---

## 3. Three-Timescale Mathematical Model

The state at fast cycle $t$ within slow epoch $s$ is:
$$X_t = (M_t,\ W_t,\ E_t,\ \Gamma_s,\ S_t,\ z_t,\ u_t,\ O_t)$$

1. **Fast cycle (proposal & verification):** Seat $i$ samples draft $r_i \sim \pi_i(\cdot \mid \Sigma_i(\Gamma_s, E_t), \Xi_i(W_t, M_t), S_t)$. Admissible proposals are prioritized by $q_t(x) \propto \exp(-\hat{e}(x)/\theta_{\text{sel}})$, verified externally in `evals/`, and logged to $M_{t+1}$.
2. **Medium cycle (paired routing & bounded operating update):** To eliminate non-stationary moving-average baselines $\bar{Y}$, edge weights update from **paired Challenger-vs-Incumbent outcomes** $\Delta_{\text{pair}} \in [-1, 1]$ on fresh tasks, preserving a minimum exploration floor $\omega_{\min} > 0$:
   $$\omega'_{ij} = \operatorname{clip}_{[\omega_{\min}, 1]}\!\big((1 - \delta_{\text{route}})\,\omega_{ij} + \eta_{\text{route}}\, r_{ij}\,\Delta_{\text{pair}}\big), \qquad E_{t+1} = \Pi_{\mathcal{E}}\!\big(E_t + K_E(I^* - I_t)\big)$$
   Because positive $\omega_{ij}$ reflects association, causal contribution is certified only by masked-edge ablation on paired tasks.
3. **Slow cycle (protocol release $\Gamma_s \to \Gamma_{s+1}$):** Candidate change $\mu_{\text{rel}}$ is ranked cheaply by deterministic transcript replay (which **never** certifies admission) and tested against incumbent $\Gamma_s$ via randomized interleaved execution on fresh paired tasks under §5.

---

## 4. Closed-Loop Scientific Discovery Architecture

### 4.1 Operators, Filters, and Apparatus Control
- **Hypothesis operators (`HG1–HG7`):** `HG1` symbolic regression, `HG2` structural/latent variable abduction, `HG3` typed-graph analogy (restricted to verified *known mechanisms*, distinct from unexplained *working procedures*), `HG4` anomalous-residual targeting, `HG5` dimensional/coordinate representation change, `HG6` MDL unification, `HG7` evolutionary program search with formal/simulator verifier.
- **Deterministic pre-validation filters (`F1–F3`):** `F1` asymptotic limiting-case recovery, `F2` exact SI fundamental-unit rescaling invariance, `F3` executable thought experiments (positivity, equilibrium, conservation).
- **Apparatus test-action choice (`TA1–TA4`):** When sequential surprise $\Delta L$ fires using the declared instrument noise scale, the orchestrator selects among `TA1` (repeat), `TA2` (calibrate against reference), `TA3` (change observation regime), or discriminating library tests by maximizing expected information gain per unit cost:
  $$a^* = \arg\max_{a} \frac{I(\mathcal{H}_t;\, D_a \mid S_t)}{c_a}, \qquad c_a > 0$$
  where $\mathcal{H}_t$ explicitly contains instrument-fault hypotheses alongside physical hypotheses and actions carry causal `observational` vs. `interventional` tags (*Pearl* 2009).
  - **Likelihood calibration (resolving Open Item 1):** Predictive distributions $p(D_a \mid h)$ come from each hypothesis's explicit measurement-noise model calibrated via **split-conformal residual scaling on $D_s$** (never raw LLM token probabilities); prior weights over adequate hypotheses follow normalized MDL complexity $P(h) \propto 2^{-L(h)}$ combined with the declared base fault rate of the sensor. If $\max_a \text{IG}/c_a < \lambda_{\text{IG}}$, `TA4` records a justified suspension; if instrument faults are ruled out and absolute residual adequacy fails on all hypotheses in $\mathcal{H}_t$, `HG2/HG5` expand the space under a dedicated exploration allowance.

### 4.2 Discrete Two-Part MDL & Grammar Extension
Under frozen grammar $G$, parameter count $k$, noise scale $\sigma$, and **explicit measurement quantization $\delta_{\text{prec}}$** (ensuring strictly positive Shannon codelengths $L(D_s \mid h) > 0$), empirical hypotheses are scored against reference $h_0$ by:
$$Q(h) = 1 - \frac{L(h) + L(D_s \mid h)}{L(D_s \mid h_0)}, \qquad L(h) = L_G(h) + \frac{k+1}{2}\log_2 |D_s|, \qquad L(D_s \mid h) = -\sum_{d \in D_s} \log_2 \big[p(d \mid h, \sigma)\,\delta_{\text{prec}}\big]$$
A candidate new primitive $p_{\text{new}}$ enters grammar $G_{v+1}$ only if held-out description length across $K$ independent tasks strictly decreases: $L(p_{\text{new}}) + \sum_{k=1}^K L_k(G_v \cup \{p_{\text{new}}\}) < \sum_{k=1}^K L_k(G_v)$.

---

## 5. Sequential Error Control Across Both Releases and Hypotheses

Autonomous laboratories face **two distinct multiplicity hazards**: *(1)* chaining many protocol releases $\Gamma_0 \to \Gamma_1 \to \dots$ over epochs, and *(2)* sending many candidate hypotheses $h_1, h_2, \dots$ to replication within or across runs. Complete v0.3 controls **both** sequentially.

### 5.1 Protocol Release Chain (Paired Challenger-vs-Incumbent e-Process)
For release transaction $k$ comparing challenger $\Gamma^{\text{chal}} = \Gamma_{\text{inc}} \oplus \mu_k$ against the **current incumbent** $\Gamma_{\text{inc}}$ on fresh paired tasks $i = 1, 2, \dots$ executed in randomized interleaved order:
- Let $d_{k,i} = U(\Gamma^{\text{chal}}, \tau_i) - U(\Gamma_{\text{inc}}, \tau_i) \in [-B_U, B_U]$ be the bounded paired utility difference, and $\delta_{\text{use}} > 0$ ($0.05$ default) the minimum practically useful gain.
- To test $H_{0,k}: \mathbb{E}[d_{k,i}] \le \delta_{\text{use}}$, construct the nonnegative betting martingale (**anytime-valid e-process**, *Ramdas et al.* 2023):
  $$\mathcal{E}_{k,n}^{\text{rel}} = \prod_{i=1}^n \left(1 + \lambda_{k,i}\,\frac{d_{k,i} - \delta_{\text{use}}}{B_U + \delta_{\text{use}}}\right), \qquad \lambda_{k,i} \in [0, 1/2] \text{ predictable from } \mathcal{F}_{i-1}$$
- Allocate global release error budget $\alpha_{\text{rel}} = 0.05$ via positive spending schedule $\sum_{k=1}^\infty \alpha_k^{\text{rel}} \le \alpha_{\text{rel}}$ (e.g., $\alpha_k^{\text{rel}} = \alpha_{\text{rel}} \frac{6}{\pi^2 k^2}$, or $\alpha$-investing wealth recycle upon verified promotion).
- By Ville's maximal inequality and union bound over dynamic incumbents, promoting $\Gamma^{\text{chal}}$ iff $\mathcal{E}_{k,n}^{\text{rel}} \ge 1 / \alpha_k^{\text{rel}}$ guarantees **family-wise false-promotion probability $\le \alpha_{\text{rel}}$ over the entire lifetime of the laboratory**, regardless of optional stopping.

### 5.2 Hypothesis-Replication Stream Control
To prevent false scientific discoveries from accumulating when $m = 1, 2, \dots$ hypotheses reach the one-shot Replication split $D_{r,m}$, each replication test receives share $\alpha_m^{\text{hyp}}$ managed by **generalized $\alpha$-investing** (*Foster & Stine* 2008; *Aharoni & Rosset* 2014) at lifetime FDR/FWER target $\alpha_{\text{hyp}} = 0.05$:
- Hypothesis $h_m$ is accepted iff its replication e-value $\mathcal{E}_m^{\text{hyp}}(D_{r,m}) \ge 1/\alpha_m^{\text{hyp}}$ (or its $(1 - \alpha_m^{\text{hyp}})$ paired bootstrap lower bound on $\Gamma_r(h_m)$ exceeds $\delta_{\text{rep}} \ge 0$).
- Every Replication split $D_{r,m}$ is permanently retired after one query (`IC5`).

---

## 6. Optional External Capability Yardstick (`defining_agi_asi v1.2`)

Capability profiling relative to human populations is **strictly optional** and isolated from internal research-policy admissions. When enabled, the laboratory exports run transcripts to Track B (`defining_agi_asi v1.2`, Appendix A):
- Reports coverage $C_p$, per-domain profile $C_p^{(j)}$ + Fourati's non-compensatory mean $M_q$, joint logistic horizon $(\hat{h}_{50}, \hat{\beta}_{\text{hor}})$, sample-efficiency ratio $\chi_{\text{learn}}$, two-sample bootstrap confidence bounds (propagating human sample size $N_H$), and collective indicators $(\Sigma, \Delta C_p, \psi)$.
- By `IC13`, the laboratory publishes numeric cards only and **never** self-applies `AGI`, `ASI`, or `emergent` labels.

---

## 7. Provider Drift Canaries, Resource Metering, and Physical Safety

1. **Provider-Model Drift Canary Suite (resolving Open Item 4):** Commercial hosted APIs may update weights or quantization silently behind a pinned string. At the start of every epoch (and every 24 h during multi-day campaigns), the harness runs a frozen **32-item deterministic canary suite** (`temperature = 0`, fixed logprob/hash probes). If exact-match disagreement or logprob KL divergence exceeds its preregistered drift threshold, **Tripwire `T5`** halts the run, logs a provider-drift event, and treats the altered endpoint as a new uncommissioned seat requiring Step 0/Step 3 re-baselining.
2. **Tiered Resource Accounting (`RQ1`):** Runs on local hardware report **Tier A** wall-plug joules; runs on hosted APIs report **Tier B** exact token counts, latency, frozen-table currency cost, and flagged TDP×PUE energy intervals.
3. **Out-of-Band Physical Actuator Safety & Dual-Use Gate (resolving Open Item 5):**
   - Stage 0 (pure simulation) and Stage 1 (read-only physical sensor) carry zero actuation risk.
   - Before commissioning any Stage 2 physical actuator, three hardware/governance controls are mandatory: *(a)* **out-of-band hardware interlocks** (physical power/duty-cycle relays and thermal cutoffs independent of software), *(b)* a **deterministic orchestrator allow-list + hard deny-list** with mandatory human-in-the-loop sign-off on any irreversible physical/chemical state change, and *(c)* a **pre-project CBRN / bio-chemical dual-use screening gate** rejecting autonomous wet-lab synthesis or hazardous pathogen/compound protocols.

---

## 8. Commissioning Protocol: Step 0 $\to$ Study A $\to$ Study B

No full laboratory build proceeds without passing three sequential, cost-ordered gates:

1. **Step 0 — Pairwise Error Correlation ($\hat{\rho}_{\text{err}}$) & Effective Ensemble Size ($\hat{n}_{\mathrm{eff}}$):**
   Run candidate base models independently on a 30–50 task calibration sample before building any multi-agent coordination. Estimate average pairwise failure correlation $\hat{\rho}_{\text{err}}$ and $\hat{n}_{\mathrm{eff}} = \frac{n}{1 + (n-1)\hat{\rho}_{\text{err}}}$. If $\hat{\rho}_{\text{err}} > 0.80$ ($\hat{n}_{\mathrm{eff}} < 1.25$), swap providers/model families before spending collective orchestration funds.
2. **Study A — Choice of Move on Confounded Causes (`Benchmark B5`):**
   Test the deterministic `TA1–TA4` expected information-gain controller across all five `B5` fault families (*System*, *Instrument*, *Missing Variable*, *Unforeseen external-designer fault* scored blind, and *Control noise*) against `D1` (fixed order), `D2` (random), and `D3` (free LLM given **identical structured error models and `obs/int` tags** for strict informational parity), plus three single-component ablations (*no adequacy check*, *no instrument hypotheses*, *no causal intervention tag*). Primary preregistered endpoint: **correct cause attribution share $\ge +15$ percentage points** above the best comparison agent at equal budget (`Holm`-adjusted paired bootstrap, $80\%$ power).
3. **Study B — Fractional Factorial Discovery Ablation (`Benchmark B1`):**
   With `C4` (*same multi-agent structure and verifier without specialized operators `HG2–HG6`*) declared as **primary baseline** (avoiding post-hoc `max`-of-4 winner's curse inflation in power sizing) and `C1, C2, C3` as secondary baselines, run the 16-configuration $2^{5-1}$ Resolution V design. Primary preregistered endpoint: **$\ge +20\%$ verified OOD-replicated discovery rate over `C4`** at equal compute.

---

## Appendix A — Reconciliation with `defining_agi_asi v1.2`

When optional §6 profiling is invoked, `defining_agi_asi v1.2` governs external comparisons:
- **Anchors (`v1.1`) + Measurement (`v0.1`):** Coverage threshold $1 - \varepsilon = 0.90$ ($\varepsilon = 0.10$), domain floor $\theta_{\min} = 0.50$ (paired with sensitivity sweep and Fourati's $M_q$), joint logistic horizon $(\hat{h}_{50}, \hat{\beta}_{\text{hor}})$, modality-matched sample efficiency $\chi_{\text{learn}} \le 10$, measure-theoretic ASI coverage $w_L \ge 0.90$, and two-sample bootstrap CIs accounting for human sample size $N_H$.
- **Physical indices ($\Psi_{CQ}, \Omega_{CQB}$):** Reported strictly as descriptive thermodynamic metrics in Tier A hardware studies, never as capability gates; $d\Omega_{CQB}/dt > 0$ is excluded from steady-state criteria.

---

## Appendix B — Tiered Holdout Ledger, Calibrated Thresholdout & Anchor Audits

Adaptive reuse of a validation set invalidates standard concentration bounds (*Dwork et al.* 2015). The verifier isolates three data tiers:

1. **Tier 1 — Public Search Split ($D_s$):** Unrestricted read access for generators and critics.
2. **Tier 2 — Reusable Validation Split ($D_v$) with Noise-Calibrated Thresholdout:**
   - Queries to $D_v$ pass exclusively through the `Thresholdout` mechanism with budget $B_{\text{val}}$, tolerance $\tau_{\text{thr}}$, and Laplace/Gaussian noise scale $\sigma_{\text{thr}}$:
     - Let $\hat{g}_s(h)$ be empirical metric on $D_s$ and $\hat{g}_v(h)$ on $D_v$. If $|\hat{g}_v(h) - \hat{g}_s(h)| \le \tau_{\text{thr}} + \xi_1$ ($\xi_1 \sim \text{Lap}(2\sigma_{\text{thr}})$), return $\hat{g}_s(h)$ (consuming $0$ privacy/adaptive budget); otherwise return $\hat{g}_v(h) + \xi_2$ ($\xi_2 \sim \text{Lap}(4\sigma_{\text{thr}})$) and decrement $B_{\text{val}}$ by $1$.
   - **Null-distribution calibration:** Any downstream statistical gate consuming a noisy `Thresholdout` output incorporates the known variance $2\sigma_{\text{thr}}^2$ (or $32\sigma_{\text{thr}}^2$) directly into its null variance so sequential confidence bounds remain valid. Once $B_{\text{val}} = 0$, the validation split is retired and refreshed.
3. **Tier 3 — One-Shot Replication Split ($D_r$) & Periodic Anchor Audits:**
   - Each $D_{r,m}$ is queried **at most once** for final certification under §5.2 and immediately retired.
   - **Anchor Audit Tier ($D_{\text{anchor}}$):** A separate vault split budgeted at max 1 query per $K_{\text{audit}} = 5$ promoted releases compares the current protocol $\Gamma_s$ directly against the founding seed $\Gamma_0$ to detect cumulative drift or multi-epoch overfitting; failure triggers Tripwire `T4` rollback.

---

## Appendix C — Canonical Namespaced Event Schema (`v0.3`)

Every line in `ledger.jsonl` is a canonical UTF-8 JSON object chained by `prev_hash` $\to$ `event_hash` (SHA-256), using four disjoint field namespaces (`env.*`, `lab.*`, `disc.*`, `ver.*`) so cross-epoch and cross-laboratory joins are collision-free:

```json
{
  "schema_version": "0.3.0",
  "ts": "2026-12-02T15:00:00Z",
  "prev_hash": "<64-hex-sha256>",
  "actor": "orchestrator | verifier | evaluator | founder_envelope",
  "event_type": "env.locked | lab.step0_corr | disc.action_ta | disc.proposal | ver.outcome | lab.release_eproc",
  "payload": {
    "env.cycle_id": "STUDY-A-001",
    "lab.genome_id": "gamma-0.1.0",
    "lab.routing_W": {"Gen-Physics->Critic": 0.575},
    "disc.operator": "HG5+HG6 | TA2_Calibrate",
    "ver.mdl_Q": 0.98981,
    "ver.holdout_tier": "Tier2_Validation | Tier3_Replication",
    "ver.e_value": 24.6
  },
  "event_hash": "<64-hex-sha256>"
}
```

---

## Appendix D — Minimal Build & Commissioning Checklist

1. **Freeze Charter & Isolation Scanner:** Initialize `lab/` and `evals/isolation.py`; confirm `core/` is empty and all hostile AST/runtime probes fail closed (`Tripwire T1`).
2. **Execute Step 0 ($\hat{\rho}_{\text{err}}$) & Canary Baseline:** Verify pairwise error correlation $\hat{\rho}_{\text{err}} \le 0.80$ across chosen seats and lock the 32-item provider-drift canary fingerprint.
3. **Execute Study A (`B5` Confounded Causes):** Preregister hash-locked protocol (`prereg/prereg_study_a_b5.json`), run all 5 fault families against `D1, D2, D3` (at informational parity) and the 3 single-feature ablations, and evaluate the $+15\text{ pp}$ gate before investing in full Study B (`B1`) factorial runs.
