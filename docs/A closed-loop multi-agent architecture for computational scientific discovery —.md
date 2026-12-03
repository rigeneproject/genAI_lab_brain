# A closed-loop multi-agent architecture for computational scientific discovery: heuristic operators, external verification and minimum description length selection

Dec 2, 2026 · @Roberto De Biase

## 1. Scope, design hypotheses and requirements

This specification describes a system of genAI agents that applies the recurring patterns of scientific discovery explicitly and measures how well they work. It is not an algorithm of discovery: it is a test bench in which each pattern becomes an operator, and each operator a falsifiable hypothesis.

**Design hypothesis.** The patterns observed in the history of science narrow the search space without exhausting it. Three of them already run in automated systems: the conjecture–test loop, heuristic search, and program search with a verifier. The formation of new concepts remains an open problem, and the system treats it as an experimental goal, not a guaranteed function.

**Central hypothesis and threshold.** At equal compute, the full system beats the best of the strong baselines of section 7 by at least 20% in the rate of verified discoveries. Below this threshold the architecture is rejected. The 20% is a proposal to be fixed in the preregistration.

**Second hypothesis and threshold.** On B5, at equal actions and budget, the choice rule of section 5 attributes the correct cause in a share of cases at least 15 percentage points above the best comparison agent. Below this threshold the rule is rejected. The 15 is also a proposal for the preregistration; the two hypotheses are tested in two separate studies.

**Contribution.** Automated science systems already exist (King et al. 2009; Lu et al. 2024; Romera-Paredes et al. 2024; Novikov et al. 2025). What is missing is a measure of which discovery patterns contribute, and how much. This specification adds the controlled ablation of individual patterns.

**Two levels.** The system addresses two distinct problems: which hypotheses to generate (section 4) and which move to choose when a datum is unexpected (section 5). The second is closer to a researcher's real work: repeat the measurement, check the instrument, revise the hypothesis, introduce a variable, or conclude that the question was ill-posed.

| Code | Requirement |
| --- | --- |
| R1 | Every hypothesis produced has a prediction checkable by a verifier external to the language model |
| R2 | Discovery operators are separate modules that can be switched on and off one by one |
| R3 | Every discarded hypothesis stays in memory with the reason for its rejection |
| R4 | Generation, criticism and verification are assigned to distinct agents with separate contexts |
| R5 | Every run records compute budget, random seeds, and the versions of models and tools |
| R6 | The value of a hypothesis is computed with a function declared before the run |
| R7 | No discovery is declared without independent replication on data not used in the search |
| R8 | Every instrument has an error model declared before the run |
| R9 | Every action has a cost declared before the run |

## 2. Architecture

The system is a closed loop in which only the verifier reaches the external world.

&#91;embedded content: discovery loop · 6 components, 1 access to the external world\]

Hypotheses move from left to right; memory returns outcomes and rejections to the orchestrator, which decides the next round. The final replication, on data never used in the loop, happens outside the diagram, once per accepted hypothesis.

The diagram does not show the control actions K1–K4: the verifier runs them at the orchestrator's request.

## 3. Components and interfaces

The system has six components. Only the verifier touches the external world, and no language agent can write the outcome of a verification.

| Component | Function | Receives | Produces |
| --- | --- | --- | --- |
| Orchestrator | Allocates the budget, chooses the operators, decides when to stop | Memory state, remaining budget | Plan for the next cycle |
| Generators | Apply a discovery operator to produce hypotheses | Problem, data, memory extracts | Hypotheses in structured form |
| Critics | Look for counterexamples, dimensional errors, limiting cases, equivalent hypotheses already rejected | Hypotheses, memory | Reasoned objections, test requests |
| Verifier | Runs the test: simulation, formal proof, experiment, held-out data | Hypotheses; tests chosen from a declared library | Signed outcome, with raw data |
| Evaluator | Computes the value of the hypothesis with the function of section 6 | Hypothesis, outcome | Score and its components |
| Memory | Stores hypotheses, outcomes, rejection reasons, anomalies, yield of each operator | All of the above | Extracts on request |

The verifier changes with the domain. For mathematical statements it is a formal prover, for example Lean 4 (de Moura and Ullrich 2021): the outcome is a kernel-checked proof, not a judgement. For synthetic worlds it is the simulator; for real data it is the statistical tests of the library.

