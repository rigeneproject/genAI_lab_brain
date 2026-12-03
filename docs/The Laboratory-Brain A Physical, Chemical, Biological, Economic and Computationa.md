# The Laboratory-Brain: A Physical, Chemical, Biological, Economic and Computational Formulation

Dec 3, 2026 · @Roberto De Biase

## Abstract and scope

The laboratory-brain is formalised as a controlled stochastic system whose state holds its members, its routing tables, its record store, its rule set and its own rules of change; seven versions of that system were written as code and run against each other on the same synthetic tasks (runs M0 to M7). The best version so far, version 6 with a learned value of a record, has a net yield per cost of 0.317 over 600 cycles against 0.010 for the first full laboratory and 0.310 for the simple rule of verifying every answer.

The document has three purposes:

1. To give one consistent mathematical formulation of the specification: a multidisciplinary laboratory of multi-LLM agents that works in a continuous loop, improves itself recursively, is read as a brain whose sectors are groups of agents, is governed by a rule module analogous to a genome and an epigenome, and evolves toward higher capability.
2. To state how the formulation is simulated by the agent that builds the laboratory (Claude Code, Codex or another coding agent), without real members and without spending on model calls, and which checks make a simulation trustworthy.
3. To report what the simulations found, including what failed, and what remains assumed.

What is claimed is limited. Every parameter of the simulations is an assumption of the builder, not a measurement on real models. The results describe how the architecture behaves under those assumptions; they are not evidence about a laboratory of real LLMs, and they admit nothing under the repository's charter (rules R2 and R13). The words *brain*, *genome*, *epigenome*, *metabolism* and *organism* are used as analogies that name engineering functions; no biological or cognitive equivalence is asserted. The target of AGI or ASI is treated as a direction along measurable criteria (section on AGI/ASI), not as a property any run has shown.

The code, outputs and checksums of every run are in the repository `GenAI Lab_Fable`, under `artifacts/M0` to `artifacts/M7`, with one ledger line per run.

## System overview, state space and notation

The laboratory-brain is one discrete-time controlled Markov process with two clocks: a fast clock t counts work cycles (one task each), a slow clock k counts generations of the rules. Its state at cycle t is

```latex
X_t = \big(\,\mathcal{M},\; H_t,\; A_t,\; F_t,\; R_t,\; G_k,\; E_t,\; \Theta_t,\; \Lambda_k\,\big)
```

| Symbol | Layer | Meaning | Engineering name in the code |
| --- | --- | --- | --- |
| 𝓜 = {1, …, n} | informatics | members: LLM instances, each with a declared discipline and a function | `members` |
| H\_t | informatics | who can actually solve which discipline in the current task (hidden competence) | `hold` |
| A\_t ∈ \[0,1\]^{d×n} | brain | request table: for discipline k, how readily member i is asked | `table` |
| F\_t ∈ ℝ\_{≥0}^{n×n} | brain | familiarity: how often j has integrated i's work | `familiarity` |
| R\_t | memory | record store: verified solutions of past task sets, with their state (intact or decayed) | `records` |
| G\_k ∈ {0,1}^g | genome | variant flags: the structure of the protocol (extra step, targeted review, owner first, …) | `flags` |
| E\_t ∈ ℝ^e | epigenome | regulated parameters: review rate, extra consults, step size | `review_rate`, `extra_consults` |
| Θ\_t | self-model | the laboratory's estimates of itself: trust in records, accuracy of live answers, value of a record, reliability of reviews | `trust`, `live`, `by_size`, `author`, `flag_if_*` |
| Λ\_k | evolution | the rule that changes G and E: trial order, evidence kept, admission test | `search`, `gate` |

One cycle is the composition of five operators, applied to a task x\_t drawn from the environment:

```latex
X_{t+1} = \Phi_{\Lambda}\big(\,\mathcal{L}_{\Theta}\big(\,\mathcal{D}_{\Theta}\big(\,\mathcal{S}_{A,F,R}(X_t, x_t, \xi_t)\big)\big)\big)
```

- 𝓢 — **solve**: take parts from records, ask members, integrate, assemble an answer (informatics layer).
- 𝓓 — **decide**: buy readings, then deliver, verify or withhold (economic layer).
- 𝓛 — **learn**: update A, F, E and Θ from what was verified (biological and economic layers).
- Φ — **evolve**: every few cycles, try one change of G against recorded replays and admit it or not (evolutionary model).
- ξ\_t — all randomness of the cycle, recorded as one seed, so that the cycle can be replayed exactly.

&#91;embedded content: the cycle of versions 5 to 7 · fast loop above, slow loop below\]

The fast loop runs every cycle; the slow loop reads the replay log every few cycles and changes the genome only when a single flag beats the protocol in force on recorded replays.

The score of everything is one utility per cycle, fixed from outside and never changed by the laboratory (the criterion Ψ):

```latex
U_t = Y_t - \kappa\, X_t - \lambda_t\, c_t
```

with Y\_t = 1 if a delivered answer is right, X\_t = 1 if a delivered answer is wrong, c\_t the cost in member answers, κ the price of an error and λ\_t the running price of cost (economic layer). The reported figure of merit is the net yield per cost, (Σ Y − κ Σ X) / Σ c, with every cost counted: live work, reviews, verifications and the replays of the search.

## Physical layer: resources, budget and time

The physical layer is a conservation law: every unit of work is paid for out of a budget, and nothing the laboratory does is free, including its own self-improvement. In the simulations the search for better rules cost 2.05 times the live work in M0 and 0.21 times in M2 to M7; that ratio is the first physical quantity to watch.

**Resources.** Let c\_t be the cost of cycle t in member answers (one call of one model = 1 unit; a review 0.5; reuse of a record 0.5; a verification 1). On real hardware c\_t maps to tokens, seconds and joules through measured coefficients:

