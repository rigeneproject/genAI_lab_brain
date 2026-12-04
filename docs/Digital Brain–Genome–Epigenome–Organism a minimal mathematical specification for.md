# Digital Brain–Genome–Epigenome–Organism: a minimal mathematical specification for the genAI Lab-brain

Dec 4, 2026 · @Roberto De Biase

## Changes in version 0.2

Version 0.2 adds the cellular level and corrects the defects of 0.1 found in review. The additions come from three external analyses supplied by the founder and from a note of his; the corrections come from a critical review by the author. This English text is a translation of the Italian version 0.2.

| Area | Version 0.1 | Version 0.2 | Where |
| --- | --- | --- | --- |
| Cellular level | Genome and epigenome as global variables | The same g in every unit, one state e\_i per unit, expression g ⊙ e\_i | Biological reference; model; correspondence |
| Epigenome | One clock | Developmental marks, stable, separated from activity-dependent marks, reversible | Biological reference; model |
| Body and environment | One term from the body; environment with no equation | Two channels, one addressed and one broadcast; an equation for the environment; ten equations | Model |
| Calculation on the genome | Wrong lower bound: log₂ N bits per synapse; ratio 6 × 10⁵ | Counting bound on graphs; ratio about 4.5 × 10⁵ | Biological reference |
| Ingredients | Eight, "each with its null probe", though the eighth had none; a confused row on cost | Nine: eight with a null probe, one adopted as a rule; the row on the budget rewritten | Ingredients |
| Correspondence | The symbol A\_t used for two quantities; 17 rows | Ambiguity removed; 18 rows, renumbered | Correspondence |
| Candidates | The trial route assigned to the mechanism; the hypothesis of CG3 resting on an unknown steady value; the origin of R unstated | Mechanism by experiment and values by trial; hypothesis of CG3 on cumulative yield; R fixed from recorded replays | Candidates |
| Upgrade | Four rules | Five: the rule of the binding constraint added | Update and upgrade |
| Diagram | The arrow to selection left the environment | Lifetime leaves the body | Model |
| Scope and sources | No declared question; every figure from memory | Declared question; five figures checked; four sources added | Purpose; references |

**Examined and not adopted.**

- **Free energy as the objective.** The system would score itself with a quantity it computes itself, against the fixed external criterion (K12). Surprise remains a signal for deciding when to test, as in specification v0.3.
- **Genome as a matrix as large as the weights.** It contradicts the calculation of the biological section.
- **Two-factor plasticity.** Without the verified outcome as third factor, weights learn internal correlations.
- **A population of cloned instances.** It stays among the non-goals.
- **An RNA and protein layer.** Recorded among the reasoned exclusions of the model.

## Purpose, status and limits of what is claimed

This document defines a minimal reference model of the brain–genome–epigenome–organism system and maps it onto the quantities of the laboratory-brain. Nothing it proposes has been run: it is a text of orientation, not of results.

**The question the model answers.** Which couplings and which time scales of the biological system does a laboratory need in order to regulate and improve itself under an external criterion? The fidelity of the model is judged against this question only. It is not a model of the whole organism: another question would call for another model.

It has three purposes:

1. To describe the biological structures and their couplings precisely, stating for each claim the kind of evidence it rests on.
2. To write the minimal mathematical model that reproduces them in structure and functioning, and to state which ingredients are held to be necessary, each with the null probe it must pass.
3. To say what of that model is already in the laboratory, what is missing, and by which route of change it could enter.

**Texts it extends, without changing them.** *The Laboratory-Brain* supplies the model and its notation. *Evolutionary Extensions* supplies the three routes of change and the levels. *Reference Sheets* 9, 11 and 13 fix the use of the analogies. Specification v0.3 and the *founding specification* fix the rules of a real laboratory.

**What is not claimed.**

- No biological or cognitive equivalence. *Brain*, *genome*, *epigenome* and *body* are analogies that name engineering functions.
- No change to the texts in force: charter R1–R28, core rules K1–K14, specification v0.3. Biological terms appear here only beside the measured quantity; code and metrics keep the laboratory names.
- *Minimal* is a hypothesis to be tested by ablation, not a theorem.
- Nothing about AGI or ASI: the capability yardstick stays in its own document.

**Kinds of evidence.** Every claim carries one of these tags.

| Tag | Kind | What it can support |
| --- | --- | --- |
| LIT | Published biological or mathematical literature | Reasons for a design choice. No prediction about the laboratory |
| LAW | Law of the model: it follows from stated assumptions | Conditions and thresholds. Its parameters are not measured |
| RUN | Run of the closed model, M0–M7, as reported in the laboratory's texts | How the architecture behaves under assumptions. Comparisons count, levels do not |
| DEC | Design decision already in a text in force | Nothing about performance |
| PRO | Proposal of this document, never run | Nothing, until it is run with predictions written beforehand |

Five biological figures were checked on 4 December 2026 against the pages linked in the references. The other figures and attributions are from the author's memory, and must be checked against the originals before any normative use.

**How this text is revised.** A new version is issued when a hypothesis, a source or a result changes. Each version lists its changes at the top and stays comparable with the one before.

## Biological reference: five levels, four clocks

Genome, epigenome, cells, brain and organism are levels of one coupled system: none works without the others. They differ in what they keep and in how fast they change. Everything in this section is of kind LIT, except the final calculation.