Three rules reduce correlated errors and complacent verification.

- **Blind critics.** Critics see the hypothesis, not the generator's reasoning.
- **Different models.** Generators and critics use models from different families: agents built on the same model tend to fail together.
- **Tests not chosen by the proposer.** The verifier takes tests from a library declared per task type. Critics and generator can only add to them.

“Signed outcome” means recorded by the verifier with the raw data, in an archive that language agents can read but not write.

Memory keeps an explicit state of the research, with five parts.

```latex
S_t = (D_t,\ H_t,\ R_t,\ M_t,\ B_t)
```

D is the data with provenance and uncertainty, H the competing hypotheses, including those about the state of the instruments, R the representations in use, M the instruments with their error models, B the remaining budget. The distinction matters because a gap between prediction and measurement can arise in three places: the hypothesis, the representation or the instrument.

Memory also keeps two kinds of entry apart: “procedure that works” and “known mechanism”. An effective procedure with no explanation is kept and becomes a phenomenon to explain in its own right (Derex et al. 2019). The orchestrator queues it as a task for G2; G3 transfers only entries of the “known mechanism” kind.

## 4. Discovery operators

Seven operators generate hypotheses, three filters discard them and four control actions check the observations. Each operator has a defined implementation and a family of tasks built so that it can be useful.

| Operator | Implementation | Task that tests it |
| --- | --- | --- |
| G1 Law search | Algorithm: symbolic regression over a declared grammar, with initial candidates proposed by the model | Worlds with a quantitative law in the observed variables |
| G2 Structural abduction | Language model: proposes which variables and mechanisms matter, including unobserved ones; passes the structure to G1 | Worlds with a hidden variable |
| G3 Analogy | Algorithm plus model: each problem is a typed graph of entities, relations and functional forms; the most similar graphs are retrieved from memory and their model is transferred | Families of worlds with the same structure and different variables |
| G4 Anomaly | Algorithm: ranks the residuals of the current theory and focuses generation on the regimes with the largest residuals | Worlds with a current theory valid in one regime only |
| G5 Change of representation | Algorithm: dimensional analysis, symmetry search, coordinate transformations | Worlds where the law is simple only in transformed variables |
| G6 Unification | Algorithm plus model: looks for a shorter hypothesis that has two accepted hypotheses as special cases | Worlds with two laws that are limits of a third |
| G7 Program search | Evolutionary algorithm: mutates and recombines programs, keeping the best according to the verifier | Open problems with a verifier (B4) |
| F1 Limiting case | Filter: the hypothesis must reproduce the accepted laws in extreme regimes | Applied to all hypotheses |
| F2 Dimensional consistency | Filter: the units must balance | Applied to all hypotheses |
| F3 Consistency with principles | Filter: the hypothesis must not violate a declared principle in constructed scenarios | Applied to all hypotheses; can be switched off |

**F3** is the executable version of the thought experiment. It evaluates the hypothesis in constructed scenarios, without data, and discards it if it violates a principle declared for the domain: conservation, symmetry, positivity. It is cheap and precedes every test. In synthetic worlds the principles are declared by the world generator and also given to the comparison agents, so F3 creates no advantage. Its ablation measures how many true hypotheses it discards.

The patterns come from Peirce and Popper (1959) for G2, Langley et al. (1987) and Schmidt and Lipson (2009) for G1, Gentner (1983) for G3, Kuhn (1962) and Lakatos (1970) for G4, Buckingham (1914) for G5, Rissanen (1978) for G6, Romera-Paredes et al. (2024) for G7.

Every pattern also has documented failures. The anomaly in the orbit of Uranus led to Neptune; the same reasoning applied to the orbit of Mercury led to Vulcan, which does not exist. For this reason every B1 family includes worlds where the corresponding operator is the wrong move.

Control actions produce no hypotheses: they establish whether the datum deserves an explanation. Each has a cost declared in advance.

| Action | What it does | When it is needed |
| --- | --- | --- |
| K1 Repeat | Repeats the measurement under the same conditions | Unexpected datum observed only once |
| K2 Calibrate | Compares the instrument with an independent reference | Residuals incompatible with the declared error model |
| K3 Change observation | Changes instrument, sampling or time scale | The signal might depend on how the data are collected |
| K4 Suspend | Declares that the data are insufficient or the question is ill-posed | No action exceeds the threshold λ and several hypotheses remain in play |