```latex
\text{tokens}_t = \tau\, c_t, \qquad \text{seconds}_t = s\, c_t, \qquad \text{energy}_t = \int_{\text{cycle}} p(u)\, du \approx \epsilon\, c_t
```

with τ, s and ε read from the notebook's own telemetry (the metabolic apparatus). None of the three is assumed in the simulations: cost stays in model units.

**Budget per task.** A task requiring m disciplines receives B(m) = b · m units (b = 4 in the runs). The cycle stops asking when the next answer would exceed B(m); verification is paid outside it. Budget conservation over a horizon T:

```latex
\sum_{t\le T} \big(c^{\text{live}}_t + c^{\text{review}}_t + c^{\text{verify}}_t + c^{\text{search}}_t\big) \;\le\; C_T
```

**Dissipation.** Two things decay without work: records (each verified record becomes unusable with probability δ = 0.02 per cycle, unseen until a use exposes it) and familiarity between members (factor 1 − 0.05 per cycle). Both are first-order decay, x\_{t+1} = (1 − δ) x\_t, so a store that is not refreshed loses half its content in ln 2 / δ ≈ 35 cycles.

**Time.** The fast clock is the work cycle; "sixty minutes" in the runs means sixty cycles, one task each. The slow clock is the search: one trial of a rule change every 10 cycles at first, the wait doubling after each rejected trial up to 160 cycles. A laboratory on real models would set both clocks from measured latency.

**What is not modelled.** Thermodynamic bounds such as Landauer's (k\_B T ln 2 per erased bit) are many orders of magnitude below the cost of a model call and constrain nothing here; they appear in one of the alternative formulations reviewed and were left out deliberately.

## Chemical layer: a reaction network of work products

The chemical layer counts the laboratory's work products as species in a reaction network, so that throughput, accumulation and loss can be written as rate equations. It adds no new mechanism to the code; it is the bookkeeping that makes the other layers' flows explicit.

**Species.** For a laboratory with d disciplines: P\_k, an answer for discipline k awaiting integration; Q, an assembled answer; V, a verified right answer; W, a delivered wrong answer; S\_K, an intact record of the task set K; D\_K, a decayed record.

**Reactions per cycle** (rates are expected counts per cycle; stoichiometry in brackets):

| Reaction | Meaning | Rate law in the simulations |
| --- | --- | --- |
| ∅ → P\_k | a member answers for discipline k | asks per cycle, set by the request table A and the budget |
| P\_k + Q′ → Q | integration of a part into the answer | probability γ\_{ij} = γ₀ + γ₁ f\_{ij} / (f\_{ij} + f½), capped at 0.95 |
| Q → V + S\_K | verified right answer becomes a record | q · (deliver or verify) |
| Q → W | wrong answer delivered | (1 − q) · deliver |
| Q → ∅ | withheld | chosen by the decision rule |
| S\_K → D\_K | decay of a record | δ · \[S\] with δ = 0.02 |
| S\_K + task(K′) → parts | catalysis: a record supplies parts to an overlapping task | fidelity φ per part (0.8 base; 0.5 and 0.95 in scenarios) |
| D\_K + use → ∅ | a use exposes and removes a decayed record | on a failed use |

**Stationary store.** With r the rate at which new records are made and δ their decay, the expected number of intact records obeys d\[S\]/dt = r − δ\[S\], so \[S\]\* = r / δ. In the long runs about 15 records were held on average and 0.31 decayed per cycle, which matches δ\[S\] = 0.02 × 15 ≈ 0.30.

**Records as catalysts.** A record does not get used up when it supplies parts; it lowers the cost of a later task (from about 2 units per live part to 0.25 per transferred part) and, with fidelity φ > the live accuracy, raises its success. That catalytic gain is the largest single effect measured in the runs: +12.7 points of solved tasks in M1, and it turns negative when φ = 0.5 (−9.4 points), which is why the laboratory later had to learn how far to trust its records (version 3) and what a record is worth (version 7).

**Reaction-diffusion fields** over a semantic space, Hill kinetics and Turing patterns appear in one of the alternative formulations; they were not adopted, because no quantity of the laboratory was found that they would predict and a simpler count does not (review section).

## Informatics layer: members, the cycle and memory

The informatics layer is the cycle that turns a task into an answer: take parts from memory, ask members, integrate their answers, review, assemble. Members are modelled by what they can and cannot do, not by how they do it, so that a run needs no model calls.

**Members and competence.** n = 6 members and d = 6 disciplines. Member i declares discipline i and also holds an undeclared second discipline (i + 1) mod 6. For each task the hidden competence is drawn:

```latex
H_t[k][i] \sim \text{Bernoulli}\big(\,e_t \cdot \pi_{ki}\big), \qquad \pi_{ki} = \begin{cases} 0.80 & k = i \\ 0.55 & k = i+1 \bmod 6 \\ 0.20 & \text{otherwise} \end{cases}
```

with e\_t ∈ {1.0, 0.85, 0.70} the ease of the task (weights 0.4, 0.4, 0.2). A member who holds k answers right with probability 0.9; one who does not answers wrong with probability 0.5 and otherwise gives no answer. Answers of different members share a common-mode error with correlation ρ = 0.4, so that adding members gives diminishing returns, n\_eff = n / (1 + (n − 1)ρ).

**Tasks.** A task requires 1, 2 or 4 disciplines (mix 0.3 / 0.4 / 0.3 in the first regime, 0.1 / 0.4 / 0.5 in the second). Every 30 cycles the regime shifts: the groups of disciplines that tend to appear together change, so that what was learned partly stops applying.

**The cycle** 𝓢, for each required discipline k not covered by a record:

1. Choose whom to ask: the declared owner first (flag), then by the request table, softmax with temperature 0.10 over A\[k\]\[·\] (plus, from version 3, a bonus for members with few graded answers).
2. Ask; pay 1 unit; record the answer.
3. Integrate: the lead member takes the part with probability γ\_{ij}, which grows with familiarity f\_{ij}.
4. Review (up to version 5): drawn at the regulated rate; a reviewer who holds k detects a wrong part with probability 0.85 and flags a right one with probability 0.03 (0.15 and 0.12 for a reviewer who does not); a flagged part is discarded and the next member is asked.
5. Assemble the answer; it is right only if every part is right.

**Request table and familiarity** (version 2 on). The entry A\[k\]\[i\] moves toward 1 when member i's answer for k was verified right and toward 0 otherwise; from version 3 it moves only on solved tasks, with step 1 / (number of graded answers), floor 0.02. Familiarity decays by 5 % per cycle and grows by 1 each time j integrates i's part.

**Record store and transfer** (version 2 on). A verified right answer is stored under its task set K. A task with the same set reuses it at cost 0.5; a task that overlaps another record can take its parts at 0.25 each, each right with fidelity φ. Records decay unseen (physical layer).

**Recorded replay.** Every live cycle logs its task, its hidden competence, its random seed and a copy of the state before it. Any protocol can then be replayed on exactly the same draws, which is what the evolutionary layer uses to compare a change with the protocol in force at no risk to live work. In every run all logged cycles were replayed once with the protocol that produced them and none differed (9,600 to 12,000 cycles per run).

## Economic layer: one utility, three prices and the value of information

The economic layer decides; every choice in the cycle is the one with the highest expected utility U = Y − κX − λc. Its history in the runs is the clearest lesson of the project: the laboratory improved only when the price of an error was made explicit (version 3) and when the value of what verification teaches was counted (versions 5 and 7).

**The price of cost λ (Dinkelbach).** Maximising yield per cost, E\[ΣY\] / E\[Σc\], is a fractional programme. It is turned into a sequence of ordinary ones by setting λ to the running yield per cost:

```latex
\lambda_{t+1} = \frac{\bar Y_t - \kappa \bar X_t}{\bar c_t}, \qquad \max\; \mathbb{E}[\,Y - \kappa X - \lambda c\,] = 0 \iff \lambda = \lambda^{*}
```

Raising the mean of U at the current λ raises the ratio. Running means use rate 0.05; λ is held at 0 or above.

**The price of an error κ.** Until version 2 a wrong answer was worth the same as no answer (κ = 0). The stored result of M1 then showed a perverse optimum: with weak records the laboratory solved fewer tasks (41.6 % against 51.0 %) and still scored higher per cost, because wrong answers were free. From version 3 κ = 1 (one solved task), with κ = 3 as a scenario. Up to version 3 every arm, baselines included, delivered a wrong answer in 22 to 55 % of the cycles over 60 cycles; no earlier score had shown it.

**Deliver, verify or withhold** (version 5). For an assembled answer believed right with probability q, with V the value of the record a verified right answer leaves and c\_v the cost of a verification:

```latex
W(q) = \max\Big\{\; \underbrace{q(1+V) - \kappa(1-q)}_{\text{deliver}},\;\; \underbrace{q(1+V) - \lambda c_v}_{\text{verify}},\;\; \underbrace{0}_{\text{withhold}} \;\Big\}
```

Verify beats deliver when κ(1 − q) > λc\_v. Withholding alone, without verification (version 4, threshold q > κ / (1 + κ)), lost 0.14 to 0.17 of net yield per cost over 600 cycles: a withheld right answer leaves no record, and the decision weighed only the answer in hand.

**The value of an observation** (version 6). A reading m with outcome y is worth its expected effect on W minus its price; looking h readings ahead:

```latex
V_h(b) = \max\Big\{\, W(b),\; \max_m \big(\mathbb{E}_{y\mid b,m}\,[\,V_{h-1}(b \oplus (m,y))\,] - \lambda\, c_m\big) \Big\}, \qquad V_0 = W
```

where b ⊕ (m, y) is Bayes' rule applied to the belief b. In the closed-form apparatus (M5) h = 1 is not enough: on the ambiguous reading pattern no single measurement pays and two together are worth +0.27.

**The value of a record** (version 7). V is learned from use. Each use of a record is credited with what it saved against live work, and the credit is divided by the records lost:

```latex
\text{credit} \mathrel{+}= \begin{cases} (Y - \hat q_m) + \lambda\,(m\,\hat c_{\text{live}} - c) & \text{exact reuse} \\ \tfrac{j}{m}\,(Y - \hat q_m) & \text{transfer of } j \text{ parts} \end{cases} \qquad \hat V = \frac{0.5 + \text{credit}}{1 + \text{lost}}
```

both sums discounted by 2 % per cycle. By the renewal-reward theorem this estimates the value of a record over its life, but only if every loss is counted; decayed records are counted only when a use exposes them, so the estimate settled at 4.5 to 6.6 solved tasks per record while the credit per real loss was about 2.3.

## Biological layer: genome, epigenome and expression

The biological layer separates what the laboratory is (its genome, changed rarely and only by the evolutionary model) from how strongly each part is expressed (its epigenome, changed every cycle by regulation). The separation is the engineering point: a fast, reversible layer absorbs noise so that the slow, structural layer changes only on evidence.

**Genome G.** A finite string over two alphabets:

- *Invariants*, never mutated by the laboratory: the criterion Ψ (the utility U with its prices κ and the rule for λ), the admission test of the evolutionary model, the budget law, the rule that only a verified outcome teaches. In the repository these are the charter's rules (R1 to R28) and are changed only by the maintainer.
- *Variant flags* g ∈ {0,1}^4, the loci the evolutionary model may flip: `extra_step` (one more consult before assembly), `targeted_review` (review only doubtful parts), `centred_credit` (credit relative to a baseline), `nominal_routing` (ask the declared owner first).

