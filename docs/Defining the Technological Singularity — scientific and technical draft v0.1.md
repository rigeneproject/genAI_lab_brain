# Defining the Technological Singularity: operational criteria, dynamical-physical formulation and extension to hybrid classical-quantum-biological substrates

**Version:** 0.1 (Scientific and Technical Draft) · **Date:** 2 December 2026 · **Author:** Roberto De Biase (`@rigeneproject`) · **Companion documents:** *Defining AGI and ASI v1.2* (Track B, `defining_agi_asi`), *Multi-agent generative AI laboratory* (Track A, `genAI_lab_brain`) · **Executable companion:** `defining_singularity/` (`singularity_metrics`, `scripts/run_sensitivity_study.py`, `tests/`)

---

## Summary

The expression *technological singularity* is used in at least nine incompatible senses (Sandberg 2010): accelerating change, self-improving technology, intelligence explosion, emergence of superintelligence, prediction horizon, phase transition, complexity explosion, inflexion point and infinite progress. None of these is currently stated in a form that can be certified or falsified from data. This draft proposes a definition with the same discipline adopted in *Defining AGI and ASI v1.2*: substrate-independent operational criteria, preregistered parameters, two-sided statistical certification, and physical bounds that are descriptive rather than definitional.

The central move is to treat the singularity not as an *event* or a *state* but as a **dynamical regime** of a socio-technical system $\Sigma$ containing an AI subsystem $S$. AGI and ASI (v1.2) are *states* in capability space; the singularity is a property of the *trajectory* between and beyond them. Six criteria are defined: $\Sigma_1$ closure of the improvement loop (human share $\lambda_H \le 0.10$ and $\mathrm{AGI}_{90}$ on the R&D task class); $\Sigma_2$ endogenous superexponential growth of a preregistered capability index $K(t)$, i.e. returns exponent $m > 1$ in $\dot K = cK^m$ certified net of exogenous inputs over at least four doublings; $\Sigma_3$ a growth-mode transition of global output ($g_Y \ge 30\%/\text{yr}$, ten times the industrial mode); $\Sigma_4$ collapse of the human prediction horizon below the adaptation time; $\Sigma_5$ inversion of the control time, measured by a civilisational Deborah number $\mathrm{De} = \tau_{\text{adapt}}/T_d \ge 10$; $\Sigma_6$ physical and statistical admissibility. Three certifiable regimes follow: **TS-w** (weak or local intelligence explosion, $\Sigma_1 \wedge \Sigma_2 \wedge \Sigma_6$, admissible at laboratory scale), **TS-e** (economic singularity, $\Sigma_3 \wedge \Sigma_6$) and **TS-s** (strong, Vingean singularity, all six). The mathematical singularity **TS-$\infty$** ($K \to \infty$ at finite $t_c$) is retained only as a theoretical class, exactly as *Strong ASI* in v1.2: Landauer, Margolus-Levitin and Bekenstein bounds, the finite power available to $\Sigma$ and the light-speed limit on resource growth make every superexponential phase a **transient** between an exponential regime and an envelope-limited one.

The formulation yields model-free estimators (doubling-time contraction $\rho = 2^{1-m}$; local exponent $m(t) = 1 + \dot g/g^2$), a nested model family (exponential, logistic, hyperbolic, regularised returns equation) with BIC selection, an explicit *indistinguishability horizon* (5-7 doublings at $m = 1.2$ for 5-20 % measurement noise), closed forms for blow-up time, saturation time and takeoff duration, and a laboratory protocol in which $\hat m$ can be measured on a closed, equal-budget self-improvement loop. Applied illustratively to public data (December 2026), the global system is in regime **TS-0**: the contraction of frontier task-horizon doubling times from about 7 to about 3.6 months is *consistent with* $m \approx 1.2$ but is uncertified ($\Sigma_1$ fails, inputs uncontrolled, indices changed), world output grows at about 3 %/yr, and $\mathrm{De} \approx 7$ at $\tau_{\text{adapt}} = 2$ yr lies above parity but below the strong threshold.

---

## 1. State of the art

### 1.1 Origins and the nine senses of the term

The word entered the field through Ulam's (1958) recollection of von Neumann's remark on accelerating progress approaching an "essential singularity" in human history, through Good's (1965) *ultraintelligent machine* and the resulting *intelligence explosion*, Solomonoff's (1985) *infinity point*, and Vinge's (1993) essay, which combined three ideas that are logically distinct: creation of greater-than-human intelligence, a runaway of self-improvement, and a horizon beyond which human prediction fails. Kurzweil (2005) added a fourth, the *law of accelerating returns*, with a dated forecast (2045). Chalmers (2010) gave the first philosophically explicit argument ($\mathrm{AI} \to \mathrm{AI}^{+} \to \mathrm{AI}^{++}$) resting on a *proportionality thesis* (increases in intelligence yield proportional increases in the capacity to design intelligence) and listed its *defeaters*. Bostrom (2014) introduced the kinetic model $\dot I = \mathcal{O}/\mathcal{R}$ (optimisation power over recalcitrance) and the fast/moderate/slow takeoff classes. Yudkowsky (2013) framed the question as one of *returns on cognitive reinvestment*. Sandberg's (2010) taxonomy of nine models, and the collection by Eden et al. (2012), document that these senses do not entail one another.

### 1.2 Growth-theoretic literature

The oldest quantitative statement of a finite-time singularity is von Foerster, Mora and Amiot (1960), who fitted world population with $\dot N \propto N^{2}$ and obtained a blow-up on Friday 13 November 2026, nineteen days before this draft; the demographic transition of the 1960s-70s falsified the hyperbolic phase, which is the canonical example of an early hyperbolic segment later revealed as logistic. Kremer (1993) derived the same hyperbolic law from population-proportional idea generation; Johansen and Sornette (2001) found finite-time singular fits with log-periodic corrections in population, output and financial indices; Hanson (2000) described history as a sequence of exponential *growth modes* whose doubling times fall from roughly a quarter-million years (foraging) to about a millennium (farming) to about fifteen years (industry). Modern growth theory supplies the mechanism and its limits: in the semi-endogenous model of Jones (1995), $\dot A = \delta A^{\phi} L_A^{\lambda}$ with $\phi < 1$ (ideas get harder to find; Bloom et al. 2020 estimate an aggregate $\beta = 1-\phi \approx 3$); Aghion, Jones and Jones (2019) show that automation can produce a *Type I* singularity (growth rate infinite in finite time) or a *Type II* singularity (growth rate unbounded only asymptotically), but also that a *Baumol* bottleneck of non-automated essential tasks bounds growth; Nordhaus (2021) proposes seven empirical tests of an approaching economic singularity and finds, as of the 2010s, little evidence; Trammell and Korinek (2023) review the conditions under which transformative AI yields explosive growth; Roodman (2020) fits a stochastic hyperbolic model to gross world product and places substantial probability on a blow-up within this century; Davidson (2023), Erdil and Besiroglu (2023) and Korinek and Suh (2024) model AI automation explicitly and adopt $g_Y \ge 30\%/\text{yr}$ as the operational meaning of *explosive growth*.

### 1.3 Intelligence-explosion models and recent empirical work