| Level | Physical support | What it keeps | Clock | Function |
| --- | --- | --- | --- | --- |
| Genome | DNA sequence: 3.055 × 10⁹ bases per copy, about 20,000 protein-coding genes, 1–2 % coding sequence | Rules of construction and regulation, the same in almost every cell | Generations, about 10⁹ s | Hereditary memory; source of every RNA and protein |
| Epigenome | DNA methylation, histone modifications, chromatin accessibility and folding, non-coding RNA | Which part of the genome is readable in each cell | Developmental marks: stable for life. Activity-dependent marks: hours to weeks, 10⁴–10⁶ s | Cell identity; slow, reversible memory of experience |
| Cell | Neurons and glia in the brain, and every other cell of the body. Each holds a copy of the genome and an epigenome of its own. In the human brain, chromatin accessibility separates 107 cell types | Its own state of expression | Minutes to days | The level at which genome and epigenome act. It depends on oxygen, nutrients and hormones supplied by the organism |
| Brain | About 8.6 × 10¹⁰ neurons and as many non-neuronal cells; of the order of 10¹⁴ synapses in the neocortex alone; a recurrent, hierarchical, neuromodulated network | Synaptic weights and the structure of connections | Activity: 10⁻³–1 s. Synapses: minutes to days | Inference, control and learning in a closed loop |
| Organism | Receptors and effectors; metabolic, circulatory, endocrine and immune systems | Physiological variables within vital limits | Seconds to days | Energy, observations, actions and the signal of need |

**The chain of levels.** Environment ↔ senses ↔ nervous system ↔ organs and apparatuses ↔ cells ↔ gene regulation. Each level exchanges both ways with its neighbours. Genome and epigenome are not components beside the brain: they sit inside every cell, of the brain and of the body.

**The couplings.** Every arrow of the model in the next section corresponds to a row.

| # | From → to | Mechanism | Source |
| --- | --- | --- | --- |
| 1 | Genome → brain and body | Development: differentiation, cell types, axon guidance. The genome encodes rules, not the wiring diagram | Zador 2019 |
| 2 | Epigenome → expression | The same genome gives different cell types according to its marks | Waddington 1942; Allis and Jenuwein 2016; Li et al. 2023 |
| 3 | Neural activity → gene expression | Immediate early genes (c-Fos, Arc) and the CREB pathway, within minutes or hours | Flavell and Greenberg 2008 |
| 4 | Gene expression → synapses | The late phase of long-term potentiation requires transcription and protein synthesis | Kandel 2001 |
| 5 | Experience → epigenome | Activity-dependent methylation. In mouse neurons, activation changes more than 1 % of the sites measured: evidence of a mechanism, not an explanation of memory | Miller and Sweatt 2007; Guo et al. 2011 |
| 6 | Body → epigenome | Hormones and metabolic signals reach the nucleus and change the marks | Weaver et al. 2004; McEwen 2007 |
| 7 | Senses → structure of the brain | Critical periods: sensory deprivation alters cortical organisation | Hubel and Wiesel 1970 |
| 8 | Brain → body | Motor, autonomic and endocrine control; anticipatory regulation | Sterling 2012 |
| 9 | Body → brain | Interoception; the brain uses about 20 % of resting energy with about 2 % of body mass | Craig 2002; Raichle and Gusnard 2002 |
| 10 | Environment → genome | Selection of variants across generations. The organism does not choose the criterion | Price 1970 |

**Two channels between body and cells.** The nervous channel is fast and addressed: it reaches specific cells in milliseconds. The hormonal, metabolic and immune channel is slow and broadcast: the same signal reaches all cells, in seconds or hours. The model keeps them apart.

**The genome cannot hold the wiring diagram (LAW).** One copy of the genome carries at most 2 bits per base. An arbitrary diagram of Nₛ connections among N neurons needs at least the logarithm of the number of possible diagrams.

```latex
I_g \le 2 \times 3.055\times10^{9} \approx 6.1\times10^{9}\ \text{bit}, \qquad I_w \ge \log_2 \binom{N^2}{N_s} \approx N_s \log_2 \frac{e\,N^2}{N_s} \approx 10^{14} \times 27.6 \approx 2.8\times10^{15}\ \text{bit}
```

With N = 8.6 × 10¹⁰ and Nₛ = 10¹⁴ the ratio is about 4.5 × 10⁵. The calculation counts only which connections exist, not their strength, so it is conservative. The conclusion holds for any number of synapses above about 1.3 × 10⁸. The genome can fix only the regular part of the diagram; the rest comes from the rules of development and from experience.

**Four consequences for a digital reproduction.**

1. The genome is reproduced as a compressed generator, not as a table of weights.
2. State is kept on several time scales, with a fast, reversible layer that protects the slow one.
3. The state of regulation is kept per unit: the same code everywhere, a different expression in each unit.
4. The loop is closed through a body, with one addressed and one broadcast channel: the body supplies energy, observations and need.

**What remains uncertain in biology.** The causal role of single marks in memory is still under study. Epigenetic inheritance across generations in mammals is contested. The model therefore uses only the existence of the couplings, not their molecular mechanisms.

## The computing analogy: what holds and where it breaks

The right analogy is not "genome = software, brain = hardware". It is a system that compiles itself: the code generates the machine, and the machine regulates which part of the code is read.