**Epigenome E.** Continuous parameters that set how the genome is expressed: the review rate r ∈ \[0.05, 0.95\], the number of extra consults u ∈ \[0, 5\], the search step size s ∈ \[0.5, 2\]. Version 1 regulated them toward set-points of three indicators (escaped errors 0.10, incomplete answers 0.10, share of budget 0.70):

```latex
E_{t+1} = \Pi_{[E_{\min},E_{\max}]}\big(E_t + K\,(I^{*} - I_t)\big)
```

Both parameters saturated at their upper bounds and the yield per cost fell by 20 %: the set-points were wrong for the task mix. Version 2 replaced them with a score-function gradient on the utility itself (a three-factor rule: a regulated parameter moves by the product of its own random deviation, the advantage of the cycle and a gain):

```latex
E_{t+1} = \Pi\big(E_t + g\,A_t\,z_t\big), \qquad A_t = U_t - \bar U_{m_t}, \qquad z_t = \textstyle\sum (x_o - \pi_o)
```

where z\_t is the score of the random choices the parameter controlled in that cycle and Ū\_{m} the running mean utility for tasks of size m. It no longer saturates, but it is slow: the review rate moved from 0.50 to 0.46 in 60 cycles and to 0.13 in 600.

**Expression map.** The pair (G, E) is turned into the operating parameters of the cycle by a fixed map, the analogue of transcription and translation:

```latex
\Theta_{\text{op}} = \sigma(G, E) = \big(\,\text{who is asked first},\; \text{how many asks},\; \text{review probability per part},\; \text{credit rule}\,\big)
```

**Self-model Θ.** From version 3 the laboratory also keeps estimates of itself, fitted only on outcomes it has verified: the trust in a part taken from a record, the accuracy of an accepted live answer, the chance of solving a task of each size, the reliability of each kind of reviewer, and the value of a record. They are Beta pseudo-counts with 2 % forgetting per use; wrong answers are attributed to their parts by an expectation step (the probability that each part was the wrong one, given the current estimates and given that at least one was). In the runs the trust estimate came within 0.05 of the truth; the estimates of the reviewers never moved, because no review was ever bought (results).

## The brain mapping: multi-LLM groups as sectors

In the specification every agent is a node and every group of agents is a sector of a digital brain. The formulation keeps that reading as a mapping of functions, and every brain term below has an engineering quantity that the code computes and the runs measure.

**Groups.** The laboratory's members are partitioned two ways at once. By discipline: physics, chemistry, biology, informatics, economics, humanities and so on (six in the runs). By function: brainstorming, solving, scientific review, bug and inconsistency analysis, coding, testing, and a director group of last instance. A sector is a set of members sharing a discipline and a function; one model (GPT, Gemini, Claude, Grok, DeepSeek, Qwen, …) can sit in several sectors under different roles, and different models in one sector give the diversity that lowers the common-mode error ρ.

| Brain term | Engineering quantity | Where it acts | What the runs showed |
| --- | --- | --- | --- |
| node | a member (one model in one role) | asked, answers, reviews | 6 members, 6 disciplines |
| sector | members sharing discipline and function | the request table's rows | groups by discipline only; functions are steps of the cycle |
| synaptic weight | request table A\[k\]\[i\] and familiarity f\_{ij} | whom to ask; chance of integration | the table learned owners; it did not learn the undeclared second holders (28 % of disciplines at cycle 600) |
| plasticity | the update rules of A and F | after each verified cycle | familiarity added 1.4 points of solved tasks over 600 cycles |
| neuromodulation | the epigenome E | review rate, extra consults | gradient rule correct in sign, slow |
| attention | softmax over A with temperature 0.10 | allocation of the budget | concentration rises with learning |
| executive control (director group) | the decision rule 𝓓 and the filter of the evolutionary model | deliver, verify, withhold; admit a change | the largest gains of the project came from here |
| long-term memory | the record store R | reuse and transfer | +12.7 to +13.8 points of solved tasks |
| self-monitoring | the self-model Θ | trust, value of a record, reliability of reviews | accurate where fed with verified outcomes, frozen where not |

**What is claimed and what is not.** The mapping is functional: a sector does in the laboratory what a brain area is said to do in a brain, at the level of routing, memory and control. Nothing in it implies that the laboratory has the integrated information, phenomenal states or general intelligence of a brain, and the runs measure none of these. The emergence the formulation can test is narrower and measurable: whether the laboratory as a whole solves tasks that no member and no plain ensemble of members solves at the same cost. It does, under the assumptions: 31 % for the static laboratory against 20 % for the best single member and 24 % for an ensemble in M0, and the advantage comes entirely from tasks that need several disciplines (−0.9, +10.2 and +9.2 points for tasks with 1, 2 and 4).

## Evolutionary model and recursive self-improvement

Self-evolution in a continuous recursive loop means that the laboratory changes the rules by which it works, and later the rules by which it changes them, while a criterion it cannot rewrite decides which changes stay. Formally the rules are part of the state and are updated by an operator that is itself parametrised:

```latex
\mathfrak{F}_{k+1} = \Phi_{\Lambda_k}\big(\mathfrak{F}_k,\; \mathcal{D}_k\big), \qquad \Lambda_{k+1} = \Phi'_{\Psi}\big(\Lambda_k,\; \{\mathfrak{F}_j\}_{j\le k}\big), \qquad \Psi \text{ fixed}
```