Eth and Davidson (2025) formalise the *software intelligence explosion* through a single returns parameter $r$: with research input proportional to software level, progress accelerates if and only if $r > 1$; they argue that estimates for AI software R&D place substantial probability above 1 while straddling the threshold. Davidson, Hadshar and MacAskill (2025) distinguish three feedback loops (software, chip technology, chip production) with different lags; Davidson and Houlden (2025) estimate about 60 % probability that such an explosion compresses more than three years of progress into one year and about 20 % that it compresses more than ten. Epoch AI (2024) reviews the returns-to-software evidence and is more sceptical about its duration. On the measurement side, Kwa et al. (2025) introduced the 50 % *task-completion time horizon* $h_{50}$, with a doubling time of about 7 months over 2019-2025; METR's Time Horizon 1.1 (January 2026) and Q4-2026 update (November 2026) report post-2023 doubling times of 131 days and, on the combined TH1.1+TH2 suite, 3.61 months (95 % CI 2.08-4.94 months). Ho et al. (2024) measure algorithmic progress in language models as a doubling of effective compute every ~8 months; Sevilla et al. (2022) and Epoch AI (2024b) document training-compute growth of 4-5x per year. Closed self-improvement loops now exist at small scale: the Darwin Gödel Machine (Zhang et al. 2025) raises its own SWE-bench score from 20.0 % to 50.0 % by modifying its own code, relaxing Schmidhuber's (2007) Gödel-machine proof requirement to empirical validation; AlphaEvolve (Novikov et al. 2025) and related systems improve components of their own training pipeline by measured, single-digit-percent margins.

### 1.4 Critiques

Modis (2002, 2006) argues that every "exponential" in Kurzweil's compilations is the early segment of a logistic; Walsh (2016) lists arguments against an explosion (the *fast-thinking dog*, anthropocentrism, diminishing returns, limits of intelligence, computational complexity); Chollet (2017) argues that intelligence is situational and bottlenecked by the environment, so recursive self-improvement cannot be unbounded; Hutter (2012) shows that an *inward* speed explosion may be unobservable from outside; Yampolskiy (2015) catalogues limits on recursively self-improving software; Thompson et al. (2020) document the unsustainable compute scaling of deep learning. Nordhaus (2021) stresses that an economic singularity requires an elasticity of substitution between information capital and other inputs above one.

### 1.5 What is missing

(i) A definition that separates the senses of the term into independently testable criteria; (ii) estimators of the returns exponent that control for exogenous inputs and quantify when hyperbolic and logistic trajectories can be told apart; (iii) an explicit link to the AGI/ASI states of v1.2 (takeoff as a trajectory property); (iv) an explicit physical envelope that converts "infinite" into a bounded transient with a computable duration; (v) a laboratory-scale protocol.

---

## 2. Requirements for a scientific definition

- **R1 Regime, not event.** The definition applies to a window $W = [t_0, t_1]$ of the trajectory of $\Sigma$; "onset" is the start of the first certified window.
- **R2 Substrate independence.** Criteria refer to measurable dynamics of a capability index and of output; classical, quantum or biological substrates enter only through resource accounting and physical bounds (as in v1.2).
- **R3 Separation of senses.** Each folk sense maps to exactly one criterion; conjunctions define regimes.
- **R4 Endogeneity.** Superexponentiality must be attributed to the improvement loop, net of growth in exogenous inputs (compute, energy, capital, human labour).
- **R5 Minimum evidence.** No certification on fewer than $k_{\min} = 4$ doublings of the index, with a declared *indistinguishability horizon*.
- **R6 Two-sample, conjunctive certification.** Confidence intervals from a block bootstrap of the time series; conjunctions by Intersection-Union Test (Berger 1982) at level $\alpha = 0.05$.
- **R7 Physical admissibility.** Every fitted blow-up time $t_c$ is reported with the saturation time $t_{\text{sat}}$ at which the trajectory meets the physical envelope; divergence is excluded by construction.
- **R8 Preregistration and full-boundary accounting.** The parameter tuple $\Theta_{TS}$ is hash-locked before the window is read; resources are metered at the boundary $\partial\Sigma$ (Tier A wall-plug or Tier B proxy, v1.2 Sec. 4.4).

---

## 3. Measurable parameters and criteria

| Symbol | Meaning | Unit | Default / threshold | Primary data source |
| :--- | :--- | :--- | :--- | :--- |
| $K(t)$ | Preregistered cardinal capability index ($K_h = h_{50}$; $K_c = C_{\text{eff}}$; $K_Y = Y$) | hours; FLOP-eq.; USD | — | METR time-horizon suites; Epoch AI; World Bank / Maddison |
| $g, T_d$ | Growth rate $\dot K/K$, doubling time $\ln 2/g$ | 1/yr; yr | — | derived |
| $m$ | Returns exponent in $\dot K = cK^m$; $\rho = 2^{1-m}$ | — | $\hat m^{-} > 1$, $\hat m \ge m^{\ast} = 1.2$ | derived (Sec. 5.2, 5.7) |
| $k_{\min}$ | Minimum doublings in the certification window | — | 4 | — |
| $\lambda_H$ | Human share of improvement-loop effort | — | $\le \varepsilon_H = 0.10$ | loop ledger (lab); labour accounts (global) |
| $C_{90}^{(R\&D)}, h_{0.8}$ | v1.2 coverage and horizon on the R&D task class | —; h | $\ge 0.90$; $\ge 167$ h | RE-Bench-type suites; v1.2 protocol |
| $\phi, \lambda, \eta$ | Semi-endogenous parameters; $m = \phi + \lambda\eta$ | — | explosive iff $> 1$ | Bloom et al. (2020); Eth and Davidson (2025) |
| $g_Y, \kappa, n_d$ | Output growth, mode multiplier, sustained doublings | 1/yr; —; — | $g_Y \ge \kappa \bar g_{\text{prev}}$, $\kappa = 10$ (30 %/yr); $n_d \ge 2$ | national accounts |
| $T_{\text{pred}}^{H}, T_{\text{pred}}^{S}$ | Prediction horizons (skill $\ge s^{\ast} = 0.10$) | yr | $T^{H}_{\text{pred}} \le \tau_{\text{adapt}}$; $T^{S}/T^{H} \ge \kappa_{\text{pred}} = 10$ | frozen-tool forecasting panels |
| $\tau_{\text{adapt}}$ | Human/institutional adaptation time | yr | 2 (sensitivity 1-5) | adoption and regulatory lag statistics |
| $\mathrm{De}$ | Civilisational Deborah number $\tau_{\text{adapt}}/T_d$ | — | $\ge \mathrm{De}^{\ast} = 10$ (parity level 1 also reported) | derived |
| $K_{\max}, t_{\text{sat}}, \Delta_{TS}$ | Physical envelope, saturation time, regime duration | —; yr; yr | reported with every fit | Sec. 6 |
| $\alpha, \Delta\mathrm{BIC}^{\ast}$ | Certification level, model-selection margin | — | 0.05; 10 | Kass and Raftery (1995) |
| $r$ | Resource vector $(t, E, N, \chi_{\text{cost}})$ at $\partial\Sigma$ | mixed | Tier A / Tier B | v1.2 Sec. 4.4 |

The preregistered tuple is
$$\Theta_{TS} = \big(\Sigma, \partial\Sigma, K, \mathcal{P}_K, W, k_{\min}, \varepsilon_H, m^{\ast}, \alpha, \Delta\mathrm{BIC}^{\ast}, \kappa, n_d, s^{\ast}, \kappa_{\text{pred}}, \tau_{\text{adapt}}, \mathrm{De}^{\ast}, K_{\max}, r\big).$$

---

## 4. Technical definition

### 4.1 Objects

A **socio-technical system** $\Sigma$ with resource boundary $\partial\Sigma$ contains an **AI subsystem** $S$ (monolithic or collective, as in v1.2) and a human component $H$ (researchers, institutions, markets). The **improvement loop** $\mathcal{L}$ is the process that produces $\dot K$; its inputs are human effort $E_H$, machine effort $E_S$ and exogenous inputs $X(t)$ (physical compute $C_{\text{phys}}$, power $P$, capital, data). A **capability index** $K(t) > 0$ is a cardinal measure with a fixed measurement protocol $\mathcal{P}_K$; growth rate $g = \dot K/K$ and doubling time $T_d = \ln 2 / g$. Two indices are recommended for $S$ and one for $\Sigma$: $K_h(t) = h_{50}(t)$ (the 50 % task horizon used in v1.2 criterion C3), $K_c(t) = C_{\text{eff}}(t) = A(t)\,C_{\text{phys}}(t)$ (effective compute: algorithmic multiplier times physical compute) and $K_Y(t) = Y(t)$ (gross world product at constant prices).