| Structure | Computing counterpart | Machine-learning counterpart | Where the analogy breaks |
| --- | --- | --- | --- |
| Genome, conserved part | Read-only firmware and build specification | Architecture, learning rule, criterion | No central processor executes it: every cell has a copy |
| Genome, variable part | Generative source under version control | Structural hyperparameters in indirect encoding | As a rule it changes only across generations, not within a life |
| Developmental map | Compiler and bootloader | Weight-generating network (hypernetwork) | Compilation does not end: it continues for life |
| Epigenome | Persistent runtime configuration, one per process | Slow meta-parameters: module selection, learning steps, protection of weights. Close analogy: low-rank adapters on a frozen base (Hu et al. 2021) | It is also written by the body, not only by the program |
| Cell | Process: an instance that loads the same code with a configuration of its own | Unit with shared parameters and a state of its own | A cell builds and maintains itself |
| Brain | Reconfigurable hardware in which program and memory coincide with structure | Weights and activations | No clock, no separation of code and data |
| Organism | Power supply, inputs and outputs, telemetry; one addressed bus and one broadcast bus | Environment, compute budget, cost | In biology it also fixes need; see the section on correspondence |
| Selection | Acceptance test that the code cannot rewrite | Outer loop: evolution or meta-learning | It acts on populations, not on an individual |

**Where the operating system is.** No biological structure corresponds to a separate operating system. Its functions, which are allocating resources, deciding what runs and protecting state, are spread across epigenome, neuromodulation and homeostasis. The counterpart is the layer of regulation, not the genome.

**Three breaks that matter for the design.**

1. **The units.** In the brain the units are simple, and what is learned lives in an enormous number of connections. In the laboratory the units are complete, frozen models, and the connections are a handful (*Reference Sheets*, sheet 9). Here "plasticity" means routing only.
2. **The copy.** In biology every cell has the whole genome and expresses part of it. This part of the analogy holds: one rule module, and for each seat the text that governs its function.
3. **The barrier.** In biology what is learned in life is not written into the germ line. In a digital system it can be. That is exactly why an admission test fixed before the change is needed.

## Minimal reference model

The model has six state variables, four clocks and ten equations: it is the smallest form that holds the cellular level and all the couplings of the previous table. It is of kind LAW: it follows from the stated assumptions, and no parameter is measured.

&#91;embedded content: reference model · 6 states, 4 clocks, 13 couplings\]

No slow layer writes itself: the epigenome of each cell receives from activity and from the body, the genome only from selection.

**Notation.** Lower-case letters belong to this reference model only. They do not enter the code, where the laboratory names hold.

| Symbol | Meaning | Space | Clock |
| --- | --- | --- | --- |
| i, j | Indices of the units, that is of the cells, from 1 to n | — | — |
| g | Genome: a string of L loci, with a conserved and a variable part; the same in every unit | {0,1}^L | τ\_g |
| e\_i | Epigenetic state of unit i: how readable each locus is | \[0,1\]^L | τ\_e |
| g ⊙ e\_i | Expression of unit i: what the genome holds and the epigenome makes readable | \[0,1\]^L | τ\_e |
| w | Synaptic weights | ℝ^{n×n}, with n² ≫ L | τ\_w |
| v | Neural activity; v̄ is its slow average | ℝ^n | τ\_v |
| p | Physiological state of the body; p\* is the set point, 𝒱 the viable region | ℝ^{n\_p} | Between τ\_v and τ\_e |
| h | Broadcast signal from the body, the same for all units | ℝ^{n\_h}, with n\_h small | As p |
| ζ | State of the environment | Declared case by case | Its own |
| o, a, ã | Observation; commanded action; executed action | — | τ\_v |
| m | Scalar modulatory signal | ℝ | τ\_v |
| χ | Local trace of the joint activity of two units | ℝ^{n×n} | Between τ\_v and τ\_w |
| θ | Parameters of rules (3), (8) and (9), generated by g | — | τ\_g |
| ψ | Selection criterion | — | Exogenous, fixed |

The state e\_i of the model is the activity-dependent part of the epigenome. Developmental marks are the initial value of e\_i, fixed by D(g) and treated as stable.

**Equations.**

```latex
\begin{aligned}
(1)\quad & (w_0,\ e_{1,0},\dots,e_{n,0},\ p_0,\ \theta) = D(g), \qquad L \ll n^2 \\
(2)\quad & o = S(p,\ \zeta) + \varepsilon_o \\
(3)\quad & \tau_v\,\dot v_i = -v_i + \varphi\Big(\textstyle\sum_j w_{ij}\,v_j + (B\,o)_i\ ;\ g \odot e_i\Big) \\
(4)\quad & a = M(v), \qquad \tilde a = \mathrm{Act}(p,\ a) \\
(5)\quad & \dot p = F(p,\ \tilde a,\ \zeta) - c(v,\ w) \\
(6)\quad & \dot\zeta = \mathrm{Env}(\zeta,\ \tilde a) + \xi \\
(7)\quad & m = -\tfrac{d}{dt}\,\delta(p), \qquad \delta(p) = \lVert p - p^{*} \rVert_Q^{2}, \qquad h = H(p) \\
(8)\quad & \tau_w\,\dot w_{ij} = \eta(g \odot e_i)\,m\,\chi_{ij} - \kappa_h\,(\bar v_i - \rho^{*})\,w_{ij}, \qquad \tau_\chi\,\dot\chi_{ij} = -\chi_{ij} + v_i v_j \\
(9)\quad & \tau_e\,\dot e_i = -e_i + \sigma\big(R(g)\,e_i + C_v\,\bar v_i + C_h\,h\big) \\
(10)\quad & T_{\mathcal V} = \inf\{t : p(t) \notin \mathcal V\}, \qquad g' = \mathrm{Sel}_\psi\big(g,\ \mathrm{Mut}_\mu(g)\big)
\end{aligned}
```