with 𝔉 = (G, E) the rules of work, Λ the rules of change, 𝒟\_k the evidence gathered in generation k and Ψ the criterion. Three levels adapt at three speeds: E every cycle (regulation), G every few cycles (the filter below), Λ only by the maintainer so far. The criterion is fixed because a system that may rewrite its own score will find the cheapest way to raise it, which is to redefine it.

**The filter (version 3 on).** A proposal changes one flag, in turn. It is tested only on recorded replays: the last ten live cycles are replayed from their recorded state and seed with the mutant protocol, and the paired differences in U are kept, at most forty per flag, while the protocol in force does not change. A change is admitted when

```latex
\bar d - z\,\frac{s_d}{\sqrt{n}} > 0 \quad\text{and}\quad \#\{\,i : d_i \neq 0\,\} \ge 1, \qquad z = 2.241
```

The multiplier 2.241 shares a one-sided 5 % among four looks at the same evidence. After a rejection the wait before the next trial doubles, up to 160 cycles, once each flag has had a first trial.

**Why each condition is there.** The filter of version 2 tried several flags at once and gave a bonus to shorter protocols. A post-hoc check found that of 106 admitted removals of the flag "declared owner first", 33 had no replay that differed (the bonus alone admitted them) and 47 rode along with the removal of a step that had no effect; keeping the flag was worth +5.4 ± 0.3 points of solved tasks. Version 3 admits nothing without a differing replay (0 such admissions against 0.24 per run of 600 cycles) and almost never removes the flag (1 % of runs by cycle 60, none by cycle 600, against 12 % and 39 % with the old filter). In version 3 the flag had become worth nothing either way, because the request table now learned the owners on its own.

**Bounds from population genetics.** Two classical results bound how fast rules may change and still improve. Price's equation splits the change in mean fitness into selection and transmission:

```latex
\Delta \bar w = \operatorname{Cov}(w_i, z_i)/\bar w + \mathbb{E}(w_i \Delta z_i)/\bar w
```

so a filter that admits changes uncorrelated with U adds only noise. Eigen's error threshold bounds the rate of change per locus ε for a rule string of length L kept by a selective advantage σ:

```latex
\varepsilon\, L < \ln \sigma
```

above it, accumulated changes erase what was learned faster than selection restores it. With L = 4 flags and one flip per trial the laboratory is far below the threshold; the bound matters when Λ itself starts proposing new loci.

**What has not been done.** Λ has never been changed by the laboratory: every new version (2 to 7) was proposed by the builder from the findings of the previous run, written as expectations before the run, and accepted by the maintainer. That is the recursive loop as it actually ran: the formulation improves itself through runs that are judged by a fixed criterion, with a human gate. Automating Λ is the next level, and the same filter would have to judge it on replays the change did not see.

## Organismic apparatuses

An apparatus gives the laboratory the ability to choose an observation, make it and use its outcome to correct a decision. Five were proposed; three already exist in the formulation under other names, and the two new ones were first computed alone in closed form (M5) before one of them entered the cycle (version 6).

| Apparatus | Digital realisation | In the formulation | Hardware extension | Measure of improvement |
| --- | --- | --- | --- | --- |
| Sensory | observes variables of an environment with noise, latency and finite resolution | new: readings with error rates the laboratory must estimate | light or temperature sensor, camera | drop in diagnostic error after a chosen reading |
| Motor and experimental | chooses an intervention, changes a variable, compares with prediction | new: commanded level u, executed level ũ | LED brightness, sensor position | experiments needed to separate two hypotheses |
| Proprioceptive and diagnostic | watches its own instruments: availability, calibration, delays | partly present: trust in records, reliability of reviews | reading of LED power, reference sensor | how often a fault of the instrument is told from an error of the theory |
| Metabolic and homeostatic | allocates time, energy, compute; slows or suspends at limits | present: budget law, price λ, epigenome | power, temperature and load telemetry | decision quality at equal budget; recovery time |
| Memory and consolidation | links hypothesis, command, reading, conditions and verdict; retrieves comparable episodes | present: record store, recorded replay, value of a record | measurement series stored with instrument version and calibration | redundant trials avoided; conclusions reproduced |

**The closed loop.** With z\_t the state of the environment and s\_t the state of the apparatuses, the brain asks for aₜ, the apparatus executes ãₜ, the environment moves and the sensor returns a reading:

```latex
(s_{t+1}, \tilde a_t) = A(s_t, a_t), \qquad z_{t+1} = E(z_t, \tilde a_t, w_t), \qquad y_{t+1} = O(z_{t+1}, s_{t+1}, \varepsilon_t)
```

**First project, solved exactly (M5).** The laboratory drives a light source and reads less light than expected. The reading is y = g(B + e·u) + noise, with g the gain of the sensor, B the ambient light and e the efficiency of the source. With the source off and on, the sensor fixes only g·B and g·e: three unknowns, two equations, so a faulty sensor cannot be told from "source and ambient both low" by any number of its own readings; one reference on any of the three breaks the tie. Eight hidden states; two own readings (cost 1 and 2, wrong 15 % of the time); three references (cost 4 to 6, wrong 3 %); a wrong diagnosis costs one correct one; a unit of cost is worth 0.02. Every figure is an exact sum over all sequences of readings, checked by a simulation of 200,000 cases (within 1.3 standard errors).

| Budget 16 | Value per case | Correct | Wrong | Suspended | Mean cost |
| --- | --- | --- | --- | --- | --- |
| best fixed sequence | 0.545 | 91.3 % | 8.7 % | 0 % | 14.0 |
| chosen, one step ahead | 0.332 | 55.6 % | 8.9 % | 35.6 % | 6.7 |
| chosen, two steps ahead | 0.583 | 91.6 % | 7.4 % | 1.0 % | 13.0 |
| chosen, optimal | 0.620 | 92.5 % | 7.4 % | 0.1 % | 11.5 |