No operator forms new primitive concepts. G2 and G5 come closest: they introduce variables, but only within the declared grammar. Going beyond that grammar is the research goal of phase 4.

Grammar extension makes that goal measurable. A new primitive p enters the grammar G only if it reduces the total description length over K tasks, counting the cost of describing the primitive itself (Ellis et al. 2021).

```latex
L(p) \;+\; \sum_{k=1}^{K} L_k\big(G \cup \{p\}\big) \;<\; \sum_{k=1}^{K} L_k(G)
```

L with index k is the description length of the best hypothesis on task k. The criterion rules out primitives that help one task only, which would overfit the grammar. The K tasks are held out and are not used to propose the primitive. Every extension creates a new grammar version: J values are recomputed and compared only within the same version.

## 5. Control loop and data structures

A run repeats seven steps until a budget runs out or a hypothesis passes the value threshold and the replication.

1. The orchestrator first chooses the family of moves, with the rule described below, then the operators. In normal use it allocates them by past yield plus an exploration share; in ablations the allocation is uniform and fixed.
2. Generators produce hypotheses using the search data only.
3. Filters F1, F2 and F3 discard inconsistent hypotheses; critics attack the others, with a single return to the generator.
4. The verifier chooses tests from the library, runs them on the validation data and signs the outcome.
5. The evaluator computes the value.
6. Memory records everything, including rejections and their reasons.
7. Hypotheses above threshold go to replication.

At step 1 the orchestrator chooses among three families of moves. The first two follow a single criterion, expected information gain per unit cost (Lindley 1956). The state of the instrument enters the hypotheses: “instrument sound” and “instrument faulty” are alternatives in H like any other.

1. **Check the observation.** Reduces uncertainty about the hypotheses that concern the instrument. It is cheap, so it prevails when an unexpected datum has not been repeated. Actions: K1–K3.
2. **Discriminate.** Library tests separate adequate hypotheses that make different predictions.
3. **Expand.** Does not follow information gain, which is defined only among hypotheses already formulated. It fires when the best hypothesis fails the adequacy check and the instrument hypotheses are ruled out: G2 and G5 then come in.

```latex
t^{*} \;=\; \arg\max_{t} \ \frac{I(H;\, Y_t \mid S_t)}{c_t}
```

Y is the outcome of test t and c its cost. Predictive probabilities come from the noise model of each hypothesis, not from the language model, which is not calibrated.

Every library test is marked as observational or interventional, and hypotheses declare their causal structure (Pearl 2009). The distinction matters when two causes produce the same observed data. In B5 only an intervention, such as replacing the sensor, separates a drift of the system from a drift of the instrument.

The adequacy check is absolute, not relative: it asks whether the residuals of the best hypothesis on the validation data show systematic structure. It uses a declared test of autocorrelation and of dependence on the variables, at a level fixed in advance. It keeps the system from choosing carefully among hypotheses that are all wrong.

The exchange rate between bits and cost is a threshold λ, in bits per unit cost, declared in advance. If no action exceeds λ and several hypotheses remain in play, the orchestrator uses K4: it declares the data insufficient and stops.

The data are split into three sets, because a held-out set queried many times stops being independent (Dwork et al. 2015).

| Set | Who sees it | Use | Limit |
| --- | --- | --- | --- |
| Search | Generators and critics | Generating and fitting hypotheses | None |
| Validation | Verifier only | Tests inside the loop | Declared maximum number of queries; once exhausted, the loop stops |
| Replication | Verifier only | Final confirmation | One query per accepted hypothesis |

Actions K1–K3 and interventional tests produce new data. Every new measurement is assigned to search or validation by a random rule fixed in advance, before any agent sees it. Replication data are generated only at the end, under conditions not yet used; the adequacy check counts as one validation query.

Every hypothesis is a record with twelve fields.

| Field | Content |
| --- | --- |
| id, parents | Identifier and the hypotheses it derives from |
| operator | Which operator generated it |
| statement | Executable form in the declared grammar: equation, program or formal statement |
| prediction | What must be observed, and what would refute it |
| additional tests | Tests proposed by generator or critics, beyond the library ones |
| outcome | Passed, failed or inconclusive, with raw data |
| score | Value and its components |
| credit shares | Split of the value among the operators in the lineage |
| rejection reason | Mandatory for every hypothesis not accepted |
| cost | Compute, time and model calls consumed |
| causal structure | Variables, dependencies and interventions the hypothesis admits |
| entry kind | “Procedure that works” or “known mechanism” |