| Eq. | Name | What it says | Coupling |
| --- | --- | --- | --- |
| 1 | Development | The genome generates the initial state of every unit, the body and the parameters of the rules. It does not list the weights | 1 |
| 2 | Senses | The observation depends on the environment and on the body itself | 7, 9 |
| 3 | Activity | Fast dynamics. The expression g ⊙ e\_i sets the gain and response of unit i | 2 |
| 4 | Action | The executed action may differ from the commanded one | 8 |
| 5 | Body | The physiological state changes with action and environment, and pays the cost c of activity and upkeep | 9 |
| 6 | Environment | The environment changes under the executed actions and a disturbance ξ | — |
| 7 | Need and broadcast signal | The modulator m is the reduction of the distance from the set point (Keramati and Gutkin 2014). The signal h summarises the state of the body and is the same for all units | 6, 9 |
| 8 | Plasticity | A three-factor rule: local trace, modulator, a step set by expression. The second term is homeostatic (Turrigiano 2008) | 4 |
| 9 | Regulation | In each unit a regulatory network integrates its own state, the unit's average activity and the broadcast signal | 3, 5, 6 |
| 10 | Selection | Lifetime counts; the criterion ψ is outside the organism | 10 |

**Separation of scales (LAW).**

```latex
\tau_v \ll \tau_w \ll \tau_e \ll \tau_g, \qquad r_1 = \tau_v/\tau_w, \quad r_2 = \tau_w/\tau_e
```

If the fast subsystem (3) has an equilibrium v\*(w, e, o) that is uniformly asymptotically stable, then for r₁ → 0 the slow variables follow the averaged equations with v\* in place of v (Tikhonov 1952; Fenichel 1979). The same holds between w and e for r₂ → 0. Two practical rules follow:

- Each level is designed and tested with the faster level at steady state.
- When the ratio is not small, the slow level chases the noise of the fast one.

**Discrete form,** with t the cycle and k the generation:

```latex
\begin{aligned}
v_t &= \Phi_v\big(w_t,\ \{g_k \odot e_{i,t}\}_i,\ o_t\big) \\
w_{ij,t+1} &= w_{ij,t} + \alpha\,\big[\eta(g_k \odot e_{i,t})\,m_t\,\chi_{ij,t} - \kappa_h\,(\bar v_{i,t} - \rho^{*})\,w_{ij,t}\big] \\
e_{i,t+1} &= (1-\beta)\,e_{i,t} + \beta\,\sigma\big(R(g_k)\,e_{i,t} + C_v\,\bar v_{i,t} + C_h\,h_t\big) \\
g_{k+1} &= \mathrm{Sel}_\psi\big(g_k,\ \mathrm{Mut}_\mu(g_k)\big)
\end{aligned}
```

In the stochastic form the condition of separation is on the steps: β/α → 0 (Borkar 1997). The state e\_i stays in \[0,1\]^L without projection, because each step is a weighted average of two points of that set.

**What the model leaves out, by choice.** Spikes, dendritic compartments, specific molecules, geometry, glia as a separate class, and the RNA → protein layer between regulation and synapses. The last adds a delay: it is reopened only if a delay proves decisive in a run. The criterion is that of the review in *The Laboratory-Brain*: no mechanism is added unless it predicts a quantity that a simpler form does not.

## Nine ingredients held to be necessary: eight with a null probe, one as a rule

An ingredient is held to be necessary if its null version produces a measurable loss, at equal cost, in at least one declared scenario. The list is a hypothesis (PRO): an ingredient that fails its probe leaves the model. The ninth is not tested: it is a core rule, adopted by decision.

| # | Ingredient | Basis | What its removal predicts | Null version |
| --- | --- | --- | --- | --- |
| 1 | Generative encoding: L ≪ n² | LIT: Zador 2019; Stanley et al. 2009. LAW: calculation of the biological section | With many units, free weights need more verified outcomes to reach the same result | Generator with the descriptors of the units permuted |
| 2 | Separation of scales: r₁, r₂ ≪ 1 | LAW: Tikhonov 1952; Borkar 1997. DEC: three clocks in specification v0.3 | The slow layer chases noise; oscillation or drift | All clocks equal |
| 3 | Expression per unit: the same g, one state e\_i per unit | LIT: coupling 2; Li et al. 2023. DEC: each seat receives the text of its function | With one global state the units cannot specialise | States e\_i permuted across units |
| 4 | Two-way coupling between activity and regulation | LIT: couplings 3 and 5 | Fixed parameters lose when the regime of tasks changes | Regulation fed with outcomes permuted in time |
| 5 | Local three-factor plasticity, with an error that does not come from the system | LIT: Frémaux and Gerstner 2016. RUN: without verified outcomes the estimates do not move (M3, M6) | Weights learn internal correlations and not what is verified | The same weights permuted; the same weights fixed |
| 6 | Homeostasis: bounds and a pull toward a regime | LIT: Turrigiano 2008. RUN: regulation toward set-points saturated at its bounds (M0) | Saturation, or a function switched off | Regulation with neither bounds nor pull |
| 7 | A closed loop with body and environment, with verifiable outcomes and two channels | LIT: couplings 6–9. RUN: the apparatus in closed form (M5) | No new empirical fact enters the system | A fixed sequence of observations at equal budget |
| 8 | A finite budget, with every cost counted | LIT: coupling 9. DEC: the laboratory's budget law | With no limit, "ask everyone and verify everything" dominates, and regulation has nothing to decide | A budget that never binds: adaptive and fixed arms agree within noise |
| 9 | A criterion outside the loop | LIT: coupling 10. DEC: K12, R13 | The system finds the cheapest way to improve: to redefine improvement | None: a core rule |

