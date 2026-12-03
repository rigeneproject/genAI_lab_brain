# Defining AGI and ASI: operational criteria, mathematical-physical formulation and extension to hybrid classical-quantum-biological substrates

Dec 2, 2026 · @Roberto De Biase

## Summary

This draft proposes an operational, falsifiable definition of AGI and ASI at three levels: measurable criteria, a mathematical formulation, and the physical constraints of the substrate. Its central claim is that capability criteria are substrate-independent. A classical, quantum or biological substrate enters only through resource accounting and physical limits.

- **AGI**: a system that matches or exceeds the p-th percentile of skilled adults on a fraction θ of cognitive tasks, with no critical gap in any domain, autonomy on long tasks, and learning efficiency comparable to a human's.
- **ASI**: a system that matches the output of a collective of n experts working for τ years, in a time s times shorter and at no greater cost, on nearly all tasks of human interest.

**What is established and what is proposed.** The basic measures come from the cited literature: universal intelligence, levels of AGI, time horizon, physical limits of computation, complexity classes. Their synthesis into one scheme, the threshold values and the extension to hybrid systems are working proposals. Thresholds are conventions to be calibrated experimentally, not constants of nature.

## 1. State of the art

Existing definitions measure five different quantities: breadth, proficiency level, learning efficiency, autonomy and collective scale. None combines them all with an explicit resource budget.