Three findings carry over to any apparatus. Choosing one step ahead fails where it matters: on the ambiguous pattern no single reading pays and two together are worth +0.27. Without references the correct diagnoses cannot exceed 59.8 %, and the optimal policy suspends 96 % of the ambiguous cases instead of guessing. Not knowing how noisy one's own sensor is costs more than the noise: with readings wrong 30 % of the time, the laboratory that knows it scores 0.561 and the one that still believes 15 % scores 0.438, below the fixed sequence of references.

**Inside the laboratory (version 6).** Reviews by members became cheap noisy readings (cost 0.5, reliability estimated by the laboratory) and verification an exact reference (cost 1). No review was ever bought while a verification cost 1, even when the laboratory was told the reviews' true rates (a declared owner flags 64 % of wrong parts and 6 % of right ones): an exact reading at twice the price leaves a noisy one no room. With verification at 3 units a few were bought (0.06 per answer) and added nothing measurable. The apparatus becomes useful only where cheap readings exist that are worth their price, which in practice means physical sensors before more language-model reviewers.

## Simulation protocol for the building agent

The agent that builds the laboratory (Claude Code, Codex or another coding agent) simulates the multi-LLM laboratory before any real member is called: members, groups, sectors, genome, epigenome, evolution and apparatuses are all represented by the closed model above, and a run costs minutes of CPU on a notebook and no tokens. The protocol below is what made eight runs comparable and reproducible; a run that skips any step is not admitted to the ledger.

1. **A request, a task, a ledger line.** Every run answers a request of the maintainer, has a row in `TASKS.md` with its done-criteria and a line in `LEDGER.md` with the hash of its checksums. Runs sit outside the sequence of gates: they admit nothing and replace no experiment on real models (charter R2, R13, R27).
2. **Expectations before the first run.** The script's header states what each new mechanism should do, with numbers, before it is ever executed. Outcomes are reported against them as met, met in part, not met or not testable. Of 39 expectations written for M2 to M7, 13 were met in full.
3. **Old arms kept, value for value.** Each run keeps every arm of the previous run and checks that it reproduces the stored result exactly (820 values for M0 in M1, up to 51,454 for M6 in M7). Each arm draws from its own named random stream, so adding an arm changes no other arm.
4. **Common random numbers.** All arms see the same tasks, the same hidden competences and the same regime shifts; contrasts are paired over replications (1,000 runs of 60 cycles, 100 of 600, 100 of 300 per scenario).
5. **Checks that can fail.** A closed-form check of the composition formulas; rules worked out by hand (an interval that must admit and one that must not; a fit that must recover known rates within 0.02); every live cycle replayed from its record with nothing allowed to differ; two null runs (no competence: nothing may be solved; nothing to learn: two tables must agree within noise).
6. **Two machines, one result.** Every output is hashed section by section and must be identical on the maintainer's notebook (Python 3.10) and the builder's workspace (Python 3.13). Floating sums use `math.fsum`, because the built-in `sum` changed its last digits in Python 3.12.
7. **Deviations declared.** Anything changed after the first run is stated in the script and in the README, with the reason and the result of the first run where it differed (M3: an estimate that never let an answer out; M4 and M6: none).
8. **Post-hoc checks marked as such.** A question that arises from a result is answered by a separate script that wraps the model without changing it, reproduces the stored arm, and is labelled post-hoc (R8): the filter of M1, the table of M2, the belief and the reviews of M6.
9. **Bounded and dependency-free.** Standard library only, fixed numbers of cycles and replications, sections that each finish within three minutes on the notebook.

**From simulation to real members.** The same code becomes a harness when the closed model of a member is replaced by a call to a real model and the hidden competence by graded external tasks. Then the self-model Θ starts from the simulation's estimates and is refitted on real verified outcomes, and the first experiment is to measure the parameters the simulations assumed: per-discipline accuracy of each model, common-mode correlation ρ, reviewer detection and false-alarm rates, transfer fidelity φ, record decay δ.

## Results of runs M0 to M7

Over 600 cycles the net yield per cost rose from 0.010 (version 1) to 0.317 (version 6 with a learned record value); two corrections carry almost all of it, the record store (version 2) and verification before delivery (version 5), and the simple rule of verifying every answer reaches 0.310.

&#91;embedded content: artifacts/M2 to M7 result.json · run\_long, window all\]

Solved tasks barely moved after version 2; what changed is how many wrong answers left the laboratory and what they cost.

| Arm, 600 cycles | Solved | Delivered wrong | What the version added |
| --- | --- | --- | --- |
| Best single member | 19.9 % | 21.7 % | baseline: one model, answer-review-retry loop |
| Ensemble, no exchange | 23.2 % | 55.9 % | baseline: all members alone, one answer picked |
| Version 1 (M0) | 54.1 % | 38.7 % | groups, routing weights, set-point regulation, gated search |
| Version 2 (M1) | 67.6 % | 27.8 % | one utility, gradient regulation, two tables, recorded replay, transfer between tasks |
| Version 3 (M2) | 67.5 % | 26.7 % | price of an error, one-flag filter, trust in records, table graded on verified answers |
| Version 4 (M3), by size | 37.8 % | 13.3 % | withhold an answer below κ / (1 + κ) |
| Version 5 (M4) | 67.7 % | 13.5 % | deliver, verify or withhold |
| Verify every answer (M4) | 67.6 % | 0 % | reference arm |
| Version 6 (M6) | 61.6 % | 4.6 % | belief part by part, readings before the decision |
| Version 6 + learned record value (M7) | 67.2 % | 6.2 % | value of a record estimated from use |