**Two properties to guarantee in any realisation (LAW).**

1. **Stability of regulation.** In the linear case, a controller of gain K on a system of sensitivity S converges if and only if the spectral radius of 1 − KS is below 1. With a non-zero R(g) the condition is checked on the whole matrix, not parameter by parameter.
2. **Error threshold.** For a rule string of length L, with rate of change ε per locus and selective advantage σ, ε L < ln σ must hold (Eigen 1971). Above the threshold, changes erase what was learned faster than selection restores it.

**What the list does not say.** The nine ingredients are held to be necessary, not sufficient. Nobody has shown that their integration produces human-level cognition. The pieces exist separately in the literature: indirect encoding, weight-generating networks, learned plasticity rules, Boolean regulatory networks, homeostatic reinforcement.

## Correspondence with the laboratory-brain: what exists, what is missing

Of the eighteen elements of the reference model, eleven already have a quantity in the laboratory, six have one in part and one is missing. The symbols on the right are those of *The Laboratory-Brain* and of *Evolutionary Extensions*; the name in the code is in brackets.

| # | Reference model | Quantity of the laboratory | State | Note |
| --- | --- | --- | --- | --- |
| 1 | g, conserved part | Fixed row: utility with κ and λ, statistical rule, verifier, budget | Present | DEC: locked by hash; only the founder changes it |
| 2 | g, variable part | Protocol G\_k (`flags`) | Present | RUN: four flags in the model |
| 3 | D, development | Expression map σ(G, E) → Θ\_op | In part | A fixed table: it generates no structure and does not compress |
| 4 | e\_i, one state per unit | Regulated parameters E\_t (`review_rate`, `extra_consults`), with shares per function; each seat receives the text of its function | Present | Pilot P1: all 24 instructions carried the rule text of their function |
| 5 | g ⊙ e\_i, mask | Declared bounds for every parameter; projection Π | Present | DEC: a value outside the bounds is refused |
| 6 | R(g)·e\_i, interaction among parameters | — | Absent | Each parameter is regulated alone |
| 7 | C\_v·v̄\_i, activity → e | Gradient on the utility: the advantage of the cycle, U\_t − Ū, times the score z\_t of the choices made | Present | RUN: correct in sign, slow. The review rate goes from 0.50 to 0.13 in 600 cycles |
| 8 | C\_h·h, body → e, broadcast | Price of cost λ\_t: one scalar common to all decisions | In part | Already a broadcast signal, but it enters decisions and not the regulation of E |
| 9 | w | Request table A\_t and familiarity F\_t (`table`, `familiarity`) | Present | RUN: no measurable effect in two formulations |
| 10 | η, regulated step | Step 1/(graded answers); fixed forgetting at 2 % | In part | The step does not depend on E |
| 11 | Homeostatic term | Floor of 0.02 on the request table | In part | A bound, not a pull toward a regime |
| 12 | v | The work of the cycle: requests, answers, integration (operator 𝓢) | Present | — |
| 13 | m | Verified outcome: U\_t − Ū | Present | External by rule: see the first break |
| 14 | p and 𝒱 | Remaining budget, telemetry, state of the apparatus s\_t, accounts b\_t | In part | The budget is a hard constraint; telemetry is only specified |
| 15 | o, a, ã, ζ | Readings and checks of class A–D; actions of class 0–3; the loop Act, Env, Obs | Present | RUN: in the model only (M5, M6). No device |
| 16 | Consolidation | Record store R\_t and recorded replay | Present | RUN: the largest effect measured, +12.7 points of solved tasks |
| 17 | Sel\_ψ and Mut | Filter of the evolutionary model; the experiment route; Λ = (Γ, T) | Present | RUN: Λ has never been changed by the laboratory |
| 18 | Population | Challenger against incumbent | In part | One line of descent per laboratory |

**Three deliberate breaks of the analogy (DEC).**

1. **Need does not set the criterion.** In equation (7) the modulator arises from the body. In the laboratory the modulator is the externally verified outcome, and the utility is fixed by the founder (K12). The state of the body supplies constraints and prices, never the criterion. Biology agrees on the point that matters: the organism does not choose ψ either.
2. **The units do not learn.** Equation (8) applies to who is asked, not to what a seat knows. What a seat knows changes only through tools, examples and instructions: the first extension. Adapting the weights of a local model would change a member: that is a change of the core, not an update.
3. **No reproduction.** Selection is a paired comparison of challenger and incumbent on the same tasks, not differential survival in a population.

