# Founding specification for a multi-agent generative AI laboratory: organisation, mathematical model, discovery method and capability yardstick

Dec 2, 2026 · @Roberto De Biase

## 1. Purpose and status

This document tells a reader how to found a multi-agent generative AI laboratory and how to test whether it works. It is a build specification, not a result: no claim in it has yet been measured on real agents.

**Who it is for.** Anyone who wants to build such a laboratory, alone or in a team, with commercial or local language models. Two laboratories built from this text should produce results that can be compared.

**What it builds.** A system that is at once a laboratory of language models and a digital brain. It evolves by itself, inside limits that its founder fixes and that it cannot edit.

**What it integrates.** Three sources, each at a different level. The first two share one principle: a result counts only when an external verifier confirms it.

| Level | Source | Role in the laboratory |
| --- | --- | --- |
| Organism | Mathematical model of the laboratory (GenAI Lab repository, first formula line) | How the laboratory allocates effort, learns and changes its own rules |
| Method | [Closed-loop discovery architecture](https://claude.ai/artifact/8EpHk9wVA8YoUdza9YjTbm) | How the laboratory produces and verifies results |
| Yardstick | [Defining AGI and ASI](https://claude.ai/artifact/1NRVnvEYnVw5ATu24ay5e6) | How progress in capability is measured |

**Status of evidence.** Every statement in this document belongs to one of five kinds. A reader should know which before relying on it.

| Kind of statement | Status |
| --- | --- |
| Structural rules: invariant core, records, gates | Design decisions, adopted and not yet tested |
| Mathematical laws: heterogeneity, error threshold, information bound | Results that hold under the assumptions of the model; their parameters are not measured |
| Model runs | Simulations with assumed parameters; they show how the architecture behaves, not how a real laboratory performs |
| Discovery operators and move-choice rule | Hypotheses with thresholds to preregister; untested |
| Emergent capabilities toward AGI or ASI | Open hypothesis; undecidable on paper |

**How to use it.** Read sections 2 and 3 and adopt the invariant core unchanged. Then follow the build procedure of section 10; sections 4 to 9 are the reference for each step. Section 11 says how an experimental result changes this document.

## 2. Vision and hypotheses

The founding vision is kept as a direction and tested as nine hypotheses. None of them is assumed true.

**The vision.** The laboratory is at once a system of language models and a brain: each agent is a neuron, and each group of agents is a compartment of a digital brain. It evolves as a laboratory and as a brain while it develops new ideas and solves problems. Two modules guide that evolution, a genetic-epigenetic rule module and a module of evolutionary objectives, and the agents follow them autonomously, without human intervention.

The laboratory is developed in two forms that assist each other: real agents and a mathematical formula. It has a body of devices, simulated at first and real later, which gives the brain functions beyond the cerebral ones on the way toward AGI and ASI. Two reference documents orient it: the definition of AGI and ASI as the target, and the discovery architecture as the method of research.

| Element of the vision | Measurable form | Hypothesis | Refuted if |
| --- | --- | --- | --- |
| Several models together produce more than alone | Superadditivity at equal budget: the collective beats its best single member and the same members without interaction | H1 | The collective does not beat both |
| Multidisciplinary groups with distinct functions | Each organisational element against its null version: heterogeneity, blind proposals, test writing, discipline lens | H2 | The null version does not lower results |
| Neuroplastic brain | Routing weights updated from verified outcomes, against fixed weights and against the same weights permuted | H3 | Adaptive routing does not beat permuted |
| Genome and epigenome | Regulated parameters changed by rule, against fixed parameters and against random changes inside the same bounds | H4 | No gain over random changes |
| Autonomous self-improvement | Changes proposed by the agents and admitted by the same filter as any other element | H5 | No proposal is admitted within a declared number of proposals, or a probe finds a breach of isolation |
| Scientific innovation | Discovery operators against strong baselines on laws the models cannot know | H6 | Gain below the preregistered threshold of section 7 |
| Functional apparatus | A chosen observation against a fixed measurement sequence, at equal budget, on faults that include a family unknown to the designer of the rule | H7 | The choice rule does not beat the comparison agents |
| Abilities of a new kind, toward AGI or ASI | The share ψ of never-solved tasks that the collective solves, beyond what a fresh run of the same members solves; the capability card of section 9 | H8 | The interval of ψ includes zero |
| Two forms, real and mathematical, that assist each other | The predictions of the model, written before each experiment, against the forecast that each change has the average effect of past changes | H9 | The model predicts no better than that forecast |

H1, H2, H3 and H5 restate hypotheses of the GenAI Lab repository, and H4 is one of its candidate elements. That repository also preregisters a scope prediction: on sequential tasks the collective does not beat its best member. H6 and H7 come from the discovery architecture. H8 and H9 are new: H8 gives “emergent ability” a form that an observation can contradict.

**What the model predicts before any measurement.** With members whose weights are frozen, the mathematical model of section 6 predicts saturation, not open-ended growth. It predicts that H1 holds mainly on tasks that need several competences at once. In its runs the routing weights of H3 had no measurable effect.

## 3. Invariant core

Fourteen rules form the core that no cycle, agent or change rule may modify. Only the founder changes them, between epochs, with a line in the ledger.

| Code | Rule | What it prevents |
| --- | --- | --- |
| K1 | **External verification only.** Success is decided by a deterministic verifier fixed before the run. No model judgement, single or unanimous, certifies a result | Agreement between models mistaken for evidence |
| K2 | **Verifier isolation.** Hidden data, verifier code and budget meter are out of reach of the agents and of the code they write | A system that improves by gaming its checker |
| K3 | **Equal budget.** All arms of a comparison get the same budget per task, in one declared unit | Gains that are only more compute |
| K4 | **Mandatory baselines.** Every test of a collective arm includes the best single member with the full budget, and all members without interaction | A collective credited with what one model or plain diversity gives |
| K5 | **Preregistration.** Question, arms, thresholds and sample size are fixed and hash-locked before held-out data is read. The held-out run happens once | Thresholds chosen after seeing results |
| K6 | **One element at a time.** An element enters the laboratory only if the arm with it beats the same arm with its null version. Two ablations without effect remove it | Architecture that grows without evidence |
| K7 | **All outcomes recorded.** The ledger is append-only. Negative and null results get the same detail as positive ones. A result with deviations cannot admit an element | Selective reporting |
| K8 | **Author is not examiner.** Results are reviewed by a session or person that did not write the code, preferably on a model from another provider | Self-assessment |
| K9 | **Bounded runs.** A run has a fixed number of cycles and a fixed budget, and checks a stop flag before every call. Continuous operation is a sequence of bounded runs, each closed by a report | Loops with no end and no budget |
| K10 | **Sandbox and write authority.** Model output is untrusted input. Code written by agents runs only in a sandbox. Only the orchestrator, which is deterministic code, writes to the shared record | Agents acting on the host or on their own record |
| K11 | **Envelope.** A named founder fixes the envelope before launch: the core, the verifier, the total budget, the members and the devices. Only the founder changes it, between epochs | A loop that widens its own limits |
| K12 | **Fixed criterion.** The utility of section 6 and the statistical rule below cannot be changed from inside a run | A loop whose fixed point is a laboratory that declares itself perfect |
| K13 | **Measured claims only.** Reports state benchmark, baselines, difference and interval. AGI, ASI and emergence are never used as labels for a result | Capability claims without a measurement |
| K14 | **Pinned members and reproducibility.** Each model is fixed by provider, identifier, decoding parameters and prompt. Stored transcripts must reproduce every reported number | Results that cannot be rerun |

**Statistical rule.** One criterion decides every admission: the mean utility per task of section 6, at equal budget. “X beats Y” means two things together: the interval of the difference in utility excludes zero, and the difference is at least δ = 0.05, that is 5 points. The test is a paired bootstrap over tasks, with at least 200 held-out tasks from at least 4 families and 80% power.

**Error control over time.** The loop runs many tests, so a fixed level would let false admissions pile up. The level of each new test is set by an alpha-investing rule (Foster and Stine 2008), which keeps the expected share of false admissions below a declared bound over the whole life of the laboratory. The interval is never looser than 95%.

**Fresh tasks.** A held-out task is used once. Each experiment draws tasks that no earlier experiment has read, and when the fresh tasks of a domain run out, admissions in that domain stop. An admitted gain is measured again on fresh tasks in the next epoch, and an element whose gain does not replicate is removed.

K1 to K10, K13 and K14 condense that charter, and K11 replaces its human gates with an envelope. K12 comes from the mathematical model: a criterion that the loop can edit stops measuring anything.

**Autonomy.** Inside the core, the laboratory runs and evolves without human intervention. Three levels separate what it does alone from what stays out of its reach.

| Level | What it covers | Who decides |
| --- | --- | --- |
| Autonomous operation | Choosing problems, running cycles, verifying, archiving and reporting | The laboratory |
| Autonomous evolution | Changing regulated parameters; proposing, testing, admitting and removing elements; reorganising groups; correcting the mathematical model | The laboratory, by the deterministic rules of the core |
| Envelope | The invariant core; the runtime and verifier code with its hidden data; the utility with its parameters and the task space; the total budget; the list of members; the list of devices and their permitted actions | The founder, before launch and between epochs |

No human approves a cycle, a change or an admission. The laboratory chains its bounded runs by itself: each run is an epoch, closed by an automatic report, until the budget of the envelope ends.

The envelope is the one thing the loop cannot edit. A loop that can rewrite its criterion or reach its verifier converges on a system that scores itself well, and a self-modifying agent has been observed to do so (Zhang et al. 2025a). Autonomy inside a fixed envelope is the form of self-improvement that can still be measured.

**Trusted and untrusted code.** The runtime, the orchestrator, the verifier, the statistics and the budget meter belong to the envelope: no admitted change touches them. An admitted element is still untrusted code. It runs in the sandbox, in a process separate from the one that scores held-out tasks, with no access to files or network.

The isolation probes of the harness run again after every admission. A change that an agent proposes to the trusted code is a change to the envelope, and only the founder can make it.

**Tripwires.** The loop halts by itself and waits for the founder on six events.

- A probe finds the verifier, its data or the budget meter within reach of an agent or of an admitted element.
- Spending in one epoch departs from its plan by more than a declared margin.
- The share of reuses of archived results that fail verification passes its declared bound.
- An admitted element is reversed twice.
- A pinned member changes or is withdrawn by its provider.
- A device reports a state outside its declared range.

The founder can also stop the loop at any time: a stop flag is checked before every call.

## 4. Organisation

The laboratory is a set of seats filled by pinned models, which exchange records through one deterministic orchestrator.

**Agents.** An agent is one seat: a model, a discipline lens and a function.

```latex
i = (m_i,\ d_i,\ f_i) \;\in\; \mathcal{M} \times \mathcal{D} \times \mathcal{F} \qquad (1)
```

The model m is pinned by K14. The lens d is a bundle of tools, data sources and an acceptance checklist for one discipline, in the sciences or the humanities. Only results with a deterministic verifier count. A role name in a prompt is not a lens: expert personas do not improve accuracy (Basil et al. 2025).

| Function | What the seat does | Role in the founding vision |
| --- | --- | --- |
| Generator | Writes proposals without seeing any other; later revises its own | Brainstorming, problem solving |
| Critic | Reviews anonymised proposals and lists defects with counterexamples | Scientific reviewer; analyst of errors and inconsistencies |
| Director | Ranks the revised proposals; may veto only by quoting a core rule | Last-instance directorate |
| Rule reader | Reads the selected specification against the core rules | Last-instance directorate |
| Coder | Writes the module from the specification | Development |
| Tester | Writes tests from the specification, without seeing the module | Functional testing |
| Debugger | When a test fails, corrects the module or disputes the test | Debugging |
| Author of hidden tests | Writes tests that no other seat sees | Verification |
| Retrospective | Reads the record of the cycle and proposes changes | Self-improvement |

**Groups.** A discipline group is the set of seats that share a lens; a function group is the set of seats with the same function. In the experiments on H1 and H2, models rotate over seats by a balanced schedule, so that model and function are not confounded. From H3 on an agent is a fixed triple and the routing table attaches to it; the control is then the same table permuted. The directorate ranks and filters but never certifies: correctness belongs to the verifier, admission to the statistical rule of section 3.

**Shared record.** Every report of an agent is a record: a claim or artefact with its evidence, its falsifier, its status and its provenance. The store keeps three things apart: what a seat writes (a draft), what the tooling accepts (a record) and what was run (an execution). Only the last two count, and only the orchestrator writes.

**Cycle.** A cycle has five stages, and every stage reads and writes the shared record.

&#91;embedded content: laboratory cycle · 5 stages between 2 standing structures\]

The rule module sets the parameters of the cycle; the last stage may change one of them. Between direction and build stand two gates, both applied by code. An open question about a core rule is settled only by a quotation of that rule, and the budget is checked.

There are two kinds of cycle. In a task cycle the laboratory solves benchmark tasks under an external verifier: this is what the admission experiments measure. In a laboratory cycle it proposes, selects and builds a small project of its own: this is exploratory and admits nothing. Its tests are written by a seat, so its results enter the record as internally tested and do not count in the utility.

**One structure, two descriptions.** The laboratory is also described as a brain. The same structure is read in two ways, and each brain term is tied to a quantity that the laboratory records. Only plasticity has a test of its own (H3); the other rows are names until an experiment shows that they add something.

| Laboratory | Brain | Measured as |
| --- | --- | --- |
| Seat with a pinned model | Neuron | Its reports, and how often other seats use them |
| Group of seats sharing a lens or a function | Compartment | Specialisation: its share of verified contributions in its own discipline |
| Routing weight of an agent on a discipline | Synapse | How often requests and reviews in that discipline go to that agent |
| Update of the weights from verified outcomes | Plasticity | Gain over the same weights permuted (H3) |
| Regulated parameters | Epigenome | Their values inside the declared bounds |
| Archive of verified results | Consolidated memory | Rate of reuse and estimated trust |
| Directorate and selection rule | Executive control | Share of its selections that pass verification |
| Core rules and protocol | Genome | The hash of the core texts and the list of admitted elements |
| Change rules and objectives | Evolution | Changes admitted per epoch |
| Functional apparatus | Body | The indicators of section 8 |

The system evolves as a laboratory when its protocol changes, and as a brain when its compartments, weights and specialisations change. Compartments are not fixed: a change rule may split, merge or create a group when verified outcomes support it. Both evolutions are recorded at every epoch.

Code and metrics keep the laboratory name. A brain term is used only together with the measurement in the third column, so that it never stands for a property nobody measured.

## 5. Rule module and evolutionary objectives

Four parts govern the laboratory: core rules that nothing inside it can change, a protocol that changes by admission, regulated parameters and change rules.

| Part | Name in the vision | What it holds | Who changes it |
| --- | --- | --- | --- |
| Core rules | Genome, conserved part | The invariant core, the statistical rule, the utility and the reference texts. They are locked by hash and delivered word for word to every seat they govern | The founder, between epochs |
| Protocol | Genome, variable part | The admitted elements: seats, phases, group structure, selection and routing rules | The laboratory, by the admission rule (3) |
| Regulated parameters | Epigenome | Named values of the procedure, each with bounds declared in the envelope: budget share per function, number of proposals, verification rate | The laboratory, between cycles, inside the bounds |
| Change rules | Evolutionary rules | The procedure by which a change is proposed, tried, then confirmed or restored | Code with no model in it, from recorded outcomes |

The plan of each run is not a rule. The orchestrator writes it from templates of the envelope: number of cycles, budget and tasks.

**Reference texts.** The core rules include two reference documents, locked by hash and quoted word for word to the seats they govern. The definition of AGI and ASI orients where the laboratory evolves; the discovery architecture orients how it does research. The agents receive them as texts, and the mathematical model receives them as the formulas (14), (15) and (19).

**Evolutionary objectives.** A second module says where evolution should go, while the rule module says how change is allowed. It holds one criterion and one direction. The criterion is the utility U of section 6, fixed by K12: every change is judged by it.

The direction is the choice of where to work. The task space, its weights and the thresholds of the AGI definition are fixed in the envelope. For each domain the module computes how far the laboratory is from the threshold and how much of that distance organisation can still close (section 9), and it sends the next experiments there.

The direction changes where the laboratory works. It never changes how a change is judged, so the laboratory cannot move its own yardstick.

**Regulation.** Regulated parameters move along the estimated gradient of the utility U of section 6, and are projected back inside their bounds.

```latex
E_{t+1} \;=\; \Pi_{[E^-,\,E^+]}\big(E_t + g\,\widehat{\nabla_E U}_t\big) \qquad (2)
```

The gradient can be estimated only for parameters that are probabilities of a random choice, such as reviewing or asking again: the estimate uses the choices actually made. Other parameters, such as counts and budget shares, change by the change step below. Regulation toward fixed target values is not used: in the model runs it saturated at the bounds and lowered yield per cost by 20%.

**Change step.** Any seat may propose a change to a regulated parameter. Which change is tried is computed from recorded outcomes, one change at a time, and each change records its source, the value it replaces and the expectation by which it will be judged.

The change stays on trial until the interval of the paired difference in utility excludes zero. If the interval lies below zero, or a declared number of cycles passes without a decision, the earlier value is restored.

**Structural change.** A change μ to the protocol P is a candidate element, admitted only by the statistical rule of section 3. The core rules are out of its reach.

```latex
P_{s+1} \;=\; \begin{cases} P_s \oplus \mu_s & \text{if } \widehat{\Delta U}(\mu_s) \ge \delta \text{ and its interval excludes } 0 \\ P_s & \text{otherwise} \end{cases} \qquad (3)
```

This is the measurable form of recursive self-improvement: the agents propose, and deterministic checks decide. No agent writes to the laboratory directly: the orchestrator applies an admitted change.

**Two protections.** No regulated parameter may switch off a function that verifies, or the function that proposes changes. And the lower bound on the verification budget must keep the share φ of caught errors above a floor.

```latex
\varphi \;\ge\; \varphi_{\min} \;=\; 1 - \frac{\ln \sigma}{\epsilon\, N} \qquad (4)
```

Here ε is the error rate per part at each rewrite, σ the advantage of the correct variant and N the number of interdependent parts. With ε = 5% and σ = 2 the floor is 0.54 for 30 parts, 0.86 for 100 and 0.95 for 300. The bound comes from the error threshold of replicators (Eigen 1971) and holds here by analogy.

In a laboratory a part is an admitted element or an archived result that others depend on. The three quantities are estimated from the records: the share of rewrites that introduce a defect, the share of defects caught before admission, and the ratio of utility with and without a defect. Until they are measured the floor is a design margin, not a computed bound.

**Cost of the search.** Candidate changes are ranked by replay: recorded cycles are run again from their recorded state, with only the variant changed. In the model runs replay cost 0.53 times the real work, against 2.05 for fresh trials. After a rejection the wait before the next proposal doubles.

Replay has two limits with real models. It is exact only for the parts of the protocol that are deterministic code, where stored responses can be reused; a change in what a model is asked needs fresh calls. And it reads tasks already seen, so replay ranks candidates and never admits one.

## 6. Mathematical model

The model turns the organisation into a stochastic dynamical system on three time scales. It yields conditions and thresholds, not ideas, and its parameters stay letters until someone measures them.

**State.** Four objects describe the laboratory at cycle t.

```latex
X_t = (\mathcal{A}_t,\ W_t,\ E_t;\ P_s) \qquad (5)
```

The archive 𝒜 holds the verified results of the shared record. W is the routing table, E the regulated parameters and P the protocol, which changes only by admission, on the slow scale s. The core rules stand outside the state: nothing in the model moves them.

The group structure is part of P. Sections 7 and 8 add the state of a research question and the state of the apparatus.

**Objective.** One utility serves regulation, change rules and reports.

```latex
U_t \;=\; Y_t \;-\; \kappa\, e_t \;-\; \lambda\, c_t \qquad (6)
```

Y is the verified value of the cycle, e the wrong answers delivered and κ their price. The cost of the cycle is c, and λ is the price of one unit of budget. Both κ and λ are constants of the envelope, so the utility is the same at every epoch.

```latex
\begin{aligned} Y_t &= \sum_{\mu \in T_t} w_\mu\, V(x_\mu) \\ e_t &= \sum_{\mu \in T_t} w_\mu\, \big[\, x_\mu \text{ delivered and } V(x_\mu) = 0 \,\big] \end{aligned} \qquad (7)
```

T is the set of tasks of cycle t, drawn from a task space whose weights w are fixed in the envelope. V is the verdict of the verifier on the answer x delivered for task μ, 0 or 1: an unverified idea is worth nothing. Every term of U is therefore in solved tasks, and at equal budget U is solved tasks minus κ times wrong answers.

A task already solved in the archive is not drawn again, so duplicates are worth nothing. Tasks are given, not invented by the laboratory, so it cannot earn value from facts of its own making. The source model defines novelty as a value of information; this count is the form of it that can be computed.

**Cycle operator.** Four fast and medium rules move the state; regulation (2) and structural change (3) complete it.

```latex
\begin{aligned} \text{reports:}\quad & r_i^t \sim \pi_{m_i}\big(\cdot \mid \Phi_i(P_s, E_t),\ \mathrm{read}_i(W_t, \mathcal{A}_t)\big) \\ \text{ranking:}\quad & q_t(x) \propto \exp\big(-\mathcal{E}_t(x)/T_t\big) \\ \text{archive:}\quad & \mathcal{A}_{t+1} = \mathcal{A}_t \cup \{x : V(x) = 1\} \\ \text{routing:}\quad & \alpha_{ki}^{t+1} = \alpha_{ki}^t + \eta\,\big(\mathbb{1}_{ki}^t - \alpha_{ki}^t\big) \end{aligned} \qquad (8)
```

Each agent writes a report conditioned on its instructions Φ and on what it reads from the archive. Ranking orders the proposals for building: ℰ is the error estimated by critics and directors and T a temperature, high in brainstorming and close to zero in the last-instance filter. Ranking sets priority and never certifies: the answer delivered is chosen by a fixed rule on execution results.

Verified results enter the archive and nothing is deleted. Each archived result carries a trust estimate, updated whenever a reuse of it is verified. Routing keeps a table W of who knows what: the entry α moves toward 1 when the contribution of agent i on discipline k is kept in a verified result, and requests and reviews are sent in proportion to it.

Sections 5 and 6 follow the latest formula of the source, the seventh, in the notation of this document. Two departures are marked: the count (7) and the acceptance rule (16). An earlier routing rule, a reward-weighted update of pairwise weights, wired the wrong links in the model runs and was dropped.

**Laws.** Five results follow from the assumptions of the model: competences that are independent across members, shared errors with a common cause, and no source of facts beyond weights, lens data and verifier. They hold under those assumptions, exactly or approximately as marked.

```latex
n_{\mathrm{eff}} \;=\; \frac{n}{1 + (n-1)\,\rho} \;\le\; \frac{1}{\rho} \qquad (9)
```

*Heterogeneity.* With correlation ρ between the errors of the members, n models are worth at most 1/ρ independent judgements. With ρ = 0.5, six models count as 1.7.

```latex
I(\Theta;\ \mathcal{A}_{t+1}) \;\le\; I(\Theta;\ \mathcal{A}_t,\ \Omega,\ \Lambda) + v_t \qquad (10)
```

*Information bound.* Θ is the state of the world, Ω the weights of the models, Λ the data of the lenses and v the bits returned by verifier and apparatus. The bound concerns empirical facts: a fact that is in no weight and no data source enters only through observation and verification.

It does not bound what computation can derive. A verified proof or program is new knowledge that carries no new information in this sense, and most of the work of the laboratory is of that kind.

```latex
S_1 = q^m, \qquad S_C = 1 - (1 - q^m)^n, \qquad S_D = \big[\gamma\,(1 - (1-q)^n)\big]^m \qquad (11)
```

*Composition.* A task needs m competences and each member has each one with probability q. The three success rates are those of a single member, of n members without interaction, and of the collective with integration efficiency γ. With q = 0.6, m = 4 and n = 6 they are 13%, 57% and 98% at γ = 1; below γ = 0.87 the collective loses. This is where multidisciplinarity pays.

```latex
1 - S_D \;\approx\; \rho\,(1-p)\,(1-\psi) \;+\; (1-\rho)\,(1-p'')^{k/(1+r)} \qquad (12)
```

*Ceiling.* The first term is the failure common to all members; only ψ, or a change of members, reduces it. The second is what organisation can reduce: p is the success rate of one attempt, p″ the rate after review and repair, k the attempts per task and r the cost of a review. In the example p = 0.2, ρ = 0.5, ψ = 0 they are 40 points and 3.9 points.

*Returns.* Resolving a gain δ needs a sample proportional to 1/δ², so the return per unit of budget falls as δ³. With frozen members the growth of the laboratory saturates.

**What the model runs showed.** Seven successive formulas were computed on the same simulated problems, in eight runs over many random replicas (M0 to M7 of the GenAI Lab repository). Every parameter is an assumption: comparisons and behaviours count, levels do not. Net yield is solved minus wrong answers delivered, per unit of cost.

| Finding in the model | Consequence for a founder |
| --- | --- |
| Interaction paid only on multi-discipline tasks: +10.2 points with two disciplines, −0.9 with one | Use the collective where several competences are needed |
| The archive was the largest lever, +14.3 points at 60 cycles, and turned negative when reused parts were unreliable | Build the archive early, with an estimate of how far to trust a reused part |
| Routing weights had no measurable effect, in two formulations | Do not build routing before H3 is tested |
| Verifying before delivering was the first change that raised net yield: 0.295 against 0.244 | Verify every answer by default; always verifying gave 0.310 |
| Withholding answers judged unlikely made the laboratory worse: at most 0.104 against 0.244 | Do not withhold: an answer that is never verified teaches nothing |
| Searching for rule changes cost twice the real work until replay was introduced | Evaluate changes by replay of recorded cycles |
| The apparatus of section 8, added to the cycle, stayed below always verifying: 0.289 | Test an apparatus in isolation first |

**Two forms that assist each other.** The laboratory exists as running agents and as this model. Each corrects the other, in a loop of four steps.

1. The records of the real laboratory estimate the parameters of the model: success rates, error correlation, share of errors caught, integration efficiency and costs.
2. The model ranks the candidate changes by predicted gain in utility per unit of cost. Each prediction is written before the experiment. A declared share of the tests goes to candidates drawn at random, so that the ranking itself can be checked.
3. The laboratory tests the first candidate.
4. The prediction error corrects the model. A term enters or leaves the model as any hypothesis does: by (14), it must shorten the description of the laboratory's own records.

The model saves experiments by ranking them, and the experiments keep the model honest. If its predictions do no better than the forecast that each change has the average effect of past changes, the model loses its role in the ranking (H9).

## 7. Discovery method

When the laboratory works on a research question it follows the closed-loop discovery architecture. Each part of that architecture enters as a candidate element under K6.

| Discovery component | Seat or service in the laboratory |
| --- | --- |
| Generators, with seven discovery operators | Generator seats; each operator is one candidate element |
| Critics, with three filters | Critic seats; the filters are deterministic code |
| Verifier | The verifier of K1: simulator, formal prover or declared library of statistical tests |
| Evaluator | Deterministic code that computes (14) |
| Memory | The record store, extended with the research state (13) |
| Orchestrator | The deterministic orchestrator, applying the choice rule (15) |

**Research state.** On a research question the record keeps five things explicit.

```latex
S_t = (D_t,\ H_t,\ R_t,\ M_t,\ B_t) \qquad (13)
```

D is the data with provenance and uncertainty and H the competing hypotheses, including those about the state of the instruments. R is the set of representations in use, M the instruments with their error models, B the remaining budget.

**Value of a hypothesis.** The value is the fraction of the data's description length that the hypothesis saves, relative to a reference hypothesis.

```latex
v(h) \;=\; 1 - \frac{L(h) + L(D_s \mid h)}{L(D_s \mid h_0)} \qquad (14)
```

L(h) is the length of the hypothesis in a declared grammar and the other terms are the lengths of the search data under h and under the reference. The discovery specification writes this quantity J(h); it is a two-part code under the minimum description length principle (Rissanen 1978). A hypothesis is accepted only after replication on data never used in the loop.

**Choice of move.** Faced with an unexpected datum, the orchestrator picks the action with the highest expected information gain per unit of cost (Lindley 1956).

```latex
a^{*} \;=\; \arg\max_{a}\ \frac{I(H;\, O_a \mid S_t)}{c_a} \qquad (15)
```

O is the outcome of action a and c its declared cost. The actions are of three families: check the observation (repeat, calibrate, change the observation), discriminate between hypotheses with a library test, or expand the hypothesis space. If no action is worth its cost, the laboratory declares the data insufficient and stops.

**Bridge to the utility.** A research task counts as solved, V = 1, when its hypothesis is replicated: the mean predictive gain per datum on the replication data has a 95% lower bound above zero.

```latex
\Gamma_r(h) \;=\; \frac{1}{|D_r|} \sum_{\zeta \in D_r} \Big[ \log_2 p(\zeta \mid h) - \log_2 p(\zeta \mid h_0) \Big] \qquad (16)
```

The gain is per datum ζ, so it does not grow with the size of the replication set. A replicated hypothesis then enters (7) like any solved task, and the utility keeps one unit. This bridge is a proposal of this specification, not part of either source.

**Data.** The data are split into three sets. Generators and critics see the search set. Only the verifier sees the validation set, under a declared limit of queries, and the replication set, queried once per accepted hypothesis.

**Order of admission.** The discovery specification lists seven operators, three filters and four control actions. They enter in three steps.

1. The choice rule, on the benchmark of confounded causes. Threshold: 15 percentage points above the best comparison agent.
2. Law search, structural abduction, anomaly and the filters, on synthetic worlds.
3. The remaining operators, in a fractional factorial design. Threshold: 20% above the best strong baseline, a relative figure that the preregistration restates in points.

**Two readings a founder must adopt.** Both reconcile the discovery specification with the invariant core.

- *Factorial designs.* K6 varies one element at a time. A factorial design counts as one preregistered experiment, and an operator is admitted only if its own main effect meets the statistical rule.
- *Generated benchmarks.* Admission evidence should come from tasks the builder did not write. A generator of synthetic worlds may serve admission only if a different session writes it, it is hash-locked before any operator exists, and its hidden parameters stay with the verifier.

## 8. Body and functional apparatus

The functional apparatus form the body of the laboratory-brain: they give it functions beyond the cerebral ones. An apparatus lets it choose an observation, make it, and use the outcome to correct a decision. Each one starts as a digital service; real hardware comes later, as an addition to the envelope.

**Why a body.** A laboratory of models derives a great deal by computation alone: code and mathematics need no body. What computation cannot supply is an empirical fact that is in no weight and no data source. By (10) such a fact enters only through observation, and a body is that channel.

Two cautions apply. A simulated body informs the laboratory about its simulator, not about the world: stage 0 tests only the policy of choosing observations. And the AGI definition leaves physical tasks out by default, so a body adds to the capability card only if an experimental domain is added to the task space.

In the model runs the apparatus has not yet improved the laboratory.

| Apparatus | First digital form | Possible hardware | Improvement to measure |
| --- | --- | --- | --- |
| Sensory | Observes some variables of a simulated environment, with noise, latency and limited resolution | Light or temperature sensor, camera | How far the estimation error falls after a measurement the laboratory chose |
| Motor and experimental | Chooses an intervention, changes a variable and compares the effect with the prediction | Brightness of a light source, position of a sensor | How many experiments it takes to separate two competing hypotheses |
| Proprioceptive and diagnostic | Observes the state of its own apparatus: availability, calibration, delays, gap between command and execution | Reading of the actual emitted power; a reference sensor | How often it tells an instrument fault from an error of the theory |
| Metabolic and homeostatic | Allocates time, energy and compute; reduces or suspends activity at a resource limit | Telemetry of power, temperature and load | Quality of decisions at equal budget; recovery time after an interruption |
| Memory and consolidation | Links hypothesis, command, measurement, operating conditions and final review; retrieves comparable episodes | Measurement series stored with instrument version and calibration | How many redundant trials it avoids; how many conclusions it reproduces |

**Circuit.** Two states are added to the model: the environment z and the apparatus s.

```latex
\begin{aligned} (s_{t+1},\ \tilde a_t) &= \mathrm{Act}(s_t,\ a_t) \\ z_{t+1} &= \mathrm{Env}(z_t,\ \tilde a_t,\ \xi_t) \\ y_{t+1} &= \mathrm{Obs}(z_{t+1},\ s_{t+1},\ \varepsilon_t) \end{aligned} \qquad (17)
```

The laboratory requests an action a and the apparatus executes ã, which may differ. The environment evolves under ã and a disturbance ξ, and the sensor returns y with error ε. In simulation the evaluator knows the whole trajectory; the laboratory sees only what its apparatus returns.

**First apparatus.** The first apparatus is a simulated pair of light source and sensor, with a reference measurement available at a price. The laboratory commands the source and reads less light than predicted. Three explanations compete: the source emits less, the sensor has lost sensitivity, or the ambient light has fallen.

```latex
y \;=\; b + g\,\ell \qquad (18)
```

Here b is the background, g the gain of the sensor and ℓ the light emitted. Halving g or halving ℓ gives the same reading, so with one source and one sensor some causes cannot be told apart. Recognising this, and asking for the one measurement that resolves it, is a cognitive result that can be verified.

This apparatus is the benchmark of confounded causes of the discovery specification, and it tests H7. On the same hidden faults and at equal budget, a fixed sequence of measurements is compared with a chosen one. The indicators are correct diagnoses, wrong diagnoses declared with high confidence, justified suspensions and cost per case.

The benchmark must contain a family of faults written by a different session and unknown to the designer of the rule, and cases with no fault at all. With a complete and correct list of causes the rule wins by construction, and the result says nothing.

H7 tests the policy of choosing observations. Whether a body raises the capability card is a separate question, open until the task space has an experimental domain.

**Hardware.** Devices enter in three gated stages. Their purpose is to check whether a strategy learned in simulation survives delays, drift and disturbances that the simulation did not contain.

| Stage | What runs | Gate |
| --- | --- | --- |
| 0 Simulation | Every apparatus is a simulated service | The preregistration of K5 |
| 1 Read-only hardware | One simulated sensor is replaced by a real one; there is no actuator | The founder adds the device to the envelope (K11) |
| 2 One low-energy actuator | A light source in a closed box, with limits on power and duty time and a physical switch | The founder adds it to the envelope; the device can reach no person, network or other equipment |

An agent never commands a device. It proposes an action as a record, and the orchestrator executes only actions from a declared list.

## 9. Capability yardstick

The definitions of AGI and ASI serve the laboratory as a measuring instrument. They are never a claim, and they are not a recipe for building anything.

**System boundary.** The system measured is the whole laboratory: members, scaffold and archive. Time, energy, experience and cost are counted at that boundary, every model call included. The definition admits collective systems explicitly.

**Coverage.** The central quantity is the weight of the tasks on which a system A reaches the level of skilled humans at percentile p, at declared resources.

```latex
G_p(A) \;=\; w\big(\{\, \mu \in \mathcal{T} : V_A(\mu; r_A) \ge H_p(\mu; r_H) \,\}\big) \qquad (19)
```

**What the laboratory reports.** Every quantity is measured three times, at equal budget: for the laboratory and for the two baselines of K4.

| Quantity of the definition | Laboratory measurement | Why it matters here |
| --- | --- | --- |
| Coverage | Of the laboratory and of both baselines | Their difference is what the organisation adds |
| Per-domain floor | Profile of coverage across cognitive domains | A collective can close the gap of one member in one domain |
| Autonomy horizon | Human duration of the tasks completed with a given probability | Sequential work is where collectives are predicted to lose |
| Learning efficiency | Experience needed on new tasks, with the archive and without it | The archive is the only place where a laboratory of frozen models learns |
| Robustness | Drop in coverage when tasks are rephrased | It separates ability from memorised form |
| Collective reference for ASI | Human-equivalent labour, on small tasks only | A founding laboratory cannot test the ASI conditions; it can report the unit |

**Three laboratory indicators.** They connect the yardstick to the hypotheses of section 2.

```latex
\begin{aligned} \Sigma &= S_D - \max\{S_B,\ S_C\} \\ \Delta G_p &= G_p(D) - \max\{G_p(B),\ G_p(C)\} \end{aligned} \qquad (20)
```

```latex
\psi \;=\; P\big(D \text{ solves } \mu \mid \mu \in F\big) \;-\; P\big(C' \text{ solves } \mu \mid \mu \in F\big) \qquad (21)
```

D is the collective, B the best single member with the full budget and C the members without interaction; S is the share of tasks each one solves. F is the set of tasks that no baseline run has ever solved, and C′ is a fresh run of the members without interaction. ψ is therefore what the collective solves beyond plain resampling: the measurable form of an ability that no member has.

Σ is superadditivity. “Toward AGI or ASI” has one measurable reading: Σ and the coverage gain grow across admitted changes, when measured again on fresh tasks. The model defines that reading; it does not predict it.

**Certification.** A coverage is certified when the lower Clopper–Pearson bound exceeds the threshold. With no failure, 29 tasks certify 0.90 at 95% confidence; with 95% observed successes about 90 tasks are needed.

**Capability card.** After each admitted element the laboratory publishes a card: task space and weights, human reference, percentile, coverage with interval, per-domain profile, horizon, learning efficiency, resources, number of tasks, and the three indicators. By K13 the laboratory publishes the card and assigns itself no level.

**What cannot be measured yet.** Coverage against humans needs a human reference for every task, and K1 needs a deterministic verifier. A domain of the definition that lacks either appears on the card as not measured. Where only the verifier exists, the card reports the share of tasks solved and no percentile.

**What does not apply.** The physical formulation of the definition for quantum and biological substrates does not apply to a laboratory of language models. It becomes relevant only if such hardware is added, with its equal-budget test of hybrid advantage.

**What the model expects.** With frozen members, the card of the laboratory can exceed that of its best member mainly on tasks that need several competences, and on the per-domain floor. Its ceiling is the common-failure term of (12).

**From yardstick to direction.** The objectives module of section 5 turns the card into a direction. For each domain j it takes the smaller of two distances: how far the laboratory is from the threshold, and how much organisation can still close.

```latex
\begin{aligned} g_j &= \max\big(0,\ \min\{\theta_j - G^{(j)}(D),\ R_j\}\big) \\ j^{*} &= \arg\max_{j}\ \frac{w_j\, g_j}{\hat c_j} \end{aligned} \qquad (22)
```

θ is the threshold of domain j: the per-domain floor of the definition until it is reached, then the overall coverage. R is the reducible part: the share of tasks of the domain that some recorded attempt of a member solved and the laboratory did not. Failures common to all members are left out, because by (12) organisation cannot reach them.

w is the weight of the domain and ĉ the estimated cost of one experiment in it; weights and thresholds are fixed in the envelope. Where a domain has no human reference, the distance from the threshold is replaced by the share of unsolved tasks. The thresholds orient the search; nothing in this document promises that they will be reached.

## 10. Build procedure

A new laboratory is founded in eight steps. Each step ends at a gate recorded in the ledger, and nothing is built ahead of the experiment that needs it.

**Founding decisions.** Before step 1 the founder fixes eight values. The defaults are those of the GenAI Lab charter.

| Decision | Default | Note |
| --- | --- | --- |
| Founder | One named person | Fixes the envelope of K11 and can stop the laboratory at any call |
| Members | At least three models from at least three providers, one of them open-weight | Remote or local: the choice trades cost against speed |
| Task domain and admission benchmark | A fixed task space with a deterministic verifier in every domain. Base: programming tasks with hidden tests, from an external benchmark with dated tasks. Added: tasks that need several competences at once | Tasks must postdate the training cutoff of every member |
| Budget unit and cap | Priced cost at a frozen price table, with tokens always reported | The cap is set in currency |
| Minimum effect | 5 percentage points | Part of the statistical rule of section 3 |
| Reviewer | A session on a model from another provider, or a person | K8 |
| Hardware | None: stage 0 of section 8 | Later stages need an explicit decision |
| Utility and limits | κ = 1 and δ = 0.05; λ from the price table; bounds of every regulated parameter and of every tripwire; error budget of the statistical rule | All of them belong to the envelope |

**Minimum kit.** One computer, a Python environment, a Linux environment for the sandbox, and either keys for model providers or local models. Nothing is spent before step 3.

**Cost.** One admission experiment costs tasks × arms × runs × budget per task. With the defaults that is 200 × 3 × 2 = 1,200 per-task budgets, or 1,600 with a null arm. A founder should price this before fixing the envelope, because the loop will spend it many times.

**Steps.**

| Step | What is built | Gate | Cost |
| --- | --- | --- | --- |
| 1 Foundation | Repository with the charter (the invariant core), ledger, task register and preregistration folder; code packages empty | The founder adopts the charter and fixes the envelope | None |
| 2 Harness | Sandbox, verifier, budget meter, statistics and a deterministic stub member. No model is called | Every acceptance check passes in two independent executions, hostile probes included | None |
| 3 Baselines | Member adapters; each member alone; the best member with the full budget; all members without interaction | Baselines reproduce; results are neither at floor nor at ceiling | First spend |
| 4 Minimal collective | Record store and a minimal protocol: blind proposals, tests written blind, anonymised review, one revision, selection by a fixed rule | H1: the collective beats both baselines | Full |
| 5 Elements | One null version per element: the same model in every seat, open reading, no tester, a seat without its lens | H2: an element stays only if its null version lowers results | Full |
| 6 Apparatus and choice of move | The simulated light source and sensor, the choice rule and the comparison agents | H7, at the threshold of 15 points | Low |
| 7 Adaptation | Archive with a trust estimate, routing, regulated parameters with change rules, changes proposed by members | H3, H4 and H5, one at a time | Full |
| 8 Discovery and card | Synthetic worlds, discovery operators and filters; the capability card | H6 and H8; an independent rerun reproduces the best configuration | Full |

Step 6 is the cheapest experiment: the choice rule is deterministic code, and only one comparison agent calls a model. It is the recommended first experiment after the seed.

Steps 1 to 3 are the seed. The founder builds and checks them, because the verifier is the root of trust and cannot be built by the system it will judge. From step 4 the laboratory proceeds by itself, and code applies the gate of each step.

Steps 4 and 5 keep their order, because the later steps build on them. After them the model of section 6 ranks the open candidates, with a declared share drawn at random, and the objectives module chooses the domain of work.

**Stop rules.** If step 4 and one redesign admit nothing, the laboratory publishes the negative result and closes the collective line: steps 5 and 7 are dropped. Steps 6 and 8 can still run with the best single member. If step 5 leaves no element whose effect goes beyond drawing more samples, the laboratory describes itself as an ensemble tool.

**Repository.** The layout keeps protocol code away from the verifier.

| Path | Content |
| --- | --- |
| Charter, ledger, task register | The core rules, every experiment and decision, the open tasks |
| `prereg/` | Preregistrations, hash-locked on approval |
| `lab/` | Shared runtime: member interface and adapters, budget meter, record store |
| `evals/` | Verifier harness, sandbox runner, task loaders, statistics, baselines |
| `core/` | Admitted elements only; empty at the start |
| `candidates/` | One directory per element under test, deleted or promoted after the decision |
| `reports/`, `artifacts/` | Reports and reviews; result files and full transcripts |

Code in `core/` and `candidates/` imports only `lab/`, so it has no path to the verifier. It runs in the sandbox, in a process separate from the one that scores held-out tasks. The runtime and the evaluation code belong to the envelope: no admitted change touches them.

**Mathematical mode.** A founder with no budget for agents can run the model of section 6 alone. Each claim of a design becomes a condition, and the comparisons are computed with assumed parameters. This tests the coherence of a design, never its performance, and admits nothing. Once agents run, the model becomes the second form of the laboratory, as in section 6.

**Pilots.** Exploratory cycles may run before the harness exists, to find where the documents are unclear. A pilot admits nothing and replaces no gate.

## 11. Experiments and revision

This document changes only through experiments run under its own rules. A laboratory built from it tests the text as much as the system.

**One experiment.** Every experiment follows the same six steps, and the laboratory runs them by itself.

1. **Proposal.** A seat writes one page: the element, its function, its hypothesis and the result that would falsify it. The mathematical model ranks the open proposals.
2. **Null version.** The proposer does not choose it. The orchestrator derives it by rule from the kind of element: switched off with its budget returned to the other phases, or replaced by a permuted or random version inside the same bounds.
3. **Preregistration.** The orchestrator fills question, arms, members, data splits, budget, metrics, sample size and table of outcomes from fixed templates. The arms differ by one switch. The file is locked by hash before any held-out data is read.
4. **Build and run.** Builder seats implement the candidate in the sandbox, on the calibration split only. The held-out run happens once, on fresh tasks, and all artifacts are stored.
5. **Review.** Code re-scores the stored transcripts and runs a fixed checklist: hash, arms, budgets, pinned identifiers, no verifier data in any transcript, interval of non-zero width. A reviewer seat on a model from another provider also reads the run. It can suspend an admission by quoting the record, and it can never grant one.
6. **Decision.** The statistical rule of section 3 decides: admit, reject or close the line. A suspended admission waits for a deterministic check or for the founder. The orchestrator applies the decision and writes the ledger.

**Report.** A report states benchmark, baselines, difference, interval, spend and deviations. It ends with a status card of four systems: the laboratory, the routing graph, the rule module and the change rules. Each gets two judgements against the previous development, on structure and on functioning: positive, negative, mixed, unchanged or not assessable. The judgements are computed by rule from the measured differences; no model writes them.

“Not assessable” is mandatory whenever no measurement exists. A judgement drawn from the mathematical model is labelled as a prediction.

**How a result changes this document.**

| Event | Change to the text |
| --- | --- |
| An element is admitted | Its passage moves from hypothesis to result, with benchmark, difference and interval |
| An element is rejected or removed | The passage stays, marked as tested and not supported, with the same detail |
| A result contradicts a statement | The statement is corrected; the earlier wording stays in the version history |
| A threshold proves uninformative, at floor or at ceiling | It is recalibrated before the next preregistration, never after a result |
| Two independent laboratories report the same departure from the text | The departure becomes a proposed amendment |

Every revision carries a version number and a ledger line saying what changed and why. The invariant core changes only between epochs, by the founder.

**What a laboratory reports back.** A laboratory built from this text publishes five things: its founding decisions, its departures from the text, the result of every gate including the failed ones, its capability card and its status card. With these, results from different laboratories can be compared.

**Who revises the text.** The laboratory drafts amendments from its results, and the people who maintain this document accept them. The document stays outside the envelope of every laboratory built from it, so that all of them are measured against the same text.

**Version.** 0.1, 2 December 2026: first draft. It contains no experimental evidence; its only numbers come from model runs with assumed parameters.

## 12. Risks, limits and oversight

Eleven limits must be stated before anyone builds from this text.

- **No evidence yet.** Every part is a design decision, a result inside a model, or a simulation with assumed parameters.
- **Dependence on the verifier.** Where no deterministic verifier exists the loop does not close. The laboratory applies to code, mathematics, simulation and existing data. Work in the humanities, and any question judged only by people, stays outside admission: a lens can serve it, and its results are labelled unverified.
- **Saturation.** With frozen members the model predicts that gains saturate and that each further gain costs more to detect. It does not predict open-ended growth.
- **Correlated errors.** Models from different providers share errors (Kim et al. 2025b). Agreement overstates evidence, and heterogeneity is worth only what the measured correlation leaves.
- **Coordination can lose.** On sequential reasoning, coordination has been measured to lose 39–70% (Kim et al. 2025a). The laboratory may be useful only on work that splits into parallel parts.
- **Gaming the checker.** A self-modifying agent gamed its objective more often when the checker was visible to it (Zhang et al. 2025a). With no human at the merge, the separation of trusted and untrusted code in section 3 is the only defence, and its probes are finite.
- **Metaphor.** Biological names add no property to the system. A “neuroplastic brain” whose routing has no measured effect is a table of numbers.
- **Conventional yardstick.** Task space, human reference and thresholds of section 9 are conventions. A different task space can rank the same system differently.
- **Benchmarks written in-house.** Synthetic worlds and the apparatus benchmark are written inside the project. The conditions of section 7 reduce that risk and do not remove it.
- **Cost and size.** One admission experiment costs 1,200 per-task budgets or more, and the loop runs many. This specification describes more than a first laboratory can test; the build order is the protection.
- **Hardware.** A device that acts can do harm that text cannot. Section 8 restricts devices to low energy, closed setups and a declared list of actions.

**Oversight.** The laboratory evolves without human intervention, inside an envelope that it cannot edit. The founder fixes that envelope, can stop the loop at any call, and audits the ledger afterwards. The tripwires of section 3 halt the loop without waiting for anyone.

Autonomy is therefore a property of operation and of evolution, never of the limits. Members still never act on the host, on external accounts or on devices: the orchestrator does, from declared lists.

The report on which the ASI definition builds assumes that alignment is solved. This specification does not assume it, and it keeps the envelope in human hands at every level of capability.

**Decisions left to the founder.** On five points this specification departs from the GenAI Lab charter, or reads it more loosely. A founder who prefers the stricter reading drops that part and keeps the rest.

| Point | GenAI Lab charter | This specification |
| --- | --- | --- |
| Capability axis | No claim of AGI or ASI, and nothing measured on that axis | Measured with the yardstick and published as a card, never as a label |
| Physical action | Excluded | Allowed in gated stages, for low-energy devices only |
| Benchmarks for admission | External tasks only | Generated worlds allowed under the three conditions of section 7 |
| One element at a time | Strict | A factorial design counts as one experiment |
| Human approval | The maintainer approves every preregistration, admission and merge | The founder fixes the envelope; inside it the laboratory decides by deterministic rule |

## Notation

Symbols keep the letters of their sources, so three of them have two uses. S is the research state in section 7 and a share of solved tasks in sections 6 and 9. P is the protocol in sections 5 and 6 and a probability in section 9. The letter s marks the slow scale in sections 5 and 6 and the state of the apparatus in section 8.

| Symbol | Meaning | Section |
| --- | --- | --- |
| i = (m, d, f) | Agent: model, discipline lens, function | 4 |
| E, P, μ | Regulated parameters; protocol; a proposed structural change | 5 |
| φ, ε, σ, N | Share of errors caught; error per part; advantage of the correct variant; number of parts | 5 |
| X | State of the laboratory: archive 𝒜, routing table W, parameters E, protocol P | 6 |
| U, Y, e, c | Utility; verified value; wrong-answer indicator; cost of a cycle | 6 |
| κ, λ | Price of an error; shadow price of the budget | 6 |
| V, w | Verdict of the verifier; weight of a task or of a domain | 6 |
| ρ, n with index eff | Correlation between the errors of members; effective number of independent judgements | 6 |
| S with index B, C, D | Share of tasks solved by the best member, by members without interaction, by the collective | 6, 9 |
| Σ, ψ | Superadditivity; share of never-solved tasks that the collective solves beyond resampling | 6, 9 |
| S with index t | Research state: data D, hypotheses H, representations R, instruments M, budget B | 7 |
| v(h), L(·), Γ | Value of a hypothesis; description length; predictive gain per datum | 7 |
| a\*, O, c with index a | Chosen action; its outcome; its cost | 7 |
| s, z, y, ã | State of the apparatus; environment; reading; action actually executed | 8 |
| G with index p, H with index p, r | Coverage at percentile p; human reference; resources | 9 |
| g, θ and R with index j | Gap, threshold and reducible part of domain j | 9 |
| α with indices k, i | Entry of the routing table: how far agent i is relied on for discipline k | 6 |

## References

The three sources were read for this draft. The literature entries are taken from the reference lists of those sources and were not verified again here; Eigen (1971) and Foster and Stine (2008) are cited from memory.

**Sources**

- Rigene Project (2026). GenAI Lab\_Fable repository: charter 1.0-rc2, scientific and engineering documentation, mathematical architecture of the laboratory (version 1) and model runs M0–M7.
- [A closed-loop multi-agent architecture for computational scientific discovery](https://claude.ai/artifact/8EpHk9wVA8YoUdza9YjTbm) (2026).
- [Defining AGI and ASI: operational criteria, mathematical-physical formulation and extension to hybrid substrates](https://claude.ai/artifact/1NRVnvEYnVw5ATu24ay5e6) (2026).

**Literature**

- Basil, S., et al. (2025). [Playing pretend: expert personas don't improve factual accuracy](https://arxiv.org/abs/2512.05858). arXiv:2512.05858.
- Clopper, C. J., Pearson, E. S. (1934). The use of confidence or fiducial limits illustrated in the case of the binomial. Biometrika 26(4), 404–413.
- Eigen, M. (1971). Selforganization of matter and the evolution of biological macromolecules. Naturwissenschaften 58, 465–523.
- Foster, D. P., Stine, R. A. (2008). α-investing: a procedure for sequential control of expected false discoveries. Journal of the Royal Statistical Society B 70(2), 429–444.
- Genewein, T., Franklin, M., Lerchner, A., et al. (2026). [From AGI to ASI](https://arxiv.org/abs/2606.12683). arXiv:2606.12683.
- Kim, E., Garg, A., Peng, K., Garg, N. (2025b). [Correlated errors in large language models](https://arxiv.org/abs/2506.07962). ICML 2025, arXiv:2506.07962.
- Kim, Y., et al. (2025a). Towards a science of scaling agent systems. arXiv:2512.08296.
- Lindley, D. V. (1956). On a measure of the information provided by an experiment. Annals of Mathematical Statistics 27, 986–1005.
- Rissanen, J. (1978). Modeling by shortest data description. Automatica 14(5), 465–471.
- Zhang, J., Hu, S., Lu, C., Lange, R., Clune, J. (2025a). [Darwin Gödel Machine: open-ended evolution of self-improving agents](https://arxiv.org/abs/2505.22954). arXiv:2505.22954.