A hypothesis that does not state what would refute it is rejected by the verifier without being run.

## 6. Value function

The value of a hypothesis is the fraction of the data's description length that it saves relative to the reference hypothesis. It is a two-part code under the minimum description length principle (Rissanen 1978; Grünwald 2007).

```latex
J(h) \;=\; 1 - \frac{L(h) + L(D_s \mid h)}{L(D_s \mid h_0)} \qquad (1)
```

D with index s is the search data and h₀ the current reference. The two lengths are computed as follows.

```latex
\begin{aligned} L(D \mid h) &= -\sum_{d \in D} \log_2 p(d \mid h, \sigma) \\ L(h) &= L_G(h) + \frac{k}{2} \log_2 |D_s| \end{aligned} \qquad (2)
```

The probability p uses a declared noise model: by default Gaussian residuals with estimated scale σ. L with index G is the number of bits needed to write the statement in the declared grammar; k is the number of real parameters, σ included. Grammar and noise model are fixed before the run: J values are comparable only when both are the same.

A hypothesis enters the next cycle if it meets three conditions.

```latex
\begin{aligned} &J(h) > J_{\min}, \\ &\text{tests passed on the validation data}, \\ &\text{filters F1, F2 and F3 passed} \end{aligned} \qquad (3)
```

It is accepted only after replication: the predictive gain on the replication data must have a 95% lower confidence bound above zero.

```latex
G_r(h) \;=\; \frac{1}{|D_r|} \sum_{d \in D_r} \Big[ \log_2 p(d \mid h) - \log_2 p(d \mid h_0) \Big] \qquad (4)
```

Open mathematical problems have no data: there the value is the objective computed by the verifier, for example the improvement of a known bound, and (1) does not apply.

The yield of an operator splits the value of every accepted hypothesis along its lineage.

```latex
\begin{aligned} \eta(o) \;&=\; \frac{1}{C_o} \sum_{h \in A} a(o, h)\, J(h), \\ a(o, h) \;&\propto\; \gamma^{\,g(o, h)}, \qquad \sum_{o} a(o, h) = 1 \end{aligned} \qquad (5)
```

A is the set of accepted hypotheses, C the compute consumed by the operator, g the number of generations between the operator's contribution and the final hypothesis. The factor γ is 0.5 by default. Thresholds, γ and grammar are not adjusted after seeing the results.

The same unit measures anomaly. Surprise is the number of extra bits, relative to what is expected, needed to describe the new data with the current hypothesis.

```latex
\Delta L \;=\; L(D_{\mathrm{new}} \mid h^{*}) \;-\; \mathbb{E}_{h^{*}}\big[\, L(D_{\mathrm{new}} \mid h^{*}) \,\big]
```

A datum is “unexpected” when surprise exceeds a threshold fixed in advance. It is the signal that triggers the choice rule of section 5 and operator G4.

Surprise and the adequacy check have distinct roles. Surprise looks at the new data on every cycle and is cheap. The adequacy check looks at all validation residuals and runs only when surprise fires.

In the surprise calculation the noise scale comes from the instrument's error model, not from the residuals: a slow drift therefore cannot inflate it and hide. The threshold follows a sequential rule that fixes the false-alarm rate over the whole run, not per cycle.

## 7. Validation protocol

The system is validated on laws it cannot already know, against strong baselines, with a design that separates the effect of each operator. The main risk is contamination: a language model has already read Kepler and Ohm.

| Benchmark | What it measures | Defence against contamination |
| --- | --- | --- |
| B1 Synthetic worlds | Rediscovery of invented laws, in five families built for operators G2–G6 plus a base family | Total: the laws exist in no text |
| B2 Masked historical laws | Rediscovery of known laws with renamed variables and transformed units | Partial: the functional form can be recognised |
| B3 Recent results | Rediscovery of results published after the end of training | Strong, but cases are few |
| B4 Open problems with a verifier | New results in mathematics or optimisation | Total: the verifier decides |

B1 is the main benchmark. The worlds are generated by a grammar different from, and broader than, the one G1 uses; otherwise the benchmark would reward law search alone. The test matches the one proposed by Genewein et al. (2026): what does a system discover when it has never seen the answer.