**What the runs already say about the correspondences (RUN).**

- The fast, reversible layer is needed: regulation toward fixed set-points cost 20 % of yield per cost; regulation on the gradient of the utility does not saturate, but it is slow.
- Routing weights have not yet decided anything that the declared discipline did not already decide.
- Consolidated memory and verification before delivery carry almost all of the gain.
- An estimate that receives no verified outcomes does not move.

The gaps worth filling are therefore those where a decision can change: rows 3, 6, 8 and 10.

## Update and upgrade: eight biological mechanisms, three routes of the laboratory

An update leaves protocol and core unchanged and is undone at the price of an item or a trial. An upgrade changes the protocol and passes only by the experiment route. The two terms are names (PRO) for the levels already defined in *Evolutionary Extensions* (DEC).

| Term | What changes | Levels | Route | How it is undone |
| --- | --- | --- | --- | --- |
| Update | Estimates Θ, tables A and F, values of E within bounds, content of memory | 0–3 | Update rule; item; trial | The earlier value is restored by rule; the item leaves the index |
| Upgrade | Elements of the protocol G; proposal policy Γ | 4–5 | Experiment | The element is removed if its gain does not replicate |
| Change of the core | Utility, statistical rule, verifier, budget | Fixed row | The founder, between epochs | A new epoch |

**From the biological mechanism to the operation.**

| Biological mechanism | What it does | Operation in the laboratory | Level | Route |
| --- | --- | --- | --- | --- |
| Synaptic plasticity | Changes weights from outcomes | Update of A, F and Θ from verified outcomes | 1 | Update rule |
| Epigenetic regulation | Changes expression without touching the code; reversible | A new value of a parameter of E | 2 | Trial |
| Consolidation | Makes stable what was learned | A record, a tool or an example enters the index | 3 | Item |
| Point mutation | Changes one locus | One flag or one element at a time | 4 | Experiment |
| Duplication and divergence (Ohno 1970) | Copies a gene: the copy diverges, the original keeps the function | Fork of a seat or a mechanism: the incumbent stays in force, the modified copy is the challenger | 4 | Paired experiment |
| Recombination | Combines variants already selected | Two admitted elements put together: the interaction is tested, not assumed additive | 4 | Factorial experiment |
| Genetic assimilation (Waddington 1953; Hinton and Nowlan 1987) | What is stably learned becomes innate | Recurring verified content distilled into a package or a seat: the third extension | 3 → 4 | Item for the package; experiment for the mechanism |
| Horizontal transfer | Acquires a gene from another line | An element imported from a parallel laboratory | 4 | Experiment here: admission elsewhere does not count |

**Five rules that follow.**

1. **The cheapest level that is enough (DEC).** Regulation responds before structure because it has the faster clock. An upgrade is tested only when its expected gain exceeds the cost of the test, in the symbols of *Evolutionary Extensions*:

   ```latex
   p_{+}\,\pi\,g\,f\,L \;>\; x\,a\,n
   ```
2. **One element at a time, below the error threshold (DEC: K6; LAW for the threshold).** Until ε, σ and L are measured, only one change of protocol is open at a time.
3. **An upgrade does not erase the incumbent (DEC).** It is the digital form of duplication. Specification v0.3 adds an anchor audit against the initial protocol every five promoted releases.
4. **What was assimilated is measured again (DEC).** At every epoch the mechanism is measured again on fresh tasks, with all the content it has accumulated, against its null version.
5. **The binding constraint first (PRO).** Brain and body evolve together. An element of the protocol that needs a verification channel, a budget or fresh tasks that do not exist is not tested. Before every upgrade the laboratory states which resource limits it today.

**When to assimilate (PRO).** An experiment asks for at least 200 fresh tasks, and no single record is worth that. Assimilation therefore concerns classes of content, that is a mechanism, never a single item. In the inequality, g is the gain per task of having that content by rule instead of by retrieval, and f the share of tasks it applies to.

**Version and reversal.**

- **Identifier (PRO).** In the field `lab.genome_id` of schema v0.3, the first digit changes with the core and the second with every admitted element; the third is not used. Updates do not change the identifier: the state of E, A, F and Θ is logged at every cycle with its hash.
- **Reversal (DEC).** A value is restored when its interval falls below zero. An element is removed when its gain does not replicate. A second reversal of an admitted element halts the loop.
- **Replay (DEC).** Every cycle logs its seed and state, so any protocol can be rerun on the same draws. Replay ranks candidates; it admits nothing.

## Four candidate mechanisms, each with a hypothesis, arms and a null probe

The four gaps of the correspondence become four candidate mechanisms (PRO), to be tested first in the closed model and only afterwards on real models. None has been run. The order is by rising cost.