Over the first 60 cycles (1,000 replications) the order is the same at lower levels: 0.081 for version 2, 0.069 for version 3, 0.121 for version 5, 0.122 for verifying every answer, 0.130 for version 6 and 0.134 for version 6 with the learned value. Paired contrasts that decided each step, with standard errors: transfer +12.7 ± 0.4 points of solved tasks (M1); verification +0.051 ± 0.008 of net yield per cost over version 3 (M4); learned record value +0.028 ± 0.006 over version 6 (M7); version 6 with it against verifying every answer +0.007 ± 0.005, which the runs cannot tell from zero.

**Scenarios** (300 cycles, 100 replications) change one assumption at a time. With weak records (fidelity 0.5) verification matters most: version 5 reaches 0.129 against 0.048 for version 3. With sound records (0.95) errors are rare and choosing when to verify beats verifying always (version 6: +0.031 ± 0.008). With errors priced at three, every arm of version 3 and before is below zero and the arms that verify are above 0.22. With verification three times dearer, delivering everything (0.185) and verifying everything (0.174) both beat the versions that choose, until the record value is learned (version 5 with it: 0.188).

## Review of alternative formulations

Three other formulations of the same specification were collected by the maintainer (`docs/Architettura matematica del GenAI Lab.txt`). One holds up and contributed three ideas to this one; the two that came with code produce figures that do not depend on what they claim to model. The checks are in `artifacts/M2/other_formulations_check.py` and can be rerun.

| Formulation | Approach | What was checked | Finding | Taken into this formulation |
| --- | --- | --- | --- | --- |
| "Versione 2" (builder of the parallel laboratory GenAI Lab\_GPT) | discrete state S = (projects, graph, memory, genome, epigenome, evolutionary model, resources); improvement as ΔQ on the same dossiers at equal budget; criterion fixed during an evaluation | its 60-minute test of three review policies | sound design; the test stops after four decisions, and its adaptive rule loses 3 points where the best fixed rule loses 0.75 | the price of an error; independent verification at a cost; learning only from verified outcomes; the three-way reading of an interval |
| "Versione 3" | coupled stochastic system on a multi-scale manifold: reaction-diffusion field, Hebbian-variational plasticity, Forman-Ricci flow, renormalisation group, primal-dual barrier | its script, rerun as given and with inputs removed | identical output to the fourth decimal with no problem submitted, with learning rate 0 and with the rule dynamics off; 14 "new operators" and three "highly positive" verdicts with no links at all; numbers announced before any code differ from the code's, two in sign (connectivity 0.42 → 0.79 announced, 0.42 → 0.24 computed) | the separation of fast, intermediate and slow time scales; the requirement that an external, non-modifiable check anchor self-evaluation |
| "Versione 4" (Grok) | twenty scalars in \[0, 1\] moved toward inputs chosen by the author; a meta-state of hyperparameters updated on a meta-fitness | its 60-step session, rerun as given and with inputs removed | better with its own rule of self-modification frozen (0.356 against 0.306); the gain per project follows its position in the sequence; with no work at all its main index doubles (0.19 → 0.39) | hyperparameters as state, with their own update rule (here: Λ) |

**The general lesson.** A formulation of a self-improving laboratory has to be checked by trying to break it: remove the input it claims to respond to, freeze the mechanism it claims is responsible, and see whether the result moves. A rich vocabulary (free energy, integrated information, Betti numbers, Ricci curvature) is not a measurement; a number that does not change when its cause is removed is not evidence of that cause. The same test was applied to this formulation: with no competent member nothing is solved, and where there is nothing to learn the learned table and the fixed one agree within noise (−0.012 ± 0.011).

## Evaluation of the four systems

At every development the specification asks for the evolutionary state, positive or negative, of the structure and functioning of four systems: the laboratory, the brain-system, the genetic-epigenetic system and the evolutionary model. Over M0 to M7 the laboratory's functioning improved most, the brain-system's least; the rule module learned to estimate itself but not every estimate is right; the evolutionary model became safe but has not yet been tested on anything it had to protect.

Each cell compares a run with the one before it, inside the model only; "unchanged" means no difference the run can measure, "not assessable" means the run has no measure for it.

| Run | Laboratory | Brain-system (routing, sectors) | Genetic-epigenetic system | Evolutionary model |
| --- | --- | --- | --- | --- |
| M0, version 1 | positive against baselines on multi-discipline tasks; search costs 2.05× live work | routing weights learn nothing measurable (−0.2 ± 0.3 points) | negative: set-points saturate, yield per cost −20 % | mixed: search works, costs more than it gains |
| M1, version 2 | positive: +11.5 points solved, yield per cost ×3 | structure changed, effect unchanged (+0.6 ± 0.4) | mixed: no saturation, slow | mixed: replay cost 0.53×; a gate that admits harmful removals |
| M2, version 3 | unchanged over 600 cycles; a third of answers wrong, first reported | positive by little (+1.0 ± 0.5 points) | mixed: review rate holds | positive for what it admits; nothing left to protect |
| M3, version 4 | negative: withholding removes right answers with wrong ones | negative: fewer verified answers to learn from | unchanged | unchanged |
| M4, version 5 | positive: +0.051 net yield per cost | unchanged | unchanged | unchanged |
| M5, apparatus alone | not assessable in the laboratory; the choice of observation pays only looking two or more steps ahead | not assessable | not assessable | not assessable |
| M6, version 6 | mixed: better at the start and with sound records, worse over 600 cycles | not assessable: no review is ever bought | negative: reviewer estimates never move | unchanged |
| M7, version 7 | positive: +0.028; best arm so far | unchanged | positive in effect, negative in accuracy (record value over-estimated about 2.6×) | unchanged |

**Structure.** Each version changed at least one system's structure, and every structural change was kept only if a run measured it. Structure that cannot be measured (synaptic metaphors, integrated information) was not added.