### 4.2 Criteria

- **$\Sigma_1$ — Loop closure.** Over $W$, the human share $\lambda_H = E_H/(E_H + E_S) \le \varepsilon_H$ (default 0.10, effort measured in preregistered cost- or time-weighted units), and $S$ is certified $\mathrm{AGI}_{90}$ on the R&D task class $\mathcal{T}_{R\&D}$ (coverage $C^{(R\&D)}_{90}(S) \ge 0.90$, autonomy $h_{0.8}^{-} \ge 167$ h) under the v1.2 protocol. Rationale: while humans are the binding input, $\dot K$ is bounded by human growth rates and the loop cannot be endogenous.
- **$\Sigma_2$ — Endogenous superexponentiality.** Over a window spanning at least $k_{\min} = 4$ doublings of $K$, the returns exponent estimated net of exogenous inputs satisfies $\hat m^{-}_{1-\alpha} > 1$ and $\hat m \ge m^{\ast} = 1.2$, and the hyperbolic model is preferred over both the exponential and the logistic model by $\Delta\mathrm{BIC} \ge 10$. Equivalently, successive doubling times contract with $\hat\rho^{+}_{1-\alpha} < 1$ and $\hat\rho \le 2^{-0.2} \approx 0.87$.
- **$\Sigma_3$ — Growth-mode transition.** $g_Y(t) \ge \kappa\,\bar g_{\text{prev}}$ with $\kappa = 10$ (default $\bar g_{\text{prev}} = 3\%/\text{yr}$, hence $g_Y \ge 30\%/\text{yr}$) sustained for at least $n_d = 2$ doublings of $Y$, with the accelerating model preferred over the logistic one by $\Delta\mathrm{BIC} \ge 10$. The fitted $t_c$ is reported as Type I if it falls inside the admissible window of $\Sigma_6$ and Type II otherwise (Aghion, Jones and Jones 2019).
- **$\Sigma_4$ — Prediction-horizon collapse.** For a human forecasting panel whose tools are frozen at $t_0$, on a preregistered indicator set, $T^{H}_{\text{pred}}(t) \le \tau_{\text{adapt}}$, and the epistemic asymmetry $T^{S}_{\text{pred}}/T^{H}_{\text{pred}} \ge \kappa_{\text{pred}} = 10$.
- **$\Sigma_5$ — Control-time inversion.** $\mathrm{De}(t) = \tau_{\text{adapt}} / T_d(t) \ge \mathrm{De}^{\ast} = 10$ for the preregistered consequential index (default $K_h$), with $\tau_{\text{adapt}} = 2$ yr; the parity value $\mathrm{De} \ge 1$ is reported as a leading indicator.
- **$\Sigma_6$ — Physical and statistical admissibility.** Every fitted trajectory is reported with $t_c$, $t_{\text{sat}}$, $\Delta_{TS}$ and the envelope $K_{\max}(P, \varepsilon_{\text{op}}, T)$ of Sec. 6; divergence is excluded; all component tests hold at level $\alpha$ and the conjunction is evaluated by IUT; resources are metered at $\partial\Sigma$.

### 4.3 Definitions

**Definition 1 (weak or local singularity, TS-w).** $\Sigma$ is in a weak singularity regime over $W$ iff $\Sigma_1 \wedge \Sigma_2 \wedge \Sigma_6$. A bounded laboratory system is admissible; the regime is then *local* to $\Sigma$ and says nothing about the world outside $\partial\Sigma$.

**Definition 2 (economic singularity, TS-e).** The global economy is in an economic singularity regime over $W$ iff $\Sigma_3 \wedge \Sigma_6$.

**Definition 3 (strong or Vingean singularity, TS-s).** The global system is in a strong singularity regime over $W$ iff $\Sigma_1 \wedge \Sigma_2 \wedge \Sigma_3 \wedge \Sigma_4 \wedge \Sigma_5 \wedge \Sigma_6$.

**Definition 4 (mathematical singularity, TS-$\infty$).** $K(t) \to \infty$ as $t \to t_c < \infty$. Physically inadmissible under $\Sigma_6$; retained as the asymptotic class to which $\dot K = cK^m$, $m > 1$, belongs when $K_{\max} \to \infty$, in the same role as *Strong ASI* ($L_{\text{eq}} = \infty$) in v1.2.

Regime **TS-0** denotes the absence of every dynamic certification (exponential or sub-exponential growth). Labels are properties of windows: a system may enter TS-w, saturate, and return to TS-0 ("fizzle"); the *onset* $t_{\text{on}}$ is the first instant of the first certified window and the *duration* is $\Delta_{TS} = t_{\text{sat}} - t_{\text{on}}$.

### 4.4 Relation to AGI and ASI