| Label | Gap | Mechanism | Hypothesis | Arms beside the best earlier one | Null probe | Route |
| --- | --- | --- | --- | --- | --- | --- |
| CG1 Regulated step | Row 10 | The step and the forgetting of A and Θ become a parameter of E, moved by the measured volatility of verified outcomes | After a regime shift, net yield per cost returns to its earlier level in fewer cycles than with the best fixed step | Fixed forgetting at 2 %; best fixed step on a grid; regulated step | A regime that never changes: regulated and fixed agree within noise. Volatility signal permuted in time | Experiment for the mechanism; trial for the values |
| CG2 Body to regulation | Row 8 | Remaining budget and the price λ enter the regulation of E as a broadcast signal, the same for all functions | At equal budget: consults fall when the remaining budget falls, fewer wrong answers are delivered near the limit, and recovery after an interruption is faster | Version 7; version 7 with the broadcast signal | Signal permuted in time. A budget that never binds: no difference | Experiment for the mechanism; trial for the values |
| CG3 Coupled regulation | Row 6 | The parameters of E move together, with a matrix R estimated from recorded replays and fixed before the run | Cumulative net yield per cost over 600 cycles exceeds that of the independent gradient | Independent gradient; gradient with R | R permuted. With R equal to the identity the arm reproduces the incumbent value for value | Experiment for the mechanism and for R; trial for the values |
| CG4 Generative encoding | Row 3 | The initial values of the request table are generated by a short rule on the descriptors of the seats | With many seats, or seats without a declared discipline, the generated table reaches the same share of solved tasks with fewer verified outcomes | Free table; generated table; oracle with the true competence | Descriptors permuted across seats. With six declared seats no difference is expected | Experiment for the generator |

**Constraints on the candidates.**

- CG2 may not take the verification rate below the floor φ\_min of sheet 11, nor switch off the function that proposes changes.
- CG3 is run only after checking in closed form that the spectral radius of 1 − KS stays below 1 with the chosen R.
- CG4 makes sense only where the table decides something that the declared discipline does not already decide: seats with hidden labels, or seats generated from memory.

**Measures.** The figure of merit is the one in force: (ΣY − κ ΣX) / Σc, with every cost counted, including that of the mechanism. Secondary measures: cycles to recover after a regime shift; wrong answers delivered; for CG4, the length in bits of the generator against that of the table.

**Protocol (DEC).** The simulation protocol of *The Laboratory-Brain* holds, without exception:

1. Expectations, with numbers, are in the header of the script before the first execution.
2. Every earlier arm is reproduced value for value.
3. All arms see the same tasks and the same draws; contrasts are paired.
4. Every adaptive mechanism is compared with its best fixed version and with its null version.
5. A question that arises from a result has a separate script, marked post-hoc.

**What counts as an outcome.** A candidate goes on to a test on real models if the paired contrast excludes zero, if it beats the best fixed version and if the null probe behaves as predicted. In the closed model nothing is admitted: a run ranks candidates and no more. Run numbers are assigned by the maintainer; M9–M11 are already taken by the extensions.

**What the simulation cannot say.** It shows whether a mechanism admits what is good, rejects what is not and pays for itself, under assumed parameters. It does not show whether a mechanism improves a laboratory of real models.

## Limits, risks and non-goals

The main risk is that the biological vocabulary is read as a result: no line of this document is a measurement on the laboratory.

| Risk | Why it is real | Protection |
| --- | --- | --- |
| A metaphor taken for a mechanism | RUN: in two alternative formulations the indices did not change when the declared cause was removed | Every biological term appears only beside the measured quantity; every indicator has a null probe |
| Complexity without gain | RUN: the simple rule "verify every answer" scores 0.310 against 0.317 for the best adaptive arm | Every candidate is compared with its best fixed version |
| A slow layer that chases noise | LAW: separation of scales | Declared ratio of the steps; each level waits for the one below |
| Regulation that switches off a function | Pilot P1: a parameter switched off the seat that proposes changes | The two protections of sheet 11 |
| The criterion rewritten from inside | LAW: it is the cheapest way to improve | K12; the fixed row is off the ladder of levels |
| Too few fresh tasks | DEC: 496 held-out tasks pay for two experiments, or one admission with its replication | The closed model spends no fresh tasks; only one mechanism is taken to real models |
| Unverified biological figures | Five are checked; the others are from the author's memory | First step of the work plan |

**Non-goals.**

- It does not simulate a real brain or a real genome.
- It does not propose units that learn: the models stay frozen.
- It does not introduce a population of laboratories.
- It neither measures nor claims consciousness, integrated information or general intelligence.
- It adds no physical device.

## Work plan

The plan has six steps, each with a gate; the first costs no compute and is the check of the remaining sources.

1. **Check of the remaining sources.** Five figures are already checked. The other figures of the biological table and the attributions of the ten rows of couplings remain. Gate: every entry confirmed or corrected in the text.
2. **Adoption or rejection.** The founder decides whether this text enters the references of the laboratory. Gate: a line in the ledger.
3. **CG1 and CG2 in the closed model.** Expectations written before the run. Gate: a paired contrast that excludes zero, the best fixed version beaten, the null probe as predicted.
4. **CG3 in the closed model.** Only after the stability check in closed form. Same gate.
5. **CG4.** Only when seats without a declared discipline exist. Same gate.
6. **Real models.** With 496 held-out tasks only one mechanism can be admitted and replicated: the one with the largest contrast in the closed model is taken. Going further needs a generator of tasks with a deterministic verifier.

**What is asked of the founder.**