**Benchmark B5, confounded causes.** It measures the choice of move, not the generation of hypotheses. A hidden simulator produces an anomaly, for example the frequency drift of an oscillator, with nearly identical initial symptoms and different causes.

| Family | True cause | Correct move |
| --- | --- | --- |
| System | A physical property of the system changes | Revise the hypothesis |
| Instrument | The sensor's clock drifts | Calibrate |
| Missing variable | The initial description omits a quantity | Expand the hypothesis space |
| Unforeseen | Cause defined by a different designer, unknown to whoever builds the agent | Known only to the external designer, who scores the attribution |
| Control | No real anomaly: noise within the error model | Suspend or do nothing |

All compared agents have the same actions available and the same budget; only the choice rule changes. Without this parity the advantage would come from the number of actions, not from the rule. Simulator parameters are random, to limit the recognition of textbook cases.

B5 adds four metrics: prediction accuracy under reserved conditions, cost to the first confirmed prediction, share of causes correctly attributed, share of cases in which the agent rightly declares the data insufficient.

B5 compares the full rule with three agents.

| Agent | Choice rule |
| --- | --- |
| D1 Fixed order | Always revises the hypothesis before checking the instrument |
| D2 Random | Chooses at random among the admissible actions |
| D3 Free model | The language model chooses the move with no explicit rule |

Three ablations remove one element at a time from the full rule: the adequacy check, the instrument hypotheses, the intervention mark. In the unforeseen family the external designer scores the attribution without knowing which agent produced it. B5 has its own pilot study and a sample size fixed with the same power criterion.

Every B1–B4 result is compared with four alternatives, at equal compute and data.

| Baseline | Description |
| --- | --- |
| C1 Single agent with self-criticism | The same model, without operators or separate agents |
| C2 Classical symbolic regression | Method with no language model (Schmidt and Lipson 2009; Udrescu and Tegmark 2020) |
| C3 Evolutionary loop with verifier | G7 only, in the style of Romera-Paredes et al. (2024) |
| C4 Architecture without operators | Same agents, memory and verifier, with generic generators |

C4 isolates the contribution of the operators from that of the structure; C1 isolates the structure from compute alone.

**Metrics.** Rate of verified and replicated discoveries per unit of compute; mean value J; false-positive rate at replication; yield per operator.

**Design.** G1 is always on. The five operators G2–G6 are switched on and off in a 16-configuration fractional factorial design, which estimates main effects and pairwise interactions (Box et al. 2005). Separate critics, the memory of rejections and filter F3 are tested with three additional ablations. Tasks and seeds are the same in every configuration.

**Sample size.** A pilot study on 30 tasks estimates the variance. The number of tasks in the main study is set to give power 0.8 on the minimum effect of interest, that is, the 20% threshold.

**Analysis.** Hypotheses, thresholds, grammars and sample sizes are preregistered. The comparison is paired by task, with bootstrap intervals and the Holm (1979) correction for multiple comparisons.

## 8. Risks and limits

Nine limits must be stated before building.

- **Descriptive patterns, not generative ones.** Recognising a fruitful analogy after the fact is not the same as producing it. The operators might not beat C4.
- **Survivorship bias.** The patterns are extracted from successful discoveries. The memory of rejections and the false-positive rate measure how often the same patterns fail.
- **Dependence on the verifier.** Where no automatic test exists the loop does not close. The system applies to mathematics, simulation and existing data; much less to biology or social science without a laboratory.
- **External validity of synthetic worlds.** An operator useful on invented laws may not be useful on real science. B2, B3 and B4 check this, with less statistical power.
- **Dependence on the grammar.** The value J is relative to the chosen description language: a different grammar can change the ranking of hypotheses.
- **New concepts.** No operator forms conceptual primitives from raw data. This is the limit Genewein et al. call the abstraction barrier.
- **Coordination costs.** More agents does not mean more capability. This is why the comparison with C1 is mandatory.
- **Assumed taxonomy of moves.** The three families of moves and the four control actions are chosen a priori. Documented historical episodes, failures included, can suggest them but are too few to train a choice rule.
- **Instrument error models.** The choice rule depends on declared error models. If they are wrong, the system attributes to the instrument what belongs to the phenomenon, or the reverse.