$\mathrm{AGI}_p$ and ASI (v1.2) are *states*: sets in capability space certified by coverage, floor, horizon, efficiency and robustness tests at a given resource budget. The singularity is a *regime*: a property of $\dot K$ along the trajectory. The two are linked by the **takeoff**,
$$T_{\text{takeoff}} = t(\mathrm{ASI}) - t(\mathrm{AGI}_{90}) = \int_{K_{\mathrm{AGI}}}^{K_{\mathrm{ASI}}} \frac{dK}{\mathcal{O}(K)/\mathcal{R}(K)},$$
classified as *fast* if $T_{\text{takeoff}} < \tau_{\text{adapt}}$, *moderate* if $\tau_{\text{adapt}} \le T_{\text{takeoff}} < 10\,\tau_{\text{adapt}}$, *slow* otherwise (Bostrom's 2014 classes anchored to the same adaptation time as $\Sigma_5$). TS-w is neither necessary nor sufficient for ASI: an exponential loop ($m = 1$) reaches any finite ASI level after $\log_2(K_{\mathrm{ASI}}/K_{\mathrm{AGI}})$ doublings without ever being superexponential (slow takeoff without singularity), and a TS-w regime may saturate before the ASI level (fizzle). $\Sigma_1$ makes $\mathrm{AGI}_{90}$ on the R&D class a *precondition* of TS-w, so the ordering $\mathrm{AGI}_{90}^{(R\&D)} \to \text{TS-w} \to \mathrm{ASI}$ is the generic fast-takeoff path, and $\mathrm{AGI}_{90} \to \mathrm{ASI}$ with $m \le 1$ the generic slow one.

### 4.5 Mapping to the folk senses

| Sandberg (2010) sense | Criterion / object in this draft |
| :--- | :--- |
| A. Accelerating change | $\Sigma_2$ on $K$ or $\Sigma_3$ on $Y$ (superexponential, $m > 1$) |
| B. Self-improving technology | $\Sigma_1$ (closure) |
| C. Intelligence explosion | TS-w $= \Sigma_1 \wedge \Sigma_2 \wedge \Sigma_6$ |
| D. Emergence of superintelligence | the ASI *state* of v1.2 (not a regime) |
| E. Prediction horizon | $\Sigma_4$ |
| F. Phase transition | model-selection switch (exponential $\to$ hyperbolic) at $t_{\text{on}}$ |
| G. Complexity explosion | optional index $K_{\mathcal{C}}$ (e.g. MDL of the system's own description) under $\Sigma_2$ |
| H. Inflexion point | excluded: the inflexion of a logistic is the *opposite* signature ($\dot g < 0$) |
| I. Infinite progress | TS-$\infty$, physically excluded by $\Sigma_6$ |

### 4.6 Out of scope

Normative questions (desirability, alignment, governance; see *Informational Governance of ASI*), consciousness, and dated forecasts. The draft defines what would have to be measured for a dated forecast to be checkable.

---

## 5. Mathematical formulation

### 5.1 Returns equation and its three regimes

Write Bostrom's kinetic law as $\dot K = \mathcal{O}(K, t)/\mathcal{R}(K)$ with optimisation power $\mathcal{O} = \mathcal{O}_H(t) + \mathcal{O}_S(K)$. In the closed regime of $\Sigma_1$, $\mathcal{O}_S \gg \mathcal{O}_H$; with power-law ansätze $\mathcal{O}_S \propto K^{a}$, $\mathcal{R} \propto K^{b}$,
$$\dot K = c\,K^{m}, \qquad m = a - b .$$
Solutions from $K(0) = K_0$:
$$K(t) = \begin{cases} \big[K_0^{1-m} + c(1-m)\,t\big]^{1/(1-m)} & m < 1 \quad (\text{power law, sub-exponential}),\\[2pt] K_0\,e^{ct} & m = 1 \quad (\text{exponential}),\\[2pt] \big[K_0^{1-m} - c(m-1)\,t\big]^{-1/(m-1)} & m > 1 \quad (\text{hyperbolic, blow-up at } t_c), \end{cases}$$
$$t_c = \frac{K_0^{1-m}}{c\,(m-1)} \quad (m > 1).$$
Von Foerster's population law is the case $m = 2$: $K = K_0/(1 - cK_0 t)$, $t_c = 1/(cK_0)$. The proportionality thesis of Chalmers (2010) is $a = 1$; then $m = 1 - b$, and the explosion ($m > 1$) requires $b < 0$, i.e. recalcitrance that *decreases* with capability. Constant recalcitrance ($b = 0$) gives exactly exponential growth, and recalcitrance that merely grows sub-linearly ($0 < b < 1$) already yields a sub-exponential regime. This makes explicit that an intelligence explosion is a claim about recalcitrance, not only about optimisation power.

### 5.2 Doubling-time contraction and the local exponent

The time to double from level $K$ is
$$T_d(K) = \frac{K^{1-m}\,(2^{1-m} - 1)}{c\,(1-m)} \ (m \ne 1), \qquad T_d = \frac{\ln 2}{c} \ (m = 1),$$
so consecutive doubling times satisfy
$$\rho \equiv \frac{T_d(2K)}{T_d(K)} = 2^{\,1-m}, \qquad m = 1 - \log_2 \rho, \qquad \frac{t_c}{T_d(K_0)} = \frac{1}{1-\rho} \ (m > 1).$$
The blow-up thus occurs after a *finite time* but an *infinite number of doublings*: a geometric series of shrinking doublings. Along *any* trajectory, the **local returns exponent** is model-free:
$$m(t) \equiv \frac{d\ln \dot K}{d \ln K} = 1 + \frac{\dot g(t)}{g(t)^2},$$
so $m > 1 \iff \dot g > 0$ (superexponential), $m = 1 \iff$ exponential, $m < 1 \iff \dot g < 0$ (including every logistic beyond its inflexion). Two doubling-time measurements $T_{d,0}$ and $T_{d,1}$ separated by $n$ doublings give the implied $\rho = (T_{d,1}/T_{d,0})^{1/n}$.

| $m$ | $\rho$ per doubling | $t_c / T_{d,0}$ | 4th/1st doubling time | 10-doubling takeoff $/T_{d,0}$ | 20-doubling takeoff $/T_{d,0}$ |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1.0 | 1.000 | $\infty$ | 1.000 | 10.00 | 20.00 |
| 1.1 | 0.933 | 14.93 | 0.812 | 7.47 | 11.20 |
| 1.2 | 0.871 | 7.73 | 0.660 | 5.79 | 7.24 |
| 1.3 | 0.812 | 5.33 | 0.536 | 4.66 | 5.24 |
| 1.5 | 0.707 | 3.41 | 0.354 | 3.31 | 3.41 |
| 2.0 | 0.500 | 2.00 | 0.125 | 2.00 | 2.00 |

*(Table 1, `returns_exponent_table` in `sensitivity_results_v0.1.json`.)*

**Worked example (illustrative, not a certification).** METR's frontier 50 % time-horizon doubling time moved from about 7.0 months (2019-2025) to 3.61 months (95 % CI 2.08-4.94) on the combined 2026 suite. If the two measurements are $n = 5$ doublings apart, the implied $\rho = 0.876$ and $m = 1.19$ (CI 1.10-1.35); for $n = 4$, $m = 1.24$ (1.13-1.44); for $n = 6$, $m = 1.16$ (1.08-1.29). All values exceed 1, but the index changed (TH1 $\to$ TH1.1 $\to$ TH2), training compute and human R&D labour grew by large factors over the same period, and $\Sigma_1$ does not hold; the observation is *consistent with* $m > 1$ and fails every certification requirement of $\Sigma_2$ (R4, R5).

### 5.3 Semi-endogenous growth, the returns ratio, and the Baumol bound

With the Jones (1995) law $\dot A = \delta A^{\phi} L_{\text{eff}}^{\lambda}$ and effective research input $L_{\text{eff}} = L_H + L_S$, where machine research labour scales as $L_S \propto A^{\eta}$ (through reinvestment of output into compute and through algorithmic efficiency), the closed regime gives $\dot A \propto A^{\phi + \lambda\eta}$:
$$m = \phi + \lambda\eta, \qquad r \equiv \frac{\lambda}{1-\phi}, \qquad r > 1 \iff \phi + \lambda > 1 \iff m\big|_{\eta = 1} > 1,$$
which identifies the Eth-Davidson returns parameter with the returns exponent at $\eta = 1$. Empirical anchors: for the aggregate economy $\beta = 1 - \phi \approx 3$ (Bloom et al. 2020), so with $\lambda = 1$ an explosion requires $\eta > 3$, i.e. machine research input growing faster than the cube of the technology level; for AI software R&D the estimates of $r$ straddle 1 (Eth and Davidson 2025; Epoch AI 2024), so $\Sigma_2$ cannot be settled from priors. Output is subject to a second constraint. With task-based CES production
$$Y = \Big(\int_0^1 Y_i^{(\sigma-1)/\sigma}\,di\Big)^{\sigma/(\sigma-1)}, \qquad \sigma < 1,$$
and automated task share $\beta(t) < 1$, long-run $g_Y$ is bounded by the growth of the non-automated essential tasks (Aghion, Jones and Jones 2019); hence $\Sigma_3$ requires $\beta(t) \to 1$ at a sufficient rate or $\sigma > 1$ (Nordhaus 2021). A TS-w regime can therefore coexist with a non-explosive economy, which is the operational content of Hutter's (2012) *inward* explosion.

### 5.4 Prediction horizon

For lead time $\tau$ and indicator set $\mathcal{I}$, the skill of a forecaster $F$ is $SS_F(\tau; t) = 1 - \mathrm{MSE}_F(\tau)/\mathrm{MSE}_{\text{ref}}(\tau)$ against a climatological or persistence reference, and the **prediction horizon** is $T_{\text{pred}}^{F}(t) = \sup\{\tau : SS_F(\tau; t) \ge s^{\ast}\}$ with $s^{\ast} = 0.10$. If forecast error grows as $e(\tau) = e_0 e^{\lambda_{\text{eff}}\tau}$ (Lorenz 1963), $T_{\text{pred}} = \lambda_{\text{eff}}^{-1}\ln(e_{\text{tol}}/e_0)$. If, as is natural in a regime driven by $K$, $\lambda_{\text{eff}} \propto g$, then
$$T_{\text{pred}} = \xi\,T_d, \qquad \xi \equiv \text{foresight depth (doublings of } K \text{ that can be forecast with skill)},$$
so that $\Sigma_4$ ($T^{H}_{\text{pred}} \le \tau_{\text{adapt}}$) is equivalent to $\mathrm{De} \ge \xi$: the horizon collapses when the number of doublings per adaptation time exceeds the number of doublings a human can see ahead. At $T_{\text{pred}} = 1$ yr and $T_d = 3.61$ months, $\xi = 3.3$. The equality is a consistency check, not a substitute for the direct measurement, because $\xi$ may itself fall with $K$.

### 5.5 Control time: the civilisational Deborah number

By analogy with rheology (Reiner 1964), $\mathrm{De} = \tau_{\text{adapt}}/T_d$ compares the relaxation time of the human-institutional component with the time scale of the forcing. For $\mathrm{De} \ll 1$ society re-equilibrates between doublings (fluid-like); for $\mathrm{De} \gg 1$ change outpaces every adaptive cycle (solid-like, brittle). $\tau_{\text{adapt}}$ is measured as the median lag between the public demonstration of a capability and its accommodation by the relevant institutions (workforce retraining, standards, regulation), historically years. Values of $\mathrm{De}$ for the current index doubling times are:

| $\tau_{\text{adapt}}$ | $T_d = 7.0$ mo | $T_d = 3.61$ mo | $T_d = 1.65$ mo | $T_d$ for $\mathrm{De} = 10$ |
| :--- | :--- | :--- | :--- | :--- |
| 1 yr | 1.7 | 3.3 | 7.3 | 1.2 mo |
| 2 yr | 3.4 | 6.7 | 14.6 | 2.4 mo |
| 5 yr | 8.6 | 16.6 | 36.4 | 6.0 mo |

*(Table 2; 1.65 months is METR's doubling time on the verifiable TH2 subset, CI 0.79-3.99.)* Parity is already exceeded on $K_h$ for every $\tau_{\text{adapt}} \ge 1$ yr; the strong threshold $\mathrm{De}^{\ast} = 10$ at $\tau_{\text{adapt}} = 2$ yr corresponds to $T_d \le 2.4$ months.

### 5.6 Takeoff duration

Under the returns equation,
$$T_{\text{takeoff}} = \frac{K_{\mathrm{ASI}}^{1-m} - K_{\mathrm{AGI}}^{1-m}}{c\,(1-m)} \quad (m \ne 1), \qquad \frac{T_{\text{takeoff}}}{T_d(K_{\mathrm{AGI}})} = \frac{1 - \rho^{\Delta}}{1 - \rho}, \quad \Delta = \log_2\frac{K_{\mathrm{ASI}}}{K_{\mathrm{AGI}}}.$$
With $T_d(K_{\mathrm{AGI}}) = 3.61$ months and $\tau_{\text{adapt}} = 2$ yr: for a gap of $\Delta = 10$ doublings, $T_{\text{takeoff}} = 3.0$ yr (moderate) at $m = 1$, 1.7 yr (fast) at $m = 1.2$, 1.0 yr (fast) at $m = 1.5$; for $\Delta = 20$, 6.0 yr (moderate), 2.2 yr (moderate), 1.0 yr (fast). The takeoff class is dominated by $m$ once $\Delta$ is large, because the hyperbolic series converges to $T_{d,0}/(1-\rho)$ regardless of $\Delta$ (Table 1).

### 5.7 Statistical test

1. **Estimator of $m$.** Regress $\ln \dot K$ on $\ln K$ over consecutive increments, $\ln \dot K_i = \ln c + m \ln K_i + \gamma^{\top} \ln X_i + \epsilon_i$, with the exogenous inputs $X$ as controls (R4); $\hat m$ is the coefficient of $\ln K$. At laboratory scale $X$ is held fixed by design (equal budget), and the controls vanish.
2. **Confidence interval.** Moving-block bootstrap (Künsch 1989) of the increment pairs, block length $\ge 3$, $n_{\text{boot}} \ge 1000$; $\Sigma_2$ uses the one-sided lower bound $\hat m^{-}_{0.95}$.
3. **Nonparametric cross-check.** Fit $\ln T_d(k) = a + k\ln\rho$ over successive doublings; report $\hat\rho$ and $1 - \log_2\hat\rho$.
4. **Nested model selection.** Fit, in log space, the exponential (2 parameters), logistic (3), hyperbolic (3) and regularised returns equation (4, Sec. 6.2); report BIC and $\Delta\mathrm{BIC}$ (Kass and Raftery 1995: $\ge 10$ very strong).
5. **Indistinguishability horizon.** By Monte Carlo on the hyperbolic model with log-normal measurement noise of coefficient of variation CV and four samples per doubling, the number of doublings after which the hyperbolic model beats the exponential one by $\Delta\mathrm{BIC} \ge 10$ with probability $\ge 0.8$ is 5, 6 and 7 for $m = 1.2$ at CV = 5 %, 10 %, 20 %, and 3, 4 and 5 for $m = 1.5$ (`indistinguishability_horizon_dBIC10`). The default $k_{\min} = 4$ is therefore sufficient only for strong explosions or low noise; the preregistration must state the CV of $\mathcal{P}_K$ and the resulting $k_{\min}$.
6. **Conjunction.** By Berger's (1982) Intersection-Union Test, requiring every component ($\Sigma_1$-$\Sigma_6$, and each index when several are preregistered) to pass at level $\alpha$ bounds the family-wise Type I error by $\alpha$ without multiplicity correction, at the cost of Type II inflation (joint power is the product of component powers, cf. v1.2 Sec. 3.2); sample sizes are powered so that the product is $\ge 0.80$.
7. **Two-sample reality.** When $K$ is a horizon or coverage index, its own estimation variance (human baselines, task sampling) propagates into $\hat m$; the hierarchical bootstrap of v1.2 Sec. 3.1 is applied inside each increment before step 2.

---

## 6. Physical formulation: classical and quantum computing

### 6.1 Bounds and headroom

Rates of operation, irreversible dissipation and memory obey (as in v1.2 Sec. 4.1)
$$R_{\text{op}} \le \frac{2E}{\pi\hbar}, \qquad R_{\text{irr}} \le \frac{P_{\text{diss}}}{k_B T \ln 2}, \qquad I_{\text{mem}} \le \frac{2\pi R E}{\hbar c \ln 2},$$
so a 1 kg, 1 litre system performs at most $5.4 \times 10^{50}$ ops/s on $\sim 10^{31}$ bits (Lloyd 2000). For a compute-type index, $K_c = A\,C_{\text{phys}}$ with $C_{\text{phys}} = P/\varepsilon_{\text{op}}$, hence
$$g_{K} = g_A + g_P + g_{1/\varepsilon}.$$
The efficiency term is bounded: an irreversible operation composed of $n_{\text{bit}}$ elementary erasures costs at least $n_{\text{bit}}\,k_B T\ln 2$, and the headroom in doublings is $H_{\varepsilon} = \log_2\big[\varepsilon_{\text{now}}/(n_{\text{bit}} k_B T \ln 2)\big]$: for an H100 FP16 operation ($7.1 \times 10^{-13}$ J, $2.4 \times 10^{8}\,k_BT\ln 2$ at 310 K) and $n_{\text{bit}} \in [10^{2}, 10^{4}]$, $H_\varepsilon = 21.2$ to $14.6$ doublings at 300 K; at Koomey's historical rate (doubling every 1.57 yr; Koomey et al. 2011) this headroom would be exhausted in 23-33 years, and reversible computing (Bennett 1973) escapes the Landauer floor only at the price of speed. The power term is bounded by energy capture: from the $\sim 4.7 \times 10^{10}$ W of global data centres in 2024 (IEA 2025) to the $1.7 \times 10^{17}$ W intercepted by Earth there are 21.8 doublings, and 52.8 to the solar luminosity $3.8 \times 10^{26}$ W. The algorithmic term $g_A$ has no known physical bound, but its *cumulative* value is bounded by the Kolmogorov complexity of the task distribution; whether that bound is near is an open question (Sec. 9).

### 6.2 Regularised returns equation

The physical envelope enters the dynamics through
$$\dot K = c\,K^{m}\Big(1 - \frac{K}{K_{\max}(t)}\Big)_{+}, \qquad K_{\max}(t) = \frac{A_{\max}\,P(t)}{\varepsilon_{\min}} \ \text{for } K = K_c,$$
which nests the exponential ($m = 1$, $K_{\max} \to \infty$), the logistic ($m = 1$), the hyperbolic ($K_{\max} \to \infty$) and the von Foerster case; it is the fourth model of the selection test (Sec. 5.7). $A_{\max}$ is unknown; $K_{\max}$ is treated as a free parameter bounded below by the physical compute headroom. The first-order expansion near $K \ll K_{\max}$ reproduces $\dot K = cK^m$; near $K_{\max}$ the local exponent $m(t) = 1 + \dot g/g^2$ falls below 1 and the regime ends.

### 6.3 Saturation time and regime duration

The unregularised trajectory reaches $K_{\max}$ at
$$t_{\text{sat}} = \frac{K_0^{1-m} - K_{\max}^{1-m}}{c\,(m-1)} < t_c \quad (m > 1), \qquad \Delta_{TS} = t_{\text{sat}} - t_{\text{on}}.$$
With $T_d(K_0) = 3.61$ months and an envelope 40 doublings above $K_0$ (roughly the sum of the efficiency and terrestrial energy headrooms), $\Delta_{TS} = 2.3$ yr at $m = 1.2$ ($t_c = 2.32$ yr), 1.6 yr at $m = 1.3$, 1.0 yr at $m = 1.5$, against 12.0 yr for an exponential crossing of the same 40 doublings (`hyperbolic_saturation_examples`). The physical content of "singularity" is therefore a **transient of order one to a few years** at these parameters, during which the trajectory crosses the whole terrestrial envelope; after $t_{\text{sat}}$ growth is limited to $g_P$.

### 6.4 Late-time bound

Once the resource base can only grow by expansion at speed $\le c$, accessible energy and matter grow at most as $t^{3}$, so $g_{\max}(t) = 3/t \to 0$ (Armstrong and Sandberg 2013): no exponential, let alone hyperbolic, growth can persist. The complete trajectory of any physical $\Sigma$ is thus *exponential (resource-rich)* $\to$ *hyperbolic transient (if $m > 1$)* $\to$ *envelope-limited ($g_P$)* $\to$ *polynomial*. TS-$\infty$ is the limit $K_{\max} \to \infty$ of the second segment.

### 6.5 Quantum substrate

If a fraction $f_q$ of the improvement cycle admits a quantum speed-up $s_q$, the cycle time obeys the generalised Amdahl law $T = T_c[(1 - f_q) + f_q/s_q]$ (v1.2 Sec. 4): quantum acceleration rescales $c$ (and, through energy, $K_{\max}$) but leaves $m$ unchanged unless $f_q$ itself grows with $K$. Known speed-ups are problem-specific (quadratic for unstructured search, Grover 1996; exponential for specific algebraic problems, Shor 1997) and several claimed exponential advantages for learning have been dequantised (Aaronson 2015; Tang 2019). Error correction and cryogenics enter the budget as in v1.2: $1457$ physical qubits per logical qubit at surface-code distance 27 (Fowler et al. 2012) and a Carnot factor $\approx 2 \times 10^{4}$ between 300 K and 15 mK.

---

## 7. Physical-chemical-biological extension: hybrid systems

### 7.1 Substrates and their growth laws

A composite $S = S_c \oplus S_q \oplus S_b$ adds to silicon (manufactured; frontier training compute historically growing 4-5x/yr, Sevilla et al. 2022) and error-corrected quantum hardware a **biological substrate** with two properties the others lack: *self-replication* and a *slow, wet design loop*. Living neural tissue can be grown and interfaced (organoid intelligence, Smirnova et al. 2023; closed-loop cultured networks, Kagan et al. 2022), DNA stores and processes information (Church, Gao and Kosuri 2012; Adleman 1994), and synthetic-biology design proceeds by design-build-test-learn (DBTL) cycles of weeks. Substrate capacity obeys
$$\dot C_k = r_k(K)\,C_k\Big(1 - \frac{C_k}{K_k(P)}\Big) + u_k(t), \qquad k \in \{c, q, b\},$$
with $u_k$ manufacturing input, $K_k(P)$ a carrying capacity set by energy and material flows (for tissue, diffusion-limited size of a few millimetres without vascularisation), and replication rates $r_b$ from hours (cells) to months (organoids). Replication is first order in $C_b$: it yields at most $m = 1$ and can never by itself produce $m > 1$.

### 7.2 Computational class

All three substrates are Turing-equivalent in computability; they differ in physical realisability, energy per operation, latency and growth law (v1.2 Sec. 7.2). The returns exponent $m$ is a property of the *information* loop, not of the computational class.

### 7.3 Coupled dynamical model

With $K = A(t)\sum_k w_k C_k(t)$ (weights $w_k$ from the equal-budget ablation of v1.2 Sec. 4.3) and the algorithmic loop $\dot A = c_A A^{\phi} K^{\lambda}$, the local exponent along the trajectory is $m_{\text{eff}}(t) = 1 + \dot g/g^2$ with $g = g_A + \sum_k \omega_k g_{C_k}$ ($\omega_k$ capacity shares). Two limits are instructive: when every $C_k$ sits at capacity, $m_{\text{eff}} = \phi + \lambda$ (pure software loop, the Eth-Davidson case); when self-replication dominates and $A$ is constant, $m_{\text{eff}} \to 1$ and then $< 1$ as $C_b \to K_b$. The biological substrate therefore adds a first-order hardware feedback loop, to the three loops of Davidson, Hadshar and MacAskill (2025), with lag $\tau_{\text{DBTL}}$ as its recalcitrance.

### 7.4 Energy budget

$$\sum_k P_k(t) \le P_{\text{avail}}(t), \qquad P_c = C_c\varepsilon_c + P_{\text{cool}}, \qquad P_q = n_{\text{phys}}\,p_{\text{qubit}} + P_{\text{cryo}}, \qquad P_b = N_{\text{cells}}\,p_{\text{cell}} + P_{\text{life}}.$$
Per-operation costs span $6 \times 10^{5}$ to $4 \times 10^{6}\,k_BT\ln 2$ per cortical synaptic event (Attwell and Laughlin 2001) against $2.4 \times 10^{8}$ per FP16 FLOP, while the human brain runs on $\sim 20$ W for $8.6 \times 10^{10}$ neurons ($\sim 2.3 \times 10^{-10}$ W per neuron); at laboratory scale the life-support and interface terms dominate $P_b$. Energy fixes $K_{\max}$ and $t_{\text{sat}}$, not $m$.

### 7.5 Generalised definition and hybrid takeoff advantage

The criteria $\Sigma_1$-$\Sigma_6$ apply to the composite with full-boundary accounting (Tier A for substrate claims). Adding a substrate is justified, in the dynamical sense, iff the equal-budget ablation shows a positive **hybrid takeoff advantage** on the exponent or on the rate constant:
$$\Delta^{(m)}_{\text{hyb}} = m(S_c \oplus S_q \oplus S_b) - \max\{m(S_c),\, m(S_c \oplus S_q),\, m(S_c \oplus S_b)\} > 0, \qquad \Delta^{(c)}_{\text{hyb}} > 0 \text{ likewise},$$
estimated with the same block-bootstrap intervals; $\Delta^{(c)}$ shortens $\Delta_{TS}$ and $T_{\text{takeoff}}$, $\Delta^{(m)}$ changes the regime.

### 7.6 What to expect from integration

Because replication is first order and the design loop is slow, the biological substrate is expected to raise $c$ and $K_{\max}$ (low energy per event, self-manufacture) rather than $m$; a "biological singularity" in the sense of AI-driven closed-loop biological design is a TS-w sub-regime whose recalcitrance is $\tau_{\text{DBTL}}$. The quantum substrate changes $c$ through Amdahl's law on the quantum-accelerable fraction. Only the information loop ($\phi + \lambda\eta$) can move $m$ across 1; hybrid hardware decides how long and how far a superexponential transient runs, not whether it exists.

---

## 8. Measurement protocol and engineering requirements

### 8.1 Preregistration

$\Theta_{TS}$ (Sec. 3), the identity of $\Sigma$, $\partial\Sigma$, $K$, $\mathcal{P}_K$, its measurement CV and the resulting $k_{\min}$, the exogenous-input set $X$ and the forecasting indicator set $\mathcal{I}$ are hash-locked before the window is read (cf. Charter rule K5 of `genAI_lab_brain`).

### 8.2 Index, boundary and metering

$K$ must be cardinal and stable across the window (no suite changes without a bridging study; the TH1 $\to$ TH2 transition is the cautionary case); $X$ is metered at $\partial\Sigma$ in Tier A (wall-plug) for substrate claims or Tier B (API proxy) for algorithmic claims (v1.2 Sec. 4.4).

### 8.3 Estimation pipeline

(1) Sample $K$ at $\ge 4$ points per doubling; (2) estimate $\hat m$ with controls and its block-bootstrap interval; (3) cross-check with $\hat\rho$; (4) run the nested BIC selection; (5) compute $t_c$, $t_{\text{sat}}$, $\Delta_{TS}$ and $K_{\max}$; (6) evaluate $\Sigma_1$, $\Sigma_3$-$\Sigma_5$ on their own data; (7) apply the IUT conjunction and report the regime label with the indistinguishability horizon. Every number is reproducible from `singularity_metrics` with pinned seeds (cf. K14).

### 8.4 Laboratory-scale protocol (micro-singularity test)

A bounded $\Sigma$ with a closed self-improvement loop (e.g. the lab-brain of Track A, or a Darwin-Gödel-type archive) is run under *equal budget per cycle* so that $X$ is constant and $\hat m$ is purely endogenous. Required arms: the self-modifying loop; a *no-feedback* null (same budget, improvements proposed but not fed back); a *random-modification* null. Verification is external and deterministic (K1-K2); the outcome is $\hat m$ with its interval and the BIC table. Consistent with K13, the laboratory never reports the label "singularity": it reports whether $\hat m^{-} > 1$ was or was not observed over $k \ge k_{\min}$ doublings of a preregistered $K$. Null expectation under the critiques of Sec. 1.4: $\hat m^{+} < 1$ after the first few cycles.

### 8.5 Global-scale protocol

Indices: $K_h$ from public time-horizon suites, $K_c$ from compute and algorithmic-efficiency databases, $K_Y$ from national accounts; $\lambda_H$ from the cost structure of frontier AI R&D (proprietary where unavailable, to be flagged); $T^{H}_{\text{pred}}$ from forecasting tournaments with a frozen-tool human panel, re-run at fixed intervals; $\tau_{\text{adapt}}$ from adoption and regulatory lag statistics. Windows are reported in doublings, not calendar years.

### 8.6 Illustrative status of the global system, December 2026

| Criterion | Evidence | Status |
| :--- | :--- | :--- |
| $\Sigma_1$ | Frontier AI R&D remains human-led ($\lambda_H \gg 0.10$); closed loops exist only at component scale (DGM, AlphaEvolve) | not met |
| $\Sigma_2$ | $K_h$ doubling time 7.0 $\to$ 3.61 months implies $m \approx 1.2$ (1.1-1.35) but inputs uncontrolled, suite changed, $k_{\min}$ not met on one index | suggestive, uncertified |
| $\Sigma_3$ | $g_Y \approx 3\%/\text{yr}$ | not met |
| $\Sigma_4$ | no frozen-tool panel measurement available | not measured |
| $\Sigma_5$ | $\mathrm{De} = 6.7$ at $\tau_{\text{adapt}} = 2$ yr (3.3 at 1 yr, 16.6 at 5 yr): above parity, below $\mathrm{De}^{\ast} = 10$ unless $\tau_{\text{adapt}}$ exceeds about 3 yr | leading indicator on |
| $\Sigma_6$ | all fits within envelope | admissible |

Regime label: **TS-0**, with $\Sigma_2$ and $\Sigma_5$ flagged for monitoring. Under the illustrative parameters of Sec. 6.3, a certified TS-w onset would imply a transient of 1-2.3 years before saturation, which fixes the required cadence of the protocol at monthly, not yearly, re-estimation.

---

## 9. Limits, open questions and falsification criteria

**Falsifiers.** F1: in a closed, equal-budget loop, $\hat m^{+}_{0.95} < 1$ sustained over $\ge k_{\min}$ doublings falsifies TS-w for that system (the prediction of Chollet 2017 and Walsh 2016). F2: $\Sigma_1 \wedge \Sigma_2$ certified while $g_Y$ stays below $\kappa\bar g_{\text{prev}}$ for $\ge 2$ doublings of $K$ falsifies the inference from intelligence explosion to economic singularity (Baumol bottleneck, Hutter's inward explosion). F3: a certified TS-w window followed by saturation with $\Delta_{TS} < \tau_{\text{adapt}}$ shows that the regime was a fast S-curve with no control consequences; the regime definition survives, the "event" reading does not. F4: a preregistered dated forecast whose $t_c$ passes without $\Sigma_2$ certification is falsified (as von Foerster's was).

**Open questions.** (i) *Goodhart drift*: benchmark indices saturate and are replaced; a bridging protocol between suites is required for $k_{\min}$ to be reached on one index. (ii) *Causal identification*: separating endogenous returns from input growth at global scale requires instruments or structural models; only the laboratory protocol identifies $m$ cleanly. (iii) *Circularity of $\Sigma_4$*: a horizon defined by human failure to predict must use a frozen-tool panel and preregistered indicators, otherwise the criterion is unfalsifiable. (iv) *Proportionality thesis*: $a = 1$ is an assumption; $m$ depends on $a - b$ and the sign of $b$ is unknown. (v) *Limits of self-improvement*: whether $g_A$ is bounded by the Kolmogorov complexity of the task distribution or by verification cost (Yampolskiy 2015), and whether empirical validation (Darwin Gödel Machine) escapes the proof barrier of the Gödel machine without introducing reward hacking. (vi) *Observability*: $\lambda_H$ at frontier laboratories is proprietary. (vii) *Construct validity of $K_h$*: beyond horizons of weeks the notion of a human-baselined task duration weakens. (viii) *Type I vs Type II*: near onset the two are statistically indistinguishable; the distinction is reported only ex post. (ix) *Consequential index*: $\Sigma_5$ depends on which $K$ is "consequential"; several indices may be preregistered, with IUT conjunction.

---

## References

Aaronson, S. (2015). Read the fine print. *Nature Physics* 11, 291-293.

Adleman, L. M. (1994). Molecular computation of solutions to combinatorial problems. *Science* 266(5187), 1021-1024.

Aghion, P., Jones, B. F., Jones, C. I. (2019). Artificial intelligence and economic growth. In *The Economics of Artificial Intelligence: An Agenda* (Agrawal, Gans, Goldfarb, eds.), University of Chicago Press, 237-282.

Armstrong, S., Sandberg, A. (2013). Eternity in six hours: Intergalactic spreading of intelligent life and sharpening the Fermi paradox. *Acta Astronautica* 89, 1-13.

Attwell, D., Laughlin, S. B. (2001). An energy budget for signaling in the grey matter of the brain. *Journal of Cerebral Blood Flow & Metabolism* 21(10), 1133-1145.

Bennett, C. H. (1973). Logical reversibility of computation. *IBM Journal of Research and Development* 17(6), 525-532.

Berger, R. L. (1982). Multiparameter hypothesis testing and acceptance sampling. *Technometrics* 24(4), 295-300.

Bloom, N., Jones, C. I., Van Reenen, J., Webb, M. (2020). Are ideas getting harder to find? *American Economic Review* 110(4), 1104-1144.

Bostrom, N. (2014). *Superintelligence: Paths, Dangers, Strategies*. Oxford University Press.

Chalmers, D. J. (2010). The singularity: A philosophical analysis. *Journal of Consciousness Studies* 17(9-10), 7-65.

Chollet, F. (2017). The impossibility of intelligence explosion. Essay, Medium.

Church, G. M., Gao, Y., Kosuri, S. (2012). Next-generation digital information storage in DNA. *Science* 337(6102), 1628.

Davidson, T. (2023). What a compute-centric framework says about takeoff speeds. Open Philanthropy.

Davidson, T., Hadshar, R., MacAskill, W. (2025). Three types of intelligence explosion; Once AI research is automated, will AI progress accelerate? Forethought Research.

Davidson, T., Houlden, T. (2025). How quick and big would a software intelligence explosion be? Forethought Research.

De Biase, R. (2026). Defining AGI and ASI (v1.2): Operational criteria, two-sample certification, and physico-biological substrate bounds. Rigene Project, `defining_agi_asi`.

Eden, A. H., Moor, J. H., Søraker, J. H., Steinhart, E., eds. (2012). *Singularity Hypotheses: A Scientific and Philosophical Assessment*. Springer.

Epoch AI (2024). Do the returns to software R&D point towards a singularity? Epoch AI.

Epoch AI (2024b). Can AI scaling continue through 2030? Epoch AI.

Erdil, E., Besiroglu, T. (2023). Explosive growth from AI automation: A review of the arguments. arXiv:2309.11690.

Eth, D., Davidson, T. (2025). Will AI R&D automation cause a software intelligence explosion? Forethought Research.

Fowler, A. G., Mariantoni, M., Martinis, J. M., Cleland, A. N. (2012). Surface codes: Towards practical large-scale quantum computation. *Physical Review A* 86, 032324.

Good, I. J. (1965). Speculations concerning the first ultraintelligent machine. *Advances in Computers* 6, 31-88.

Grover, L. K. (1996). A fast quantum mechanical algorithm for database search. *Proc. 28th ACM STOC*, 212-219.

Hanson, R. (2000). Long-term growth as a sequence of exponential modes. Working paper, George Mason University.

Hanson, R., Yudkowsky, E. (2013). *The Hanson-Yudkowsky AI-Foom Debate*. MIRI.

Ho, A., Besiroglu, T., Erdil, E., et al. (2024). Algorithmic progress in language models. arXiv:2403.05812.

Hutter, M. (2012). Can intelligence explode? *Journal of Consciousness Studies* 19(1-2), 143-166.

IEA (2025). *Energy and AI*. International Energy Agency.

Johansen, A., Sornette, D. (2001). Finite-time singularity in the dynamics of the world population, economic and financial indices. *Physica A* 294(3-4), 465-502.

Jones, C. I. (1995). R&D-based models of economic growth. *Journal of Political Economy* 103(4), 759-784.

Kagan, B. J., et al. (2022). In vitro neurons learn and exhibit sentience when embodied in a simulated game-world. *Neuron* 110(23), 3952-3969.

Kass, R. E., Raftery, A. E. (1995). Bayes factors. *Journal of the American Statistical Association* 90(430), 773-795.

Koomey, J., Berard, S., Sanchez, M., Wong, H. (2011). Implications of historical trends in the electrical efficiency of computing. *IEEE Annals of the History of Computing* 33(3), 46-54.

Korinek, A., Suh, D. (2024). Scenarios for the transition to AGI. NBER Working Paper 32255.

Kremer, M. (1993). Population growth and technological change: One million B.C. to 1990. *Quarterly Journal of Economics* 108(3), 681-716.

Künsch, H. R. (1989). The jackknife and the bootstrap for general stationary observations. *Annals of Statistics* 17(3), 1217-1241.

Kurzweil, R. (2005). *The Singularity Is Near*. Viking.

Kwa, T., et al. (2025). Measuring AI ability to complete long tasks. arXiv:2503.14499. METR (2026). Time Horizon 1.1 (January) and Q4-2026 capability update (November).

Lloyd, S. (2000). Ultimate physical limits to computation. *Nature* 406, 1047-1054.

Lorenz, E. N. (1963). Deterministic nonperiodic flow. *Journal of the Atmospheric Sciences* 20(2), 130-141.

Modis, T. (2002). Forecasting the growth of complexity and change. *Technological Forecasting and Social Change* 69(4), 377-404. Modis, T. (2006). The singularity myth. *Technological Forecasting and Social Change* 73(2).

Nordhaus, W. D. (2021). Are we approaching an economic singularity? Information technology and the future of economic growth. *American Economic Journal: Macroeconomics* 13(1), 299-332.

Novikov, A., et al. (2025). AlphaEvolve: A coding agent for scientific and algorithmic discovery. Google DeepMind technical report.

Reiner, M. (1964). The Deborah number. *Physics Today* 17(1), 62.

Roodman, D. (2020). On the probability distribution of long-term changes in the growth rate of the global economy: An outside view. Open Philanthropy.

Sandberg, A. (2010). An overview of models of technological singularity. *Roadmaps to AGI and the Future of AGI Workshop*, AGI-10, Lugano.

Schmidhuber, J. (2007). Gödel machines: Fully self-referential optimal universal self-improvers. In *Artificial General Intelligence* (Goertzel, Pennachin, eds.), Springer, 199-226.

Sevilla, J., Heim, L., Ho, A., Besiroglu, T., Hobbhahn, M., Villalobos, P. (2022). Compute trends across three eras of machine learning. *Proc. IJCNN 2022*; arXiv:2202.05924.

Shor, P. W. (1997). Polynomial-time algorithms for prime factorization and discrete logarithms on a quantum computer. *SIAM Journal on Computing* 26(5), 1484-1509.

Smirnova, L., et al. (2023). Organoid intelligence (OI): the new frontier in biocomputing and intelligence-in-a-dish. *Frontiers in Science* 1, 1017235.

Solomonoff, R. J. (1985). The time scale of artificial intelligence: Reflections on social effects. *Human Systems Management* 5, 149-153.

Tang, E. (2019). A quantum-inspired classical algorithm for recommendation systems. *Proc. 51st ACM STOC*, 217-228.

Thompson, N. C., Greenewald, K., Lee, K., Manso, L. F. (2020). The computational limits of deep learning. arXiv:2007.05558.

Trammell, P., Korinek, A. (2023). Economic growth under transformative AI. NBER Working Paper 31815.

Ulam, S. (1958). Tribute to John von Neumann. *Bulletin of the American Mathematical Society* 64(3), 1-49.

Vinge, V. (1993). The coming technological singularity: How to survive in the post-human era. *VISION-21 Symposium*, NASA Lewis Research Center.

von Foerster, H., Mora, P. M., Amiot, L. W. (1960). Doomsday: Friday, 13 November, A.D. 2026. *Science* 132(3436), 1291-1295.

Walsh, T. (2016). The singularity may never be near. arXiv:1602.06462; *AI Magazine* 38(3), 2017.

Yampolskiy, R. V. (2015). From seed AI to technological singularity via recursively self-improving software. arXiv:1502.06512.

Yudkowsky, E. (2013). Intelligence explosion microeconomics. MIRI Technical Report 2013-1.

Zhang, J., Hu, S., Lu, C., Lange, R., Clune, J. (2025). Darwin Gödel Machine: Open-ended evolution of self-improving agents. arXiv:2505.22954; *ICLR 2026*.