- [ ] To adopt or not this document as a reference of orientation.
- [ ] To accept or not the names *update* and *upgrade* in the glossary.
- [ ] To accept or not the convention on the version identifier.
- [ ] To choose which of the two versions, [Italian](https://claude.ai/artifact/6V6ALJV7W5ALqnR2Lx2kaR) or English, is the reference text.

## References

**Texts of the laboratory,** in the folder `docs/AGI ASI/genAI_lab_brain/docs`, read on 4 December 2026.

- *The Laboratory-Brain: A Physical, Chemical, Biological, Economic and Computational Formulation*, 3 December 2026.
- *Evolutionary Extensions of the Laboratory-Brain: Engineering Specification*, 3 December 2026.
- *The Agentic Digital Laboratory: Scientific, Technical and Engineering Reference Sheets*, sheets 9, 11 and 13.
- *Building an autonomous GenAI lab — Specification v0.3 (Complete)*, 2 December 2026.
- *Founding specification for a multi-agent generative AI laboratory*, 2 December 2026.

**Literature.** Entries with a link were checked on 4 December 2026 against the linked page, for the figures used in this text: neurons, length of the genome, share of energy, synapses of the neocortex, cell types. The share of methylation sites modified comes from a news report of the study by Guo et al. The other entries are cited from memory and are to be verified at the first step of the plan.

- Allis C.D., Jenuwein T. (2016). The molecular hallmarks of epigenetic control. *Nature Reviews Genetics* 17.
- Azevedo F.A.C. et al. (2009). [Equal numbers of neuronal and nonneuronal cells make the human brain an isometrically scaled-up primate brain](https://pubmed.ncbi.nlm.nih.gov/19226510/). *Journal of Comparative Neurology* 513.
- Borkar V.S. (1997). Stochastic approximation with two time scales. *Systems & Control Letters* 29.
- Craig A.D. (2002). How do you feel? Interoception: the sense of the physiological condition of the body. *Nature Reviews Neuroscience* 3.
- Eigen M. (1971). Selforganization of matter and the evolution of biological macromolecules. *Naturwissenschaften* 58.
- Fenichel N. (1979). Geometric singular perturbation theory for ordinary differential equations. *Journal of Differential Equations* 31.
- Flavell S.W., Greenberg M.E. (2008). Signaling mechanisms linking neuronal activity to gene expression and plasticity of the nervous system. *Annual Review of Neuroscience* 31.
- Frémaux N., Gerstner W. (2016). Neuromodulated spike-timing-dependent plasticity, and theory of three-factor learning rules. *Frontiers in Neural Circuits* 9.
- Guo J.U. et al. (2011). [Neuronal activity modifies the DNA methylation landscape in the adult brain](https://pmc.ncbi.nlm.nih.gov/articles/PMC3183401). *Nature Neuroscience* 14. News report: [The Transmitter](https://thetransmitter.org/spectrum/brain-activity-triggers-widespread-epigenetic-changes).
- Hinton G.E., Nowlan S.J. (1987). How learning can guide evolution. *Complex Systems* 1.
- Hu E.J. et al. (2021). LoRA: Low-rank adaptation of large language models. arXiv:2106.09685.
- Hubel D.H., Wiesel T.N. (1970). The period of susceptibility to the physiological effects of unilateral eye closure in kittens. *Journal of Physiology* 206.
- Kandel E.R. (2001). The molecular biology of memory storage: a dialogue between genes and synapses. *Science* 294.
- Keramati M., Gutkin B. (2014). Homeostatic reinforcement learning for integrating reward collection and physiological stability. *eLife* 3.
- Li Y.E. et al. (2023). [A comparative atlas of single-cell chromatin accessibility in the human brain](https://pmc.ncbi.nlm.nih.gov/articles/PMC10852054). *Science* 382.
- McEwen B.S. (2007). Physiology and neurobiology of stress and adaptation: central role of the brain. *Physiological Reviews* 87.
- Miller C.A., Sweatt J.D. (2007). Covalent modification of DNA regulates memory formation. *Neuron* 53.
- Nurk S. et al. (2022). [The complete sequence of a human genome](https://pmc.ncbi.nlm.nih.gov/articles/PMC9186530/). *Science* 376.
- Ohno S. (1970). *Evolution by Gene Duplication*. Springer.
- Pakkenberg B. et al. (2003). [Aging and the human neocortex](https://pubmed.ncbi.nlm.nih.gov/12543266/). *Experimental Gerontology* 38.
- Price G.R. (1970). Selection and covariance. *Nature* 227.
- Raichle M.E., Gusnard D.A. (2002). [Appraising the brain's energy budget](https://pmc.ncbi.nlm.nih.gov/articles/PMC124895). *PNAS* 99.
- Stanley K.O., D'Ambrosio D.B., Gauci J. (2009). A hypercube-based encoding for evolving large-scale neural networks. *Artificial Life* 15.
- Sterling P. (2012). Allostasis: a model of predictive regulation. *Physiology & Behavior* 106.
- Tikhonov A.N. (1952). Systems of differential equations containing small parameters in the derivatives. *Matematicheskii Sbornik* 31.
- Turrigiano G.G. (2008). The self-tuning neuron: synaptic scaling of excitatory synapses. *Cell* 135.
- Waddington C.H. (1942). The epigenotype. *Endeavour* 1.
- Waddington C.H. (1953). Genetic assimilation of an acquired character. *Evolution* 7.
- Weaver I.C.G. et al. (2004). Epigenetic programming by maternal behavior. *Nature Neuroscience* 7.
- Zador A.M. (2019). A critique of pure learning and what artificial neural networks can learn from animal brains. *Nature Communications* 10.