## 9. Implementation plan

Two separate preregistered studies, in four phases with a measurable exit criterion. Study A starts first: it costs less and gives a sharper result. Compute costs are not yet estimated: the pilot studies of phases 1 and 2 will provide them.

1. **Study A, choice of move.** Research state, instruments with error models, actions K1–K4, choice rule, benchmark B5 with agents D1–D3, pilot study. Exit: preregistration filed and second hypothesis tested.
2. **Study B, core.** Hypothesis record, B1 world generator, verifier with the three data sets, value function, G1, G2, G4, filters F1–F3, baselines C1–C4, pilot study. Exit: B1 reproducible end to end, sample size fixed, preregistration filed.
3. **Study B, collective.** Critics on a different model, memory of rejections, G3, G5, G6, G7, adaptive orchestrator. Exit: full factorial design on B1 and test of the 20% threshold.
4. **Research.** Latent variables learned from raw data as an extension of G2 and G5; grammar extension with the criterion of section 4; first attempts on B4. Exit: one accepted and replicated result that cannot be expressed in the starting grammar within the declared maximum depth.

## References

References are cited from bibliographic memory and were not re-verified online in this draft, except Genewein et al.: titles, volumes and pages must be checked before publication.

- Box, G. E. P., Hunter, J. S., Hunter, W. G. (2005). Statistics for Experimenters, 2nd ed. Wiley.
- Buckingham, E. (1914). On physically similar systems; illustrations of the use of dimensional equations. Physical Review 4, 345–376.
- de Moura, L., Ullrich, S. (2021). The Lean 4 theorem prover and programming language. CADE-28, LNCS 12699, 625–635.
- Derex, M., Bonnefon, J.-F., Boyd, R., Mesoudi, A. (2019). Causal understanding is not necessary for the improvement of culturally evolving technology. Nature Human Behaviour 3, 446–452.
- Dwork, C., Feldman, V., Hardt, M., Pitassi, T., Reingold, O., Roth, A. (2015). The reusable holdout: preserving validity in adaptive data analysis. Science 349, 636–638.
- Ellis, K., et al. (2021). DreamCoder: bootstrapping inductive program synthesis with wake-sleep library learning. PLDI 2021, 835–850.
- Genewein, T., et al. (2026). [From AGI to ASI](https://arxiv.org/abs/2606.12683). arXiv:2606.12683.
- Gentner, D. (1983). Structure-mapping: a theoretical framework for analogy. Cognitive Science 7(2), 155–170.
- Grünwald, P. D. (2007). The Minimum Description Length Principle. MIT Press.
- Holm, S. (1979). A simple sequentially rejective multiple test procedure. Scandinavian Journal of Statistics 6, 65–70.
- King, R. D., et al. (2009). The automation of science. Science 324, 85–89.
- Kuhn, T. S. (1962). The Structure of Scientific Revolutions. University of Chicago Press.
- Lakatos, I. (1970). Falsification and the methodology of scientific research programmes. In Criticism and the Growth of Knowledge. Cambridge University Press.
- Langley, P., Simon, H. A., Bradshaw, G. L., Zytkow, J. M. (1987). Scientific Discovery: Computational Explorations of the Creative Processes. MIT Press.
- Lindley, D. V. (1956). On a measure of the information provided by an experiment. Annals of Mathematical Statistics 27, 986–1005.
- Lu, C., et al. (2024). The AI Scientist: towards fully automated open-ended scientific discovery. arXiv:2408.06292.
- Novikov, A., et al. (2025). AlphaEvolve: a coding agent for scientific and algorithmic discovery. arXiv:2506.13131.
- Pearl, J. (2009). Causality: Models, Reasoning, and Inference, 2nd ed. Cambridge University Press.
- Popper, K. (1959). The Logic of Scientific Discovery. Hutchinson.
- Rissanen, J. (1978). Modeling by shortest data description. Automatica 14(5), 465–471.
- Romera-Paredes, B., et al. (2024). Mathematical discoveries from program search with large language models. Nature 625, 468–475.
- Schmidt, M., Lipson, H. (2009). Distilling free-form natural laws from experimental data. Science 324, 81–85.
- Udrescu, S.-M., Tegmark, M. (2020). AI Feynman: a physics-inspired method for symbolic regression. Science Advances 6, eaay2631.