## Toward AGI and ASI: criteria, limits and next steps

The formulation treats AGI and ASI as directions on measurable axes, not as states the laboratory can declare about itself; no run has moved along them with real models, and the simulations cannot, because their members are closed models whose competence is fixed by assumption.

**Criteria that can be measured** on external tasks the laboratory did not choose and cannot modify (the oracle 𝓞\_ext of every serious formulation, including the alternatives reviewed):

1. **Superadditivity.** The laboratory solves tasks that its best member and a plain ensemble of its members do not, at equal cost: Σ = S\_lab − max(S\_best, S\_ensemble) > 0 with a confidence interval above zero. Simulated: +7 to +10 points on tasks of 2 and 4 disciplines.
2. **Breadth.** Σ > 0 across disciplines and across task families not used to tune the laboratory (held-out families, the R13 rule).
3. **Transfer.** What was learned on one family raises the score on another; measured as the gain of records and tables carried across a regime shift.
4. **Calibration.** The laboratory's stated confidence matches its accuracy (Brier score, share of wrong answers delivered with confidence ≥ 0.9). Simulated: 3.1 % in the base apparatus, 10.8 % when the sensor is noisier than believed.
5. **Self-improvement that generalises.** A change admitted by the evolutionary model raises the score on replays and tasks it did not see; the rate of such admissions per unit of cost is the speed of recursive improvement.
6. **Rate.** The slope of the score over generations at fixed cost; an ASI-like trajectory would show a slope that itself grows, under a fixed external criterion.

**Limits.** Every gain measured here is bounded by the competence of the members: a laboratory of models that cannot do a task cannot do it by being organised better (the null run: nothing is solved). Organisation raises the share of what the members can do that reaches a verified answer, lowers what wrong answers cost, and spends less doing it. Whether recombination across disciplines yields capabilities no member has is the open question; the simulations cannot answer it, because they do not model new capabilities, only combinations of existing ones.

**Open problems, in the order the runs raised them.**

- Count losses the laboratory cannot see: estimate the decay rate of the record store from uses and exposures, so that the value of a record is not over-estimated (the proprioceptive apparatus).
- Decide verification case by case from what is known about each answer, not one estimate per task size.
- Find readings worth buying: physical sensors or cheap automated checks (tests, unit checks, simulations) whose reliability the laboratory can measure, before more language-model reviewers.
- Let Λ change: the rules of change proposed by the laboratory itself and judged by the same filter on unseen replays, with the maintainer's gate kept.
- Replace the closed model of a member with real models, one parameter at a time, starting from the ones every result depends on: per-discipline accuracy, common-mode correlation ρ, reviewer detection rates, transfer fidelity φ.

## Appendix: parameters and artifacts

**Main parameters** (all assumed; full lists in each `result.json` under `parameters`).

| Parameter | Value | Layer |
| --- | --- | --- |
| members n, disciplines d | 6, 6 | informatics |
| chance of holding own / second / other discipline | 0.80 / 0.55 / 0.20 | informatics |
| common-mode correlation ρ | 0.40 | informatics |
| slip of a competent member; wrong answer of a non-competent one | 0.10; 0.50 | informatics |
| task mix (1 / 2 / 4 disciplines), regime shift | 0.3 / 0.4 / 0.3 then 0.1 / 0.4 / 0.5; every 30 cycles | environment |
| budget per discipline | 4 units | physical |
| cost of answer / review / reuse / transferred part / verification | 1 / 0.5 / 0.5 / 0.25 / 1 | physical |
| record decay δ, familiarity decay | 0.02, 0.05 per cycle | chemical |
| transfer fidelity φ | 0.80 (scenarios 0.5, 0.95) | chemical |
| reviewer detection / false alarm, competent; other | 0.85 / 0.03; 0.15 / 0.12 | informatics |
| price of an error κ | 1 (scenario 3) | economic |
| running-mean rate for λ | 0.05 | economic |
| forgetting of self-estimates | 0.02 per use | biological |
| filter: replays per trial, evidence kept, multiplier | 10, 40, 2.241 | evolutionary |
| search wait | 10 cycles, doubling to 160 | evolutionary |
| apparatus (M5): own readings, references, value of a unit of cost | error 0.15, cost 1 and 2; error 0.03, cost 4 to 6; 0.02 | apparatus |

**Artifacts.** All in the repository `GenAI Lab_Fable`, branch `phase0/review-gpt-lab`, working tree on commit `370549c`, not yet committed. Each directory holds the script, its output, a README with the expectations and their outcomes, and `SHA256SUMS`.

| Run | Directory | What it is | sha256 of SHA256SUMS (first 16) |
| --- | --- | --- | --- |
| M0 | `artifacts/M0` | version 1 | 396c30b24a3cf3e8 |
| M1 | `artifacts/M1` | version 2; post-hoc check of the filter | 67e11231f0a70337 |
| M2 | `artifacts/M2` | version 3; checks of the table and of the other formulations | 76983de2d40eee6a |
| M3 | `artifacts/M3` | version 4, withholding | 3dda82ef16871df2 |
| M4 | `artifacts/M4` | version 5, verification | 5e92b9304fdf855f |
| M5 | `artifacts/M5` | apparatus in closed form; simulation check | 41717c2c9b2b6a51 |
| M6 | `artifacts/M6` | version 6, readings in the cycle; checks of belief and reviews | 991cd47a0cbac115 |
| M7 | `artifacts/M7` | version 7, learned value of a record | 2da97c299f3363a7 |

To reproduce a run: `python -B artifacts/M<k>/model_run.py --sections check,base` and so on, as in its README (M5: \`apparatus\_run.py\`); the script exits with an error if a check fails or an earlier arm does not reproduce its stored result.