| Source | What it defines | Measured quantity | Human reference | Main limit |
| --- | --- | --- | --- | --- |
| Legg and Hutter (2007); Hutter (2005) | Universal intelligence; AIXI as the upper bound | Expected reward over all computable environments, weighted by simplicity | None | Incomputable; depends on the chosen universal machine; no resource constraint |
| [Chollet (2019)](https://arxiv.org/abs/1911.01547) | Intelligence as skill-acquisition efficiency | Skill acquired per unit of experience and prior knowledge | Innate core knowledge | Estimable only on purpose-built benchmarks |
| [Morris et al. (2024)](https://arxiv.org/abs/2311.02462) | Levels of AGI: performance by generality | Percentile on cognitive and metacognitive tasks | Skilled adults: 50th, 90th, 99th percentile, then 100% | No benchmark and no coverage threshold fixed |
| [Hendrycks et al. (2025)](https://arxiv.org/abs/2510.18212) | AGI as the versatility and proficiency of a well-educated adult | Score from 0 to 100% over ten equally weighted CHC cognitive domains | Well-educated adult | The mean hides gaps; excludes economic value and physical tasks |
| [Kwa et al. (2025)](https://arxiv.org/abs/2503.14499) | Time horizon | Human duration of tasks completed with 50% probability | Timed professionals | Measured on software tasks |
| OpenAI (2018) | AGI as autonomous systems that outperform humans at most economically valuable work | Share of economically relevant work | Human workers | No metric or threshold |
| Bostrom (2014) | Speed, collective and quality superintelligence | Qualitative | Best human minds | Not quantitative |
| [Genewein et al. (2026)](https://arxiv.org/abs/2606.12683), with the [companion essay](https://institute.deepmind.com/essays/what-comes-after-agi/) | ASI relative to human collectives | Output of tens of thousands of experts over ten years, obtained at least ten times faster | Expert collective with 2010-era tools | Hard-to-measure counterfactual; assumes alignment is solved |

Three lessons guide what follows.

- **“General” requires a declared distribution of tasks.** Averaged over all possible problems, no strategy beats the others (Wolpert and Macready 1997).
- **Real profiles are jagged.** In the Hendrycks et al. framework GPT-5 scores 57%, with 0% on long-term memory storage. The arithmetic mean compensates for gaps that in practice block the system ([Fourati 2025](https://arxiv.org/abs/2510.20784)).
- **The disagreement is definitional.** [Chen et al. (2026)](https://doi.org/10.1038/d41586-026-00285-6) argue in Nature that AGI has already been reached. Hendrycks et al. instead measure a wide gap on the frontier models of 2025.

## 2. Requirements for a scientific definition

A definition is scientific if an experiment can refute the claim “this system is an AGI”. Seven requirements follow.

1. **Operational.** Every criterion has a measurement procedure and a numerical threshold.
2. **Referenced.** Task space, human population and admissible tools are declared before measurement.
3. **Resource-explicit.** Time, energy, data and cost are part of the statement: performance without a budget cannot be compared.
4. **Substrate-independent.** Capabilities are assessed, not mechanisms (Morris et al. 2024). The substrate enters only through the resource budget.
5. **Non-compensatory.** The per-domain profile is reported, with a minimum threshold on each domain.
6. **Statistical.** Sampled and preregistered tasks, confidence intervals, tasks that are new relative to training.
7. **Non-circular and neutral.** The human reference for ASI cannot use tools produced by the ASI. The definition assumes nothing about consciousness, sentience or alignment.

## 3. Measurable parameters and criteria

Ten parameters fully specify a claim of AGI or ASI. Default values are proposals of this draft, chosen for consistency with the cited sources.

| Symbol | Parameter | How it is measured | Origin | Proposed default |
| --- | --- | --- | --- | --- |
| (T, w) | Task space and weights | Declared taxonomy: ten CHC cognitive domains, plus long and metacognitive tasks | Hendrycks et al. 2025; Morris et al. 2024 | Equal weights per domain |
| P\_H | Reference population | Adults who have the skill the task requires | Morris et al. 2024 | Skilled adults |
| p | Proficiency percentile | Quantile of performance in the reference population | Morris et al. 2024 | 50, 90 or 99 |
| θ | Coverage | Weighted fraction of tasks with performance at or above percentile p | This draft | ≥ 0.90 |
| θ\_min | Per-domain floor | Coverage in the weakest domain | Hendrycks et al. 2025; Fourati 2025 | ≥ 0.50 |
| h\_ρ | Autonomy horizon | Human duration of tasks completed with probability ρ | Kwa et al. 2025 | At least 167 hours at ρ = 0.8 (one work-month) |
| κ | Learning efficiency | Experience the system needs on new tasks, divided by the human's | Chollet 2019 | ≤ 10 |
| δ | Robustness | Drop in coverage under rephrasing and perturbation of tasks | This draft | ≤ 0.05 |
| r | Resource budget | Time, energy, data and cost per task, at a declared system boundary | This draft | Cost no higher than the human cost |
| (n, τ, s, t₀) | Collective reference for ASI | Number of experts, years of work, speed factor, tool date | Genewein et al. 2026 | 10⁴ experts, 10 years, s ≥ 10, 2010-era tools |

The 90% is the illustrative example in Morris et al., who do not fix the share but expect it to be very high and below 100%. The 167 hours are the work-month used by Kwa et al. for extrapolation. The value of κ is the least grounded: it fixes only the order of magnitude.

The choice of P\_H moves the bar considerably. The Genewein et al. report uses the median human, Morris et al. the median skilled adult, Hendrycks et al. a well-educated, highly proficient adult.

## 4. Technical definition

A system is an AGI if it meets six joint conditions. It is an ASI if, in addition, it outperforms expert collectives on long-duration tasks.

### 4.1 AGI

**Definition 1.** A system A is an AGI of level p if, with declared resources, all of the following hold.

1. **C1, breadth.** Coverage at percentile p is at least θ.
2. **C2, no critical gap.** Coverage is at least θ\_min in every cognitive domain.
3. **C3, autonomy.** The time horizon h\_ρ is at least h.
4. **C4, learning.** On new tasks, the ratio κ does not exceed κ\_max.
5. **C5, robustness.** C1–C3 remain true under perturbation, with a drop in coverage of at most δ.
6. **C6, evidence.** Each condition is certified with confidence 1 − α on preregistered samples.

| Level | Percentile p | Counterpart in Morris et al. (2024) |
| --- | --- | --- |
| AGI-1, competent | 50 | Competent AGI |
| AGI-2, expert | 90 | Expert AGI |
| AGI-3, exceptional | 99 | Exceptional AGI, formerly Virtuoso |

Worked example: a system with zero coverage in one domain violates C2 whatever its mean. This is the case for long-term memory storage in the profiles measured by Hendrycks et al. (2025).

### 4.2 ASI

**Definition 2.** A system A, single or collective, is an ASI if all of the following hold.

1. **S1, superhuman level.** A satisfies Definition 1 while exceeding the best documented human result, that is, 100% of the reference population.
2. **S2, collective scale.** On a fraction of at least θ of long-duration tasks, A matches the output of n experts over τ years in a time τ/s.
3. **S3, cost.** The total cost of A does not exceed that of the human collective.
4. **S4, non-circularity.** The human collective has only the tools that existed at date t₀.

Two grades separate quantity from quality.

- **Weak ASI.** S1–S4 are satisfied, but a human collective would reach the same result given more time.
- **Strong ASI.** There is a set of verifiable tasks, of non-negligible weight, that A solves and that no feasible human collective solves.

“Feasible” must be declared: for example, the entire world research community for a century.

### 4.3 Out of scope

The definitions concern cognitive capabilities only. They say nothing about the system's consciousness, sentience, moral status, goals or alignment. Physical tasks are excluded by default, as in Morris et al., and can be added as a further domain.

## 5. Mathematical formulation

The definition reduces to inequalities on a coverage measure, computed against human references and a resource budget.

### 5.1 Starting point: universal intelligence

Legg and Hutter (2007) define the intelligence of a policy π as its expected value over all computable environments, weighted by simplicity.

```latex
\Upsilon(\pi) \;=\; \sum_{\mu \in \mathcal{E}} 2^{-K(\mu)}\, V^{\pi}_{\mu} \qquad (1)
```

The sum runs over the class of computable environments with bounded total reward. K is Kolmogorov complexity and V the expected value of π in environment μ. The AIXI agent maximizes Υ and sets its upper bound (Hutter 2005).

Equation (1) has three known limits. It is incomputable. K depends on the reference universal machine, so the ranking of agents is not unique (Leike and Hutter 2015). It contains no resource constraint.

### 5.2 Resource-bounded performance and human references

Let (T, w) be a probability space of tasks. Each task μ has a quality function q with values between 0 and 1, and a verifier. The performance of system A with budget r is the expected quality.

```latex
V_A(\mu; r) \;=\; \mathbb{E}\left[\, q_\mu \mid A,\ r \,\right], \qquad r = (t,\ E,\ N,\ \chi) \qquad (2)
```

The budget r comprises time t, energy E, task-specific experience N and cost χ. The individual reference is the p-quantile of the performance of individuals u in the population P\_H.

```latex
H_p(\mu; r) \;=\; Q_p\left\{\, V_u(\mu; r) \;:\; u \sim P_H(\mu) \,\right\} \qquad (3)
```

The collective reference is the best organization of n experts over a time τ, with tools frozen at date t₀.

```latex
H^{n,\tau}(\mu) \;=\; \sup_{\text{org}}\ \mathbb{E}\left[\, q_\mu \mid n,\ \tau,\ t_0 \,\right] \qquad (4)
```

### 5.3 Coverage and the AGI conditions

Coverage is the weight of the tasks on which A reaches the human reference, at declared resource parity.

```latex
G_p(A) \;=\; w\left(\left\{\, \mu \in \mathcal{T} \;:\; V_A(\mu; r_A) \,\ge\, H_p(\mu; r_H) \,\right\}\right) \qquad (5)
```

Three things change relative to (1): a declared measure w replaces the universal prior, the budget is explicit, and a human threshold replaces the absolute value. Conditions C1–C4 become a system of inequalities, with D the set of domains.

```latex
\mathrm{AGI}_p(A) \iff \begin{cases} G_p(A) \ge \theta \\ \min_{j \in D} G^{(j)}_p(A) \ge \theta_{\min} \\ h_\rho(A) \ge h \\ \kappa(A) \le \kappa_{\max} \end{cases} \qquad (6)
```

C5 and C6 require (6) to hold under perturbation as well, and with the declared statistical confidence.

The time horizon is obtained by fitting a logistic curve to the success probability as a function of the task's human duration t\_H, as in Kwa et al. (2025). The symbol h₅₀ denotes the horizon at 50% success.

```latex
\begin{aligned} P(\text{success} \mid t_H) &= \sigma\big(\beta\,[\ln h_{50} - \ln t_H]\big) \\ h_\rho &= h_{50}\left(\frac{1-\rho}{\rho}\right)^{1/\beta} \end{aligned} \qquad (7)
```

Learning efficiency compares the minimum experience N with which the system and humans reach the threshold on new tasks.

```latex
\kappa(A) \;=\; \operatorname*{median}_{\mu \in \mathcal{T}_{\text{new}}}\ \frac{N_A(\mu, p)}{N_H(\mu, p)} \qquad (8)
```

### 5.4 The ASI condition and human-equivalent labor

Condition S2 is a coverage over long-duration tasks, with the collective reference and time reduced by a factor s. M\_A is the set of long tasks on which A matches the collective.

```latex
\begin{aligned} &\mathrm{ASI}(A) \;\Longrightarrow\; w_L(\mathcal{M}_A) \,\ge\, \theta, \\ &\mathcal{M}_A = \left\{\, \mu \in \mathcal{T}_L \;:\; V_A\left(\mu;\ t = \tau/s,\ \chi \le \chi_H\right) \,\ge\, H^{n,\tau}(\mu) \,\right\} \end{aligned} \qquad (9)
```

A useful scalar measure is human-equivalent labor, in person-years.

```latex
L_{\mathrm{eq}}(A, \mu; r) \;=\; \inf\left\{\, n\,\tau \;:\; H^{n,\tau}(\mu) \,\ge\, V_A(\mu; r) \,\right\} \qquad (10)
```

With the reference values, weak ASI delivers at least 10⁵ person-years in one year. Strong ASI corresponds to infinite equivalent labor on a set of tasks of positive weight.

### 5.5 Statistical test

Each inequality is a hypothesis to be tested. Sample m tasks according to w and count the successes. Coverage is certified if the Clopper–Pearson (1934) lower bound exceeds θ.

With zero failures, 29 tasks suffice to certify θ = 0.90 at 95% confidence. With 95% observed successes, about 90 are needed. For θ = 0.99, 299 tasks without failure are needed.

## 6. Physical formulation: classical and quantum computing

The substrate does not change the criteria: it fixes how much computation can be obtained from energy, time and matter. Three limits hold for any hardware.

### 6.1 General physical limits

```latex
\nu_{\max} \,\le\, \frac{2E}{\pi\hbar}, \qquad \dot N_{\text{erase}} \,\le\, \frac{P}{k_B T \ln 2}, \qquad I_{\max} \,\le\, \frac{2\pi R E}{\hbar c \ln 2} \qquad (11)
```

These are, in order, the Margolus–Levitin (1998) limit on speed, the Landauer (1961) limit on dissipation and the Bekenstein (1981) bound on memory. E is the system's energy, P the power dissipated at temperature T, R the radius. For 1 kg of matter the first equals 5.4 × 10⁵⁰ operations per second (Lloyd 2000).

At 310 K, a power of 20 W allows at most 6.7 × 10²¹ bit erasures per second. The Landauer limit concerns only logically irreversible operations: reversible computation can in principle dissipate less (Bennett 1982). The limit has been verified experimentally (Bérut et al. 2012).

### 6.2 Decomposition into algorithm and substrate

Performance per unit of energy factorizes into two terms.

```latex
\frac{V_A(\mu)}{E_A(\mu)} \;=\; \underbrace{\frac{V_A(\mu)}{N_{\text{op}}(\mu)}}_{\text{algorithmic efficiency}} \times \underbrace{\frac{1}{\varepsilon_{\text{op}}}}_{\text{substrate efficiency}} \qquad (12)
```

N\_op is the number of elementary operations, ε\_op the energy per operation. The first term depends on architecture and learning, the second on device physics.

| Elementary operation | Energy (J) | Multiples of the Landauer limit at 310 K | Source |
| --- | --- | --- | --- |
| Erasing 1 bit at 310 K (limit) | 3.0 × 10⁻²¹ | 1 | Landauer 1961 |
| Adding 1 amino acid in translation | about 3 × 10⁻²⁰ | about 10 | [Kempes et al. 2017](https://arxiv.org/abs/1706.05043) |
| Hydrolysis of 1 ATP, about 50 kJ/mol | 8.3 × 10⁻²⁰ | 28 | Milo and Phillips 2015 |
| 1 bit across a chemical synapse, 10⁴ ATP | 8.3 × 10⁻¹⁶ | 2.8 × 10⁵ | [Laughlin et al. 1998](https://doi.org/10.1038/236) |
| 1 bit with spike coding, 10⁶–10⁷ ATP | 8 × 10⁻¹⁴ to 8 × 10⁻¹³ | 3 × 10⁷ to 3 × 10⁸ | [Laughlin et al. 1998](https://doi.org/10.1038/236) |
| One 16-bit floating-point operation on an NVIDIA H100 accelerator, at peak efficiency | 7.1 × 10⁻¹³ | 2.4 × 10⁸ | [Epoch AI 2024](https://epoch.ai/data-insights/ml-hardware-energy-efficiency) |

The joule values in the biological rows are computed in this draft from the ATP counts in the sources. Transmitted bits and floating-point operations are not the same unit: the comparison holds only to orders of magnitude.

Molecular biology works within about one order of magnitude of the thermodynamic limit. Neuronal signaling and digital hardware are 10⁵ to 10⁸ times away from it. [Levy and Calvert (2021)](https://doi.org/10.1073/pnas.2008173118) estimate that cortical computation uses 0.1 W and communication 3.5 W.

The brain's energy advantage therefore lies in architecture more than in the single operation. There is also a direct link between prediction and energy: information that is retained but not predictive is paid for in dissipation (Still et al. 2012).

### 6.3 Quantum computing

Quantum hardware does not raise the ceiling of (1): it moves the resource-bounded frontier on a subclass of tasks.

- **Computability.** A quantum machine computes the same functions as a classical one (Deutsch 1985). The class of environments in (1) does not change.
- **Complexity.** The chain of inclusions (13) holds, where BQP is the class of problems tractable for a quantum computer (Bernstein and Vazirani 1997).
- **Limits.** Unstructured search gains only a quadratic factor (Grover 1996; Bennett et al. 1997). There is no proof that NP-complete problems become tractable (Aaronson 2005). At most n classical bits can be extracted from n qubits (Holevo 1973).
- **Known advantages.** Factoring (Shor 1997), simulation of quantum systems (Lloyd 1996), learning from quantum experiments (Huang et al. 2022), some agent–environment settings with quantum access (Dunjko, Taylor and Briegel 2016).
- **Caveats.** Quantum machine learning faces barren plateaus (McClean et al. 2018) and the dequantization of algorithms once thought advantageous (Tang 2019).

```latex
\mathsf{P} \subseteq \mathsf{BPP} \subseteq \mathsf{BQP} \subseteq \mathsf{PP} \subseteq \mathsf{PSPACE} \qquad (13)
```

The quantum contribution to a task is the difference in performance at equal budget.

```latex
\Delta_Q(\mu; r) \;=\; V_{c \oplus q}(\mu; r) \;-\; V_{c}(\mu; r) \;\ge\; 0 \qquad (14)
```

It counts for classification only if it is positive on tasks of non-negligible weight w. On those tasks, such as materials simulation, the human reference with classical tools is low. Quantum hardware therefore weighs more on the ASI threshold than on the AGI threshold.

The advantage vanishes in (9) if the human collective has the same hardware. This is why the tool date t₀ must be declared.

Accounting for quantum resources requires three relations: error suppression with code distance d, the number of physical qubits, and minimum cryogenic work.

```latex
\begin{aligned} \varepsilon_d \;&\propto\; \left(\frac{p_{\text{phys}}}{p_{\text{thr}}}\right)^{(d+1)/2}, \qquad n_{\text{phys}} \;\approx\; n_L\,(2d^2 - 1), \\ W_{\text{cryo}} \;&\ge\; Q\,\frac{T_h - T_q}{T_q} \end{aligned} \qquad (15)
```

The reference experimental result is a distance-7 surface code on 101 qubits, with 0.143% error per cycle and a 1.1 µs cycle ([Google Quantum AI 2025](https://arxiv.org/abs/2408.13687)). The error falls by a factor of 2.14 each time the distance increases by 2. At a constant factor, an error of 10⁻⁶ requires distance 27, that is, 1457 physical qubits per logical qubit.

The Carnot factor between 300 K and 15 mK is about 2 × 10⁴. Each joule of heat extracted at the qubit level costs at least twenty thousand joules of work at room temperature.

If the interface between agent and environment is classical, a quantum environment with computable amplitudes induces a computable measure on percepts and falls under (1). If the interface is quantum, a channel formalism is needed: quantum strategies (Gutoski and Watrous 2007), quantum networks (Chiribella et al. 2009), [Quantum AIXI](https://arxiv.org/abs/2505.21170) (Perrier 2025).

## 7. Physical-chemical-biological extension: hybrid systems

A hybrid classical-quantum-biological system is judged by the same capability criterion. What changes is the physical model that constrains resources: four coupled dynamics and five constraints.

&#91;embedded content: reference architecture · 1 criterion, 3 substrates, interfaces and shared constraints\]

The capability criterion sits above the substrates and does not depend on them; each substrate brings its own dynamics and costs.

### 7.1 State of biological computing

| Substrate | Demonstrated result | Source |
| --- | --- | --- |
| DNA circuits | Logic gates and neural networks by strand displacement, with computations lasting hours | Qian and Winfree 2011; Cherry and Qian 2018 |
| Chemical reaction networks | Turing universality, with arbitrarily small error probability | Soloveichik et al. 2008 |
| DNA storage | 215 petabytes per gram | Erlich and Zielinski 2017 |
| Neuronal cultures | Learning the game Pong within five minutes of real-time play | [Kagan et al. 2022](https://doi.org/10.1016/j.neuron.2022.09.001) |
| Brain organoids | Speaker recognition on 240 recordings of 8 people, with accuracy of about 78% | [Cai et al. 2023](https://doi.org/10.1038/s41928-023-01069-w) |
| Organoid platforms | Remote access to organoids with lifetimes above 100 days | [Jordan et al. 2024](https://doi.org/10.3389/frai.2024.1376042) |

The demonstrations concern simple tasks and small scales. On Pong, neuronal cultures showed higher sample efficiency than three reinforcement-learning algorithms at matched real time ([Khajehnejad et al. 2024](https://arxiv.org/abs/2405.16946)). This is a hint about the parameter κ, not a measurement on general cognitive tasks.

### 7.2 Computational class

There is no established evidence that biological substrates compute beyond the classical probabilistic class. Chemistry is Turing universal, no more (Magnasco 1997). Quantum effects in biology exist, but their functional role is debated (Lambert et al. 2013; Cao et al. 2020).

In neural tissue the estimated decoherence times, from 10⁻¹³ to 10⁻²⁰ s, are far shorter than neuronal dynamics (Tegmark 2000; Koch and Hepp 2006). The class of the hybrid system therefore remains BQP. Biology changes the constants, not the class.

### 7.3 Dynamical model

The system state has four components: classical registers x, quantum state ϱ, molecule numbers z, membrane potentials V\_m. Each evolves under its own law.

```latex
\begin{aligned} &\text{classical:} && x_{k+1} = F(x_k, y_k) \qquad\qquad\qquad (16) \\ &\text{quantum:} && \dot\varrho = -\tfrac{i}{\hbar}[\hat H, \varrho] + \sum_j \Big( L_j \varrho L_j^\dagger - \tfrac12 \{ L_j^\dagger L_j, \varrho \} \Big) \\ &\text{chemical:} && \partial_t P(\mathbf{z}, t) = \sum_r \big[ a_r(\mathbf{z} - \boldsymbol{\nu}_r)\, P(\mathbf{z} - \boldsymbol{\nu}_r, t) - a_r(\mathbf{z})\, P(\mathbf{z}, t) \big] \\ &\text{neural:} && C_m \dot V_m = -\sum_{i} g_{i}\,(V_m - E_{i}) + I_{\text{syn}} + I_{\text{stim}} \end{aligned}
```

These are, in order, digital logic, the Lindblad (1976) equation, the chemical master equation (Gillespie 1977) and the Hodgkin–Huxley (1952) equation. The components couple through transducers: electrodes, optical channels, chemical signals.

### 7.4 Energy budget and constraints

Total power sums the contributions of the three substrates and the interfaces.

```latex
\begin{aligned} P_{\text{tot}} \;=\;& \underbrace{\nu_c\,\varepsilon_c}_{\text{classical}} \;+\; \underbrace{\dot Q_q\,\frac{T_h - T_q}{\eta\,T_q} + P_{\text{ctrl}}}_{\text{quantum}} \\ &+\; \underbrace{J_{\text{ATP}}\,|\Delta\mu_{\text{ATP}}| + P_{\text{maint}}}_{\text{biological}} \;+\; P_{\text{int}} \end{aligned} \qquad (17)
```

The first term is the rate of classical operations times their energy. The second is the cryogenic work needed to extract heat at temperature T\_q, with efficiency η relative to Carnot, plus control electronics. The third is the ATP flux times its free energy, plus the power needed to maintain the tissue.

Five constraints limit what the system can do with this power.

```latex
\begin{aligned} &\varepsilon_c \ge k_B T \ln 2, \qquad u_J^2\,\Sigma \ge 2 k_B, \\ &k_{\text{on}} \le 4\pi D a N_A, \qquad x_b(t) \in \Omega\ \ \forall t, \\ &\dot I_{\text{int}} \le B \log_2(1 + \mathrm{SNR}) \end{aligned} \qquad (18)
```

1. **Landauer.** Minimum energy per irreversible operation.
2. **Thermodynamic uncertainty.** A biochemical current with relative uncertainty u\_J requires an entropy production Σ of at least 2k\_B/u\_J² (Barato and Seifert 2015).
3. **Diffusion limit.** Reactions cannot exceed the diffusion-limited encounter rate, with D the diffusion coefficient and a the contact radius (Berg and von Hippel 1985).
4. **Viability.** The biological state x\_b must stay within the set Ω of temperature, pH, oxygen and nutrients compatible with life. This implies maintenance power even at rest and a finite lifetime.
5. **Interface.** Information exchange between substrates is limited by the channel capacity of the transducer, with bandwidth B and signal-to-noise ratio SNR (Shannon 1948).

Biochemistry adds its own trade-offs between energy, speed and accuracy. Kinetic proofreading buys accuracy with energy (Hopfield 1974). Sensory adaptation dissipates more when it is faster and more precise (Lan et al. 2012).

### 7.5 Generalized definition and hybrid advantage

The maximum performance obtainable from the composite substrate S is a supremum over physically realizable policies.

```latex
V^{*}_{S}(\mu; r) \;=\; \sup_{\pi \in \Pi(S,\, r)} \mathbb{E}\left[\, q_\mu \mid \pi \,\right], \qquad S = S_c \oplus S_q \oplus S_b \qquad (19)
```

Π(S, r) is the set of policies realizable on S within budget r and constraints (11), (15) and (18). A hybrid system is an AGI or an ASI if it satisfies (6) or (9) with resources measured at the full system boundary. Cryogenics, life support and interfaces are included.

Integrating a substrate is justified only if it improves performance at equal budget.

```latex
\Delta_{\text{hyb}}(\mu; r) \;=\; V^{*}_{c \oplus q \oplus b}(\mu; r) \;-\; \max\left\{ V^{*}_{c},\ V^{*}_{c \oplus q},\ V^{*}_{c \oplus b} \right\}(\mu; r) \qquad (20)
```

The criterion is analogous to the “cellular supremacy” proposed for biocomputing (Grozinger et al. 2019). The time and energy of a task split across substrates follow a generalized Amdahl (1967) law.

```latex
\begin{aligned} t_{\text{task}} \;&\ge\; \sum_{k \in \{c, q, b\}} \frac{N_k\,\tau_k}{W_k} + \frac{N_{\text{int}}\,\ell}{C_{\text{int}}} \\ E_{\text{task}} \;&=\; \sum_{k} N_k\,\varepsilon_k + P_{\text{maint}}\, t_{\text{task}} + E_{\text{int}} \end{aligned} \qquad (21)
```

N\_k is the number of operations on substrate k, τ\_k the time per operation, W\_k the parallelism. N\_int transfers of ℓ bits cross an interface of capacity C\_int. Time scales range from the nanoseconds of digital logic to the microsecond of a quantum error-correction cycle, the millisecond of a nerve impulse and the hours of DNA circuits.

The slowest component in series dominates. A slow substrate pays off only if its work is massively parallel or very efficient per joule.

### 7.6 What to expect from integration

Three testable predictions follow from the data in section 6.

- The molecular component can approach the thermodynamic limit, at the price of long times.
- The neural component offers no advantage per single operation; it may offer one in learning efficiency κ.
- The quantum component contributes on tasks with a demonstrated advantage, mainly at the ASI threshold.

The use of human neural tissue raises open ethical questions, starting with the moral status of organoids (Smirnova et al. 2023).

## 8. Measurement protocol and engineering requirements

A claim of AGI or ASI holds only together with its measurement card and the protocol followed. The protocol has five steps.

1. Declare the task space, weights, human population and tool date. Preregister thresholds and analyses.
2. Build the human references: performance distributions for C1, timed professionals for C3.
3. Run the system on sampled tasks, including tasks created after the end of training.
4. Measure resources at the full system boundary.
5. Compute coverage, per-domain profile, horizon and κ with confidence intervals. Publish the card.

The card reports thirteen entries: (T, w), P\_H, p, θ, θ\_min, h\_ρ, κ, δ, r, α, the number of tasks m and, for ASI, (n, τ, s, t₀) with the equivalent labor L\_eq.

| Code | Requirement | Verification |
| --- | --- | --- |
| RQ1 | System boundary: energy measured at the wall, including cooling, cryogenics, life support and control electronics | Power meter and calorimetry on the whole installation |
| RQ2 | Amortization: training energy and data declared and apportioned over the tasks run | Training log |
| RQ3 | Novelty: a declared share of tasks postdating training or procedurally generated | Creation dates, public generator |
| RQ4 | Replicability: versions, random seeds, external tools and budgets recorded; several repetitions per task | Independent rerun |
| RQ5 | Quantum: logical qubits, code distance, error per cycle, cycle time, decoder latency | Logical memory experiments |
| RQ6 | Biological: cell count, age and lifetime of the tissue, oxygen consumption as an indicator of ATP flux, interface capacity in bits per second | Respirometry, multi-electrode array recordings |
| RQ7 | Hybrid advantage: equal-budget comparison with the best configuration lacking the added substrate, per (20) | Ablation test |
| RQ8 | Ethics: approval for the use of human neural tissue; no assumption about sentience | Ethics committee |

The recommended order of validation proceeds by substrate.

1. Classical system: calibrate thresholds and human references.
2. Classical plus quantum: measure the contribution (14) on tasks with a known theoretical advantage.
3. Hybrid with a biological component: measure the advantage (20), viability and interface capacity.

## 9. Limits, open questions and falsification criteria

The draft fixes a scheme, not final values. Six questions remain open.

- **Conventionality of (T, w).** Different task spaces can classify the same system differently.
- **Collective reference.** Equation (4) is a counterfactual: it must be estimated from historical cases or small-scale experiments.
- **Uncalibrated thresholds.** θ, h and κ require sensitivity studies.
- **Incomputability of (19).** The supremum serves to derive bounds and estimates, not to be computed.
- **Non-homogeneous units.** Transmitted bits, floating-point operations and ATP molecules compare only to orders of magnitude.
- **Agent collectives.** Scaling laws that predict the performance of many coordinated systems are missing (Genewein et al. 2026).

The reference report assumes that alignment and safety are solved to a sufficient degree. This draft does not assume it: it leaves them out of scope.

Three observations would refute the scheme.

1. **Against substrate independence.** A verifiable cognitive task solved by a biological substrate and by no classical or quantum system, at any budget.
2. **Against the sufficiency of the criteria.** A system that satisfies C1–C6 and systematically fails on real out-of-sample cognitive tasks.
3. **Against weak ASI by scale alone.** Collectives of AGI systems that do not outperform a single system on sequential tasks, at any number of agents.

## References

Entries with a link were verified online on 2 December 2026. The others are classic references: volumes and pages should be rechecked before publication.

- Aaronson, S. (2005). NP-complete problems and physical reality. ACM SIGACT News 36(1), 30–52.
- Amdahl, G. M. (1967). Validity of the single processor approach to achieving large scale computing capabilities. AFIPS Conference Proceedings 30, 483–485.
- Barato, A. C., Seifert, U. (2015). Thermodynamic uncertainty relation for biomolecular processes. Physical Review Letters 114, 158101.
- Bekenstein, J. D. (1981). Universal upper bound on the entropy-to-energy ratio for bounded systems. Physical Review D 23, 287–298.
- Bennett, C. H. (1982). The thermodynamics of computation: a review. International Journal of Theoretical Physics 21, 905–940.
- Bennett, C. H., Bernstein, E., Brassard, G., Vazirani, U. (1997). Strengths and weaknesses of quantum computing. SIAM Journal on Computing 26(5), 1510–1523.
- Berg, O. G., von Hippel, P. H. (1985). Diffusion-controlled macromolecular interactions. Annual Review of Biophysics and Biophysical Chemistry 14, 131–160.
- Bernstein, E., Vazirani, U. (1997). Quantum complexity theory. SIAM Journal on Computing 26(5), 1411–1473.
- Bérut, A., Arakelyan, A., Petrosyan, A., Ciliberto, S., Dillenschneider, R., Lutz, E. (2012). Experimental verification of Landauer's principle linking information and thermodynamics. Nature 483, 187–189.
- Bostrom, N. (2014). Superintelligence: Paths, Dangers, Strategies. Oxford University Press.
- Cai, H., Ao, Z., Tian, C., et al. (2023). [Brain organoid reservoir computing for artificial intelligence](https://doi.org/10.1038/s41928-023-01069-w). Nature Electronics 6, 1032–1039.
- Cao, J., Cogdell, R. J., Coker, D. F., et al. (2020). Quantum biology revisited. Science Advances 6, eaaz4888.
- Chen, E. K., Belkin, M., Bergen, L., Danks, D. (2026). [Does AI already have human-level intelligence? The evidence is clear](https://doi.org/10.1038/d41586-026-00285-6). Nature 650, 36–40.
- Cherry, K. M., Qian, L. (2018). Scaling up molecular pattern recognition with DNA-based winner-take-all neural networks. Nature 559, 370–376.
- Chiribella, G., D'Ariano, G. M., Perinotti, P. (2009). Theoretical framework for quantum networks. Physical Review A 80, 022339.
- Chollet, F. (2019). [On the measure of intelligence](https://arxiv.org/abs/1911.01547). arXiv:1911.01547.
- Clopper, C. J., Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. Biometrika 26(4), 404–413.
- Deutsch, D. (1985). Quantum theory, the Church–Turing principle and the universal quantum computer. Proceedings of the Royal Society A 400, 97–117.
- Dunjko, V., Taylor, J. M., Briegel, H. J. (2016). Quantum-enhanced machine learning. Physical Review Letters 117, 130501.
- Epoch AI (2024). [Leading ML hardware becomes 40% more energy-efficient each year](https://epoch.ai/data-insights/ml-hardware-energy-efficiency). By R. Rahman, 23 October 2024.
- Erlich, Y., Zielinski, D. (2017). DNA Fountain enables a robust and efficient storage architecture. Science 355, 950–954.
- Fourati, F. (2025). [A coherence-based measure of AGI](https://arxiv.org/abs/2510.20784). arXiv:2510.20784.
- Genewein, T. (2026). [What comes after AGI?](https://institute.deepmind.com/essays/what-comes-after-agi/) DeepMind Institute, 19 November 2026.
- Genewein, T., Franklin, M., Lerchner, A., et al. (2026). [From AGI to ASI](https://arxiv.org/abs/2606.12683). arXiv:2606.12683.
- Gillespie, D. T. (1977). Exact stochastic simulation of coupled chemical reactions. Journal of Physical Chemistry 81(25), 2340–2361.
- Google Quantum AI and Collaborators (2025). [Quantum error correction below the surface code threshold](https://arxiv.org/abs/2408.13687). Nature 638, 920–926.
- Grover, L. K. (1996). A fast quantum mechanical algorithm for database search. Proceedings of the 28th ACM Symposium on Theory of Computing, 212–219.
- Grozinger, L., Amos, M., Gorochowski, T. E., et al. (2019). Pathways to cellular supremacy in biocomputing. Nature Communications 10, 5250.
- Gutoski, G., Watrous, J. (2007). Toward a general theory of quantum games. Proceedings of the 39th ACM Symposium on Theory of Computing, 565–574.
- Hendrycks, D., Song, D., Szegedy, C., et al. (2025). [A definition of AGI](https://arxiv.org/abs/2510.18212). arXiv:2510.18212.
- Hodgkin, A. L., Huxley, A. F. (1952). A quantitative description of membrane current and its application to conduction and excitation in nerve. Journal of Physiology 117(4), 500–544.
- Holevo, A. S. (1973). Bounds for the quantity of information transmitted by a quantum communication channel. Problems of Information Transmission 9(3), 177–183.
- Hopfield, J. J. (1974). Kinetic proofreading: a new mechanism for reducing errors in biosynthetic processes requiring high specificity. PNAS 71(10), 4135–4139.
- Huang, H.-Y., Broughton, M., Cotler, J., et al. (2022). Quantum advantage in learning from experiments. Science 376, 1182–1186.
- Hutter, M. (2005). Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability. Springer.
- Jordan, F. D., Kutter, M., Comby, J.-M., Brozzi, F., Kurtys, E. (2024). [Open and remotely accessible Neuroplatform for research in wetware computing](https://doi.org/10.3389/frai.2024.1376042). Frontiers in Artificial Intelligence 7, 1376042.
- Kagan, B. J., Kitchen, A. C., Tran, N. T., et al. (2022). [In vitro neurons learn and exhibit sentience when embodied in a simulated game-world](https://doi.org/10.1016/j.neuron.2022.09.001). Neuron 110(23), 3952–3969.
- Kempes, C. P., Wolpert, D., Cohen, Z., Pérez-Mercader, J. (2017). [The thermodynamic efficiency of computations made in cells across the range of life](https://arxiv.org/abs/1706.05043). Philosophical Transactions of the Royal Society A 375, 20160343.
- Khajehnejad, M., Habibollahi, F., Paul, A., Razi, A., Kagan, B. J. (2024). [Biological neurons compete with deep reinforcement learning in sample efficiency in a simulated gameworld](https://arxiv.org/abs/2405.16946). arXiv:2405.16946.
- Koch, C., Hepp, K. (2006). Quantum mechanics in the brain. Nature 440, 611–612.
- Kwa, T., West, B., Becker, J., et al. (2025). [Measuring AI ability to complete long tasks](https://arxiv.org/abs/2503.14499). arXiv:2503.14499.
- Lambert, N., Chen, Y.-N., Cheng, Y.-C., Li, C.-M., Chen, G.-Y., Nori, F. (2013). Quantum biology. Nature Physics 9, 10–18.
- Lan, G., Sartori, P., Neumann, S., Sourjik, V., Tu, Y. (2012). The energy–speed–accuracy trade-off in sensory adaptation. Nature Physics 8, 422–428.
- Landauer, R. (1961). Irreversibility and heat generation in the computing process. IBM Journal of Research and Development 5(3), 183–191.
- Laughlin, S. B., de Ruyter van Steveninck, R. R., Anderson, J. C. (1998). [The metabolic cost of neural information](https://doi.org/10.1038/236). Nature Neuroscience 1, 36–41.
- Legg, S., Hutter, M. (2007). Universal intelligence: a definition of machine intelligence. Minds and Machines 17, 391–444.
- Leike, J., Hutter, M. (2015). Bad universal priors and notions of optimality. Proceedings of the 28th Conference on Learning Theory, PMLR 40, 1244–1259.
- Levy, W. B., Calvert, V. G. (2021). [Communication consumes 35 times more energy than computation in the human cortex, but both costs are needed to predict synapse number](https://doi.org/10.1073/pnas.2008173118). PNAS 118(18), e2008173118.
- Lindblad, G. (1976). On the generators of quantum dynamical semigroups. Communications in Mathematical Physics 48, 119–130.
- Lloyd, S. (1996). Universal quantum simulators. Science 273, 1073–1078.
- Lloyd, S. (2000). Ultimate physical limits to computation. Nature 406, 1047–1054.
- Magnasco, M. O. (1997). Chemical kinetics is Turing universal. Physical Review Letters 78, 1190–1193.
- Margolus, N., Levitin, L. B. (1998). The maximum speed of dynamical evolution. Physica D 120, 188–195.
- McClean, J. R., Boixo, S., Smelyanskiy, V. N., Babbush, R., Neven, H. (2018). Barren plateaus in quantum neural network training landscapes. Nature Communications 9, 4812.
- Milo, R., Phillips, R. (2015). Cell Biology by the Numbers. Garland Science.
- Morris, M. R., Sohl-Dickstein, J., Fiedel, N., Warkentin, T., Dafoe, A., Faust, A., Farabet, C., Legg, S. (2024). [Position: Levels of AGI for operationalizing progress on the path to AGI](https://proceedings.mlr.press/v235/morris24b.html). Proceedings of the 41st International Conference on Machine Learning, PMLR 235, 36308–36321.
- OpenAI (2018). OpenAI Charter.
- Perrier, E. (2025). [Quantum AIXI: universal intelligence via quantum information](https://arxiv.org/abs/2505.21170). arXiv:2505.21170.
- Qian, L., Winfree, E. (2011). Scaling up digital circuit computation with DNA strand displacement cascades. Science 332, 1196–1201.
- Shannon, C. E. (1948). A mathematical theory of communication. Bell System Technical Journal 27, 379–423 and 623–656.
- Shor, P. W. (1997). Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer. SIAM Journal on Computing 26(5), 1484–1509.
- Smirnova, L., Caffo, B. S., Gracias, D. H., et al. (2023). Organoid intelligence (OI): the new frontier in biocomputing and intelligence-in-a-dish. Frontiers in Science 1, 1017235.
- Soloveichik, D., Cook, M., Winfree, E., Bruck, J. (2008). Computation with finite stochastic chemical reaction networks. Natural Computing 7, 615–633.
- Still, S., Sivak, D. A., Bell, A. J., Crooks, G. E. (2012). Thermodynamics of prediction. Physical Review Letters 109, 120604.
- Tang, E. (2019). A quantum-inspired classical algorithm for recommendation systems. Proceedings of the 51st ACM Symposium on Theory of Computing, 217–228.
- Tegmark, M. (2000). Importance of quantum decoherence in brain processes. Physical Review E 61, 4194–4206.
- Wolpert, D. H., Macready, W. G. (1997). No free lunch theorems for optimization. IEEE Transactions on Evolutionary Computation 1(1), 67–82.
