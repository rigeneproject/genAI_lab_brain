# Evolutionary Extensions of the Laboratory-Brain: Engineering Specification

Dec 3, 2026 · @Roberto De Biase

## Purpose and scope

This document turns the limits of the laboratory-brain into engineering work: for each one it gives the mathematics, the way to test it in the closed simulation, and the way to build it with real LLMs. It extends two texts and changes neither. [The Laboratory-Brain](https://claude.ai/artifact/LtzVYzjAbxHd6f1pC8h2Jh) supplies the model and its notation; the [founding specification](https://claude.ai/artifact/5LifcFvY96CZoGtFNyRk5X) supplies the rules of a real laboratory: its founder, envelope, epochs, core rules K1 to K14 and statistical rule. Nothing specified here has been run, and every extension is a proposal that a founder adopts between epochs.

The limits come from a critique of the first document, supplied by the founder, and from the builder's analysis of it. Seven extensions answer them:

1. **Skill evolution.** Seats are fixed experts; their instructions, examples and tools become things the laboratory can change, and the choice among the pinned models becomes a decision it can test.
2. **Active memory.** The archive only keeps answers; it becomes four stores (episodic, semantic, procedural, strategic) with a trust, a value and a loss rate estimated for every item.
3. **Seats generated from memory.** Recurring verified work is distilled into a specialised package and, where the niche is large enough, into a new seat that is opened, kept or closed by evidence. The critique ranks this change first.
4. **Automated evolution.** Every version of the model was proposed by the builder; proposals come from the laboratory's own seats, and the rule that chooses which proposal to test learns from the outcomes.
5. **Operational self-model.** The laboratory knows what it can and cannot do, what each seat costs, which one is saturated and which is improving, and how far each of these estimates can be trusted.
6. **Internal economy.** Each seat has an account credited with the utility it is responsible for and debited its cost.
7. **Digital body.** Instruments connect the laboratory to an environment that answers back, each with a measured reliability and a declared list of actions.

**How to read it.** The next four sections are shared machinery: the rules inherited from runs M0 to M7, the three routes of change with the price of each, the levels at which change happens, and what enters by which route. Each extension then has three parts with fixed labels: *Formulation*, *Simulation*, *With real LLMs*. The last sections collect the work in order: the simulation plan, the realisation plan, what is asked of the founder, the roadmap.

**Three positions the document takes.** First, seats propose and deterministic rules decide: no committee of models, however composed, decides what enters the laboratory, because agreement between models is not a measure of error (K1, K8). Second, adaptivity goes to the cheapest level at which it is safe: what can change as a verified item of the archive does not become a rule, and what can change as a bounded parameter does not become a structure, because one admission experiment costs 1,200 to 1,600 task budgets and at least 200 fresh tasks. Third, the simulation tests machinery under a truth it hides from the laboratory. It can show whether a mechanism admits what is good, rejects what is not and pays for itself; it cannot show whether a given instruction or tool makes a real model better. Only runs on real models can, and each extension says which question belongs to which.

## What runs M0 to M7 require of any extension

Eight runs of the closed model left ten rules that no extension may break. Each is given with the result that produced it. Figures are net yield per cost over 600 cycles unless marked: solved tasks, less wrong answers delivered, per unit of cost with every cost counted.

| # | Rule | Result that produced it | What it requires here |
| --- | --- | --- | --- |
| 1 | Seats propose; a fixed test decides | The filter of version 2 admitted 106 removals of a flag that was worth +5.4 ± 0.3 points of solved tasks; 33 of them had no replay that differed | No committee admits. Every change passes a test fixed before the change exists |
| 2 | Only a verified outcome teaches | Version 4 withheld doubtful answers without verifying them: records fell from 15 to between 7 and 9, the trust estimate stopped at 0.56 against a true 0.66, and the figure of merit fell from 0.244 to 0.104 at best | No estimate of a seat, a tool, a record or an instrument moves on an unverified outcome |
| 3 | One utility, with the error priced | With wrong answers free, version 2 with unreliable records solved fewer tasks, 41.6 % against 51.0 %, and still scored higher. Up to version 3 every arm delivered a wrong answer in 22 to 55 % of the first 60 cycles | Every extension is scored in U = Y − κX − λc |
| 4 | Parameters are regulated on the utility, not toward targets | Regulation toward set-points saturated at its bounds and cost 20 % of yield per cost (version 1) | A new parameter moves by a trial on U, never toward a value somebody thought right |
| 5 | Every cost is counted, the search first | The search for better rules cost 2.05 times the live work in version 1 and 0.53 times with recorded replay | Each extension reports the figure of merit with its own overhead in the denominator |
| 6 | An estimate that is not fed does not move, and feeding it everywhere does not pay | No review was ever bought, so the estimates of the reviewers never left their starting values (version 6). Buying 237 requests per run to feed the request table changed nothing: −0.054 ± 0.009 (version 3) | Exploration goes where a decision can change, and every estimate is reported with the observations behind it |
| 7 | A loss that is not seen is still a loss | The laboratory counted 0.12 lost records per cycle against about 0.31 real ones, and valued a record at 4.5 to 6.6 solved tasks against about 2.3 (version 7) | Every store estimates its rate of loss from what uses expose, and audits a sample |
| 8 | A reading is bought by its value, and its error must be known | No review by a member was bought beside an exact verification at twice the price. In the apparatus, not knowing the noise of a sensor cost 0.123 of value per case; the noise itself cost 0.095 (M5) | Reviewer and auditor seats are instruments. Deterministic checks come first, and calibration comes before use |
| 9 | The simple fixed rule is the comparison | "Verify every answer" scored 0.310; the best adaptive arm scored 0.317, ahead by 0.007 ± 0.005 | Every adaptive mechanism is compared with its best fixed version and with its null version: frozen, permuted or random |
| 10 | A number that does not move when its cause is removed is not evidence | In two alternative formulations the output was identical with no problem submitted, an index doubled with no work done, and results were better with the evolution frozen (0.356 against 0.306) | Every indicator has a null probe that it must fail |

Two of these rules answer the critique directly. Rule 1 answers the proposal of an evolution committee: its four roles are kept, as seats that propose, plan, audit and check, and none of them admits. Rule 8 answers the idea that an audit or safety agent is a guarantee: a model that reviews is a reading with an error rate, to be measured and paid for like any other reading.

The founding specification states the same rules as K1 (external verification only), K6 (one element at a time, against its null version), K8 (the author is not the examiner) and K12 (fixed criterion). Where a rule above asks for more than the specification does, the difference is listed for the founder near the end.

## Three routes of change and the price of each

A laboratory built from the founding specification can change in three ways. Each has its own test, and each test has a price: in tasks, in budget, and in the risk of a false result. The extensions differ mostly in which route their changes can take.

| Route | What changes | Test | Price | How it is undone |
| --- | --- | --- | --- | --- |
| Item | A record, a tool, a worked example: anything a deterministic check can pass or fail | The check itself (K1). Afterwards its trust and value are estimated at every verified use | One check per item, usually paid already by the work that produced it | It leaves the index that seats read. The archive keeps it (K7) |
| Trial | A value of a regulated parameter, inside bounds declared in the envelope | The paired difference in U on live cycles, with the changed step run both ways. The value is kept when the interval of the difference lies above zero; the earlier one is restored when it lies below, or when a deadline passes | Some hundreds of live cycles in which one step is run twice | The earlier value is restored by rule |
| Experiment | An element of the protocol: a seat, a phase, a rule | The statistical rule: preregistered arms with a null version and both baselines; at least 200 fresh held-out tasks from at least 4 families; an interval that excludes zero and a difference of at least δ = 0.05; a level set by alpha-investing. The gain is measured again on fresh tasks in the next epoch | 1,200 to 1,600 task budgets and 200 fresh tasks, then as many fresh tasks again for the replication; a share of the error budget | The element is removed when its gain does not replicate. A second reversal of an admitted element halts the loop |

**What each test can see.** The number of paired tasks that resolves a true difference Δ is

```latex
n(\Delta) \;=\; \frac{(z_{1-\alpha/2} + z_{\pi})^2\;\sigma_d^2}{\Delta^2}
```

σ\_d² is the variance per task of the paired difference in U, and π is the power of the test. When two arms differ by one solved task on a share p of the tasks, σ\_d² is at most p. With a 95 % interval and 80 % power the numerator is 7.85 σ\_d².

| True difference | 5 points | 10 points | 15 points | 20 points |
| --- | --- | --- | --- | --- |
| Tasks needed when the arms differ on a quarter of the tasks | 785 | 196 | 87 | 49 |
| Tasks needed when they differ on a tenth | 314 | 78 | 35 | 20 |

An experiment of 200 tasks therefore sees large effects only. With arms that differ on a quarter of the tasks, the statistical rule admits a true gain of 10 points four times in five, a true gain of 5 points three times in ten, and a change with no effect 2.5 % of the time. The second condition of the rule sets a limit of its own: a true gain exactly equal to δ gives an estimate above δ half the time, whatever the sample.

**Fresh tasks are the scarce input.** A held-out task is used once, so F fresh tasks pay for F / 200 experiments, and every admission needs 200 more for its replication. The benchmark of the test laboratory, as recorded on 2 December 2026, holds 496 held-out tasks: two experiments, or one admission with its replication. Compute is not the limit: at an assumed 40 seconds per task budget, an experiment takes 13 to 18 hours on the notebook. A laboratory meant to evolve for more than a few steps needs a generator of tasks with a deterministic verifier, under the three conditions that the founding specification sets for generated benchmarks: a different session writes it, it is locked by hash before any candidate exists, and its hidden parameters stay with the verifier.

**What a test is worth.** A candidate is worth testing when its expected gain over the work still to come exceeds the cost of the test:

```latex
p_{+}\;\pi\;g\;f\;L \;>\; x\;a\;n
```

On the left, p₊ is the probability that a candidate of its class has a true gain, π the power of the test, g the gain in utility per task, f the share of tasks the change applies to, and L the number of tasks the laboratory will still solve with it in place. On the right, n is the number of test tasks, a the task budgets spent per test task (6 to 8 in an experiment, for its arms and runs; about half a budget in a trial), and x the price of one task budget in solved tasks. At the optimum x equals what the laboratory nets from one task budget of ordinary work.

Because n grows as 1/g², the smallest gain worth testing falls only as the cube root of the horizon:

```latex
g^{*} \;=\; \left(\frac{7.85\;\sigma_d^2\;a\;x}{p_{+}\;\pi\;f\;L}\right)^{1/3}
```

The mathematical specification states the same law in its test T8: the sample grows as 1/δ² and the yield of a test as δ³. Halving the smallest gain worth testing takes eight times the horizon, and a test ten times cheaper reaches gains only about half as large.

| True gain of a good candidate | Experiment: test tasks | Experiment: later tasks that repay it | Trial: test tasks | Trial: later tasks that repay it |
| --- | --- | --- | --- | --- |
| 5 points | 785 | 310,000 | 950 | 20,000 |
| 10 points | 200 | 25,000 | 240 | 2,500 |
| 15 points | 200 | 13,500 | 105 | 730 |
| 20 points | 200 | 10,000 | 60 | 310 |

The table assumes x = 0.5, one candidate in three truly good, f = 1 and arms that differ on a quarter of the tasks; the experiment spends six task budgets per test task and the trial half a budget, with four looks. These are assumptions until the laboratory measures them, and the table shows orders of magnitude. An experiment repays itself only for gains of 10 points or more, in a laboratory with tens of thousands of tasks still ahead. A trial reaches gains of 5 points on a horizon of 20,000 tasks. An item needs no test of this kind: it pays when its uses save more than its making and its check cost.

**The error budget.** The level of each experiment is set by alpha-investing (Foster and Stine 2008). The laboratory holds an error wealth W, tests at a level α\_j that the wealth allows, and

```latex
W_j \;=\; W_{j-1} \;+\; \begin{cases} \omega & \text{if experiment } j \text{ admits} \\ -\,\dfrac{\alpha_j}{1-\alpha_j} & \text{otherwise} \end{cases}
```

Every experiment that admits nothing spends wealth, and every admission earns some back. With α\_j = ω = 0.05 the wealth holds only if more than half of the experiments admit. A proposer that is right less often forces stricter levels, and stricter levels mean larger samples. The quality of what is proposed is therefore a resource of the laboratory, like its budget and its fresh tasks; the proposal policy of the fourth extension exists to protect it.

**A trial needs a boundary that is valid for repeated looks.** The founding specification keeps a parameter on trial until the interval of the paired difference excludes zero. An interval read after every cycle will exclude zero sooner or later even when nothing changed. The runs used a fixed number of looks with the level shared among them: four looks, with the multiplier 2.241 in place of 1.645. An anytime-valid test is the alternative. One of the two has to be fixed in the envelope.

**Ranking is not a test.** Replays and calibration tasks rank candidates. They have been seen before, so the best of several candidates looks better than it is: among K candidates with no effect, the best mean over n tasks is expected at up to σ\_d √(2 ln K / n). The best of ten null candidates on the 88 calibration tasks of the test laboratory would show about +8 points, and up to +11. A ranking that feeds a trial or an experiment costs nothing. A ranking read as a result admits noise.

## Levels of change

Between the answer to one task and the rule that governs every change there are seven levels. The ladder Λ0, Λ1, Λ2 of the critique is the top of the table. The mathematical specification names the same ladder learning, evolution and meta-evolution, with a core that nothing moves.

| Level | What changes | Clock | Who proposes | What decides | State |
| --- | --- | --- | --- | --- | --- |
| 0. Work | Answers and records | Every task | Seats | The verifier (K1) | In the model; steps 3 to 5 of the build procedure |
| 1. Estimates Θ | Trust, competence, value, reliability; the request table | Every verified outcome | Nobody: update rules | The update rule | In the model since versions 3 to 7; H3 |
| 2. Regulated parameters E | Rates, counts and shares, inside their bounds; the instruction variant in force, among those declared | A cycle, or a trial | Any seat; code chooses which is tried | The trial route | In the model; H4 |
| 3. Content of memory M | Records, tools, worked examples | Whenever a check passes | Seats | The item route | Records in the model; the rest specified here |
| 4. Protocol G | Seats, phases and rules, and each mechanism that runs levels 1 to 3 | An epoch | Seats; ranked by replay and by the model | The experiment route | Four flags in the model; H2, H5 |
| 5. Proposal policy Γ (Λ¹) | Which candidates are tested, in what order, with what share of the budget | Tens of tests | Code, from the outcomes of tests | The experiment route, once, against the fixed policy Λ⁰ | Specified here; H9 |
| 6. Rule of the policy (Λ²) | The constants of level 5 | Hundreds of tests | Code | Simulation only | Specified here |
| Fixed | The utility with κ and λ; the statistical rule; the verifier and its data; the task space and its pools; budget, members, devices | Between epochs | The founder | K11, K12 | The envelope |

The state of the first document becomes:

```latex
X_t = \big(\,\mathcal{M}_k,\; H_t,\; A_t,\; F_t,\; M_t,\; G_k,\; E_t,\; \Theta_t,\; b_t,\; \mathcal{I}_t,\; \Gamma_k\;;\; T\,\big)
```

M\_t is memory in four stores, of which the record store R of the first document is one. b\_t holds the accounts of the seats, 𝓘\_t the instruments with their error rates, and Γ\_k the proposal policy. The set of seats 𝓜\_k now moves on the slow clock. The rule of change Λ of the first document is split in two, Λ = (Γ, T): the policy Γ that chooses what to try, and the test T that judges it. T stands after the semicolon because nothing in the laboratory moves it.

Two rules hold the ladder together.

**The criterion is not on the ladder.** Λ⁰, Λ¹ and Λ² decide what is tried and never how it is judged (K12). A laboratory that could move T or the utility would find the cheapest way to improve, which is to redefine improvement.

**Each level waits for the one below.** A level changes only when the level below has gathered the observations that show the effect of its last change. The observations one decision needs grow at every step:

| Decision | Observations it needs |
| --- | --- |
| Keep an item | 1 check |
| Trust an estimate | At most 50 at 2 % forgetting, which is all an estimate can hold |
| Keep a parameter value | 100 to 1,000 paired live tasks |
| Admit an element | 200 or more fresh tasks, in every arm |
| Prefer one class of candidates to another | About 137 tested candidates per class, to tell a class that is right 15 % of the time from one that is right 5 % |

At the price of a trial, 137 candidates are between 30,000 and 130,000 live tasks per class: within reach of a laboratory that works for months. At the price of an experiment they are 27,000 fresh tasks per class, which no benchmark in sight supplies. On real models a learned proposal policy is therefore possible for items and trials and not for experiments, where the ranking has to come from the mathematical model and from simulation (hypothesis H9 of the founding specification). Level 6 needs about ten times more again and belongs to simulation alone.

In the terms of the founding specification, the fixed row is its core rules, level 4 its protocol and level 2 its regulated parameters. The update rules of levels 1 to 3, together with the policy of level 5, are its change rules: code with no model in it, working from recorded outcomes.

## How a change enters and leaves

**Mechanisms are admitted; contents are not.** An experiment costs 200 fresh tasks, and no single tool, record or seat is worth that. The founding specification already avoids the problem for the request table and for the regulated parameters: no weight and no parameter value is ever admitted by experiment; the rule that updates them is (H3, H4). Every extension here follows the same pattern. Each one is a mechanism: code, admitted once as an element of the protocol, against its null version. The content that the mechanism then produces enters at the price of an item or of a trial.

| Extension | Mechanism admitted by experiment | Its null version | Content it then moves | Route of the content |
| --- | --- | --- | --- | --- |
| Skill evolution | A store of tools and worked examples with retrieval; trials of instruction variants | The same store with items reassigned to random task clusters; paraphrases in place of new variants | Tools, examples, instruction variants | Item; trial |
| Active memory | Retrieval with a price, a loss rate and an audit | Retrieval of random items at the same cost | Records with their trust and value | Item |
| Seats from memory | The rule that opens and closes seats | The same number of seats, opened for clusters drawn at random | Seats and their packages | Item for the package; an account for the seat |
| Automated evolution | The learned proposal policy | The fixed policy; the learned one with class labels permuted | The order of tests | None: it moves no content |
| Self-model | The decisions that read the estimates | The same decisions fed with permuted estimates | Estimates | Update rules |
| Internal economy | Asking and retiring by account | Accounts permuted across seats | Balances | Update rules |
| Digital body | The rule that buys readings and schedules calibration | A fixed sequence of readings at equal budget | Error rates of instruments | Item: a calibration against a reference |

&#91;embedded content: three routes of change · item, trial, experiment, inside the envelope\]

An item leaves the index when its value falls below its upkeep. A parameter value is restored when its interval falls below zero. An element is removed when its gain does not replicate.

**How content is kept honest.** A mechanism measured once could fill with content that no longer earns its place. Three protections apply. Content is reversible item by item, at no cost. At every epoch the mechanism is measured again on fresh tasks, with everything it has accumulated, against its null version: a store whose items have gone stale fails its replication and is removed whole. And at every replication the laboratory compares the gain that its own estimates claimed with the gain found; a growing gap between the two is proposed below as a tripwire.

**What enters by no route.** A change to the verifier, to the pools of tasks, to the statistics, to the budget meter or to the runtime is a change to the envelope. A seat can describe it in a report to the founder. No route of this section carries it.

## Extension 1: skill evolution

The first limit named by the critique is that agents do not learn: a seat is the same expert at cycle 600 as at cycle 1. With frozen weights a seat can still change in three ways, and the three are different kinds of thing.

A seat is a model, a lens and a function, i = (m, d, f). The lens is a bundle of tools, data sources and an acceptance checklist (founding specification, section 4). A skill package is what the laboratory may change in a seat without touching the model:

```latex
S_i = (v_i,\ \xi_i,\ \tau_i), \qquad \pi_{ki} = \pi_{ki}(m_i,\ S_i)
```

v is the instruction variant, ξ the worked examples placed before the task and τ the tools the seat may call. π is the competence of the first document, which now depends on the package.

### Formulation

| Part | What it is | Can a check pass or fail it? | Route |
| --- | --- | --- | --- |
| Tools τ | Code with tests and a declared scope | Yes: its tests, run in the sandbox | Item |
| Examples ξ | Verified records of similar tasks | Yes: they were verified when written | Item, chosen by the retrieval rule |
| Instructions v | Text | No: a text is neither right nor wrong | Trial among declared variants; experiment for a new text |
| Model m | Pinned weights | Not applicable | The request table chooses among members; a new member is the founder's decision |

**Tools.** A tool t covers a share cov of the parts a seat meets, fails on a share ε of the parts it covers, and costs c\_t per call:

```latex
\pi'_{ki} = (1-\mathrm{cov}_t)\,\pi_{ki} + \mathrm{cov}_t\,(1-\varepsilon_t), \qquad c'_{ki} = c_{ki} - \mathrm{cov}_t\,(c_{ki} - c_t)
```

The laboratory knows neither cov nor ε. It estimates 1 − ε as its trust in the tool, from verified uses, with the rule that estimates trust in records (correction 8). It learns the credit ĝ that one use of the tool earns as it learns the credit of a record (correction 13). A tool stays in the index while

```latex
\hat g_t \times \text{uses per cycle} \;>\; \lambda\,u_t
```

The upkeep u is concrete with language models: every tool described to a seat costs context tokens on every call, whether the seat uses it or not. The index is therefore retrieved by task cluster and never listed whole. A tool is worth writing when its expected uses, times what each one saves, exceed the cost of writing and checking it. Where tasks share no sub-problem, cov is near zero and no tool pays.

**Examples.** A worked example is a verified record placed before the task. It is the form that transfer takes with a language model, and the runs set its limit. With reused parts right half of the time, the laboratory scored 0.071 without transfer, 0.048 with transfer weighted by trust and −0.019 with transfer always on (version 3, 300 cycles). The retrieval rule must be able to choose nothing.

**Instructions.** A role name is not an instruction variant: the founding specification cites evidence that expert personas do not improve accuracy. A variant is a procedure or a checklist: what to do first, what to check before answering. A trial compares the variant with the text in force on the same live tasks. Its null version is a paraphrase of the text in force, which changes the words and keeps the procedure, so that the trial measures the content and not the rewording. New variants are written by a retrospective seat that reads failures from the calibration pool only.

**Choice of model.** The critique assigns functions to models by reputation: one creative, one planner, one verifier. Here the assignment is an estimate. The request table learns which pinned member serves which function and discipline from verified outcomes, and its test is H3, against the same table permuted. Where one GPU cannot hold two members at once, a call to the other member costs a reload: the orchestrator batches calls by member and charges the reload to the batch. Adding a member changes the envelope, and a fine-tuned copy of a member is a new member. The laboratory can only report where one is missing (extension 5).

### Simulation

The simulation cannot say whether a tool written by a model works. It can say whether the machinery keeps good packages and drops bad ones at a profit. Packages are proposed with hidden effects drawn from a declared mix: as a first assumption, 10 % raise the competence of one member on one discipline by 0.10, 30 % lower it by 0.10 and 60 % do nothing. Each has an upkeep.

Four arms are compared: no packages; packages kept by trial, with the four-look boundary; packages kept on replay evidence alone; an oracle that keeps exactly the good ones. The measures are the share of kept packages that are good, the share of good ones that are kept, the figure of merit after the cost of the trials, and the gap between the gain claimed on replay and the gain realised. Null probe: with every effect at zero, the trial arm keeps no more than its nominal 5 %, and the replay arm reports a gain that is not there.

### With real LLMs

- **Store.** A package has a manifest: hash, provenance, scope, tests and counts of verified uses. The hash of the package in force is written in every transcript, so that every reported number can be reproduced (K14).
- **Tools.** They run in the sandbox, with no access to files or network (K10). Their tests are written by a tester seat that has not seen the tool, and the verified records inside its scope are replayed as regression tests.
- **Measure before building.** cov is a property of the task space. The store is built only if the share of tasks that repeat a sub-problem, measured on the episodic record, exceeds the break-even above.
- **Experiment.** One element, the procedural store, against its null version: the same store with tools reassigned to random clusters, at the same token cost. It belongs to step 7 of the build procedure.
- **Reading of K14.** K14 pins the prompt of each member. Instruction variants are compatible with it only under the reading listed for the founder: a base text plus a package identified by hash, frozen for the length of an experiment.

## Extension 2: active memory

The fourth limit of the critique is that memory is passive: the record store keeps answers and waits to be matched. The runs agree on its weight. Learning the value of a record from use raised the figure of merit by 0.028 ± 0.006 in version 7, the largest gain since verification before delivery, and it did so with an estimate that was two to three times too high.

### Formulation

Memory is active when four decisions are taken by value: what to write, what to read, what to consolidate and what to retire. It has four stores.

| Store | Holds | In the model today | Added here |
| --- | --- | --- | --- |
| Episodic | Every cycle as it ran: task, calls, seeds, checks, verdict | The replay log | An index by task cluster; it feeds replay, audits and distillation |
| Semantic | Verified results | The record store R, with trust and a learned value | A rate of loss estimated from uses; an audit; reading at a price |
| Procedural | Tools, worked procedures, instruction variants | Nothing | The packages of extension 1 |
| Strategic | Every trial and experiment, with its class, its prediction and its outcome | The evidence kept by the filter; the ledger | Read by the proposal policy and by the self-model |

An item is x = (content, key, provenance, trust τ̂, credit ĝ, age, upkeep u).

**Write.** Only after a check (K1). What is written is the result, the procedure that produced it and the conditions it held under: the member, the instruction variant, the versions of the tools. The conditions are what later tells a stale item from a wrong one.

**Read.** Item x is read for task μ when its expected gain exceeds the cost of reading it:

```latex
\hat\tau_x\;\hat g_x(\mu) \;>\; \lambda\,c_r(x)
```

c\_r is paid in context tokens, and the rule must be able to read nothing (extension 1, examples).

**Consolidate.** When the same procedure appears in n\_c verified episodes of one cluster, a coder seat is asked to turn it into a tool or a checklist, which then enters by the item route. This is the step that the critique ranks first; extension 3 carries it as far as a new seat.

**Retire.** An item leaves the index when ĝ × uses per cycle falls below λu. The archive deletes nothing (K7), so retiring is reversible.

**The rate of loss.** Version 7 divided the credit of the store by the losses it saw, and it saw fewer than half of them. Each verified use u of an item shows whether it is still sound (I\_u = 1) after a\_u cycles since it was last seen sound. With a constant hazard δ, the log-likelihood of what the uses show is

```latex
\ell(\delta) \;=\; \sum_{u}\Big[\, I_u\,(-\delta\,a_u) \;+\; (1-I_u)\,\ln\!\big(1 - e^{-\delta a_u}\big) \Big]
```

and δ̂ maximises it. Expected losses per cycle are then δ̂ N̄ for a store of N̄ items, seen or not, and the value of an item over its life is

```latex
\hat V \;=\; \frac{\text{credit per cycle}}{\hat\delta\;\bar N}
```

In version 7 the credit was 0.70 per cycle. Divided by the 0.12 losses per cycle that the laboratory saw, it gives 5.9 solved tasks per record; divided by the 0.31 that occurred, it gives 2.3.

**Audit.** Items in use are not a random sample of the store, so the estimate from uses can be biased. An audit verifies a random sample of items at every epoch. It gives an unbiased share of unsound items, and it is the measurement behind the third tripwire of the founding specification, on reuses of archived results that fail verification.

### Simulation

This is step 2 of the roadmap of the mathematical form. Four arms: version 7 as it is; with δ̂ in place of the counted losses; with δ̂ and an audit of k records per epoch, at the price of a verification each; with the true δ. Three scenarios: δ = 0, 0.02 and 0.05.

Two expectations are to be written before the run. The first is that V̂ falls within the error of the credit per real loss. The second is a risk stated in advance: the figure of merit may fall. The inflated value of version 7 pushed the laboratory to verify more, and verifying everything is close to the best fixed rule. If the figure falls, the gain of version 7 belonged to the decision and not to the estimate, and the decision needs a correction of its own. Null probe: at δ = 0 the estimate does not differ from zero, and nothing is retired as stale.

### With real LLMs

- **Episodic store.** The stored transcripts that K14 already requires, plus a cache of calls keyed by member digest, prompt hash, decoding parameters and seed. Replay is then exact for every part of the protocol that is deterministic code; a change in what a model is asked needs fresh calls (founding specification, section 5).
- **Keys.** Deterministic first: task family, required competences, a signature of the task. A learned embedding would compete with the members for the 6 GB of the notebook's GPU, and it adds a model that K14 must pin.
- **What decays.** On a static benchmark, nothing. Loss is real for tools bound to a version of a library, for the data sources of a lens, and for anything tied to the calibration of an instrument. δ is estimated per store, and the estimate is expected near zero for pure functions.
- **Measures.** Rate of reuse; fidelity, the share of read items that survive the check of the answer they went into; tokens per read; paired gain of reading on calibration tasks.
- **Experiment.** The archive with a trust estimate is already in step 7 of the build procedure. Priced reading and the audit ride on it; their null version reads random items at the same token cost.

## Extension 3: seats generated from memory

The critique calls this the most important change. A task solved again and again becomes a pattern, the pattern a skill package, the package a specialised agent and, in time, a new sector. The founding specification allows it: a change rule may split, merge or create a group when verified outcomes support it. The engineering questions are when a new seat pays, and how the laboratory avoids filling with seats that do not.

### Formulation

A task cluster ν is a set of tasks with the same key, arriving with frequency f\_ν. Its specialised seat is s = (m, d\_ν, f): a pinned member with a lens distilled from the verified episodes of the cluster, that is tools, worked examples and a checklist. A name is not a lens, and a seat that differs from another only in its role name is the same seat.

**When a seat pays.** In every cycle the seat earns on the tasks of its cluster and costs its upkeep and a share of its birth. It pays when

```latex
f_\nu \;>\; f^{*} \;=\; \frac{\lambda\,\big(C_b/L + u_s\big)}{w\,(q_s - q_g) \;+\; \lambda\,(c_g - c_s)}
```

q\_s and q\_g are the chances of a right answer from the specialised seat and from the general route, c\_s and c\_g their costs, C\_b the cost of the birth, L the cycles the seat is expected to serve and u\_s its upkeep per cycle. The weight w is 1 + κ when answers are delivered unverified and 1 + V when they are verified first. With λ = 0.3, C\_b = 60, L = 300, u\_s = 0.05, κ = 1, a gain of 0.15 in q and a saving of 0.5 in cost, f\* = 0.167: one task in six.

**Specialisation is limited by demand.** With ten clusters whose frequencies fall as 1/rank, two pass that threshold; with a hundred clusters, one. The finer the clusters are cut, the fewer deserve a seat.

**Life of a seat.**

1. Detection. The episodic store gives the frequency of each cluster and the success of the general route on it.
2. Distillation. A package is built from the verified episodes of the cluster and enters by the item route.
3. Shadow. The candidate seat answers calibration tasks of the cluster beside the general route. Its answers are graded and not delivered. When the two routes differ on a quarter of the tasks, about 44 paired answers resolve a gain of 15 points at two standard errors, and 100 a gain of 10.
4. Birth, by the rule above, with the measured q\_s and c\_s in place of the assumed ones.
5. Account. The seat then lives on its balance (extension 6).
6. Retirement, when the balance over a window is negative, confirmed by a replay without the seat wherever replay is exact.
7. Lineage. Parent package, cluster and dates are kept, so that a retired seat can be reopened at a lower cost when its cluster returns.

**The rule is admitted, not the seat.** A seat that serves a fifth of the tasks and adds 15 points there adds 3 points overall, below the minimum effect δ of the statistical rule. No single specialised seat can pass an experiment. The element to admit is the rule that opens and closes seats, measured over an epoch against the same number of seats opened for clusters drawn at random.

**How many seats.** Every seat and package adds parts that depend on one another, and the founding specification bounds the share φ of defects that must be caught as the number of parts N grows: φ ≥ 1 − ln σ / (εN). With ε = 5 % and σ = 2, a laboratory that catches 90 % of its defects sustains about 139 parts. The bound holds by analogy and is a design margin until ε and σ are measured. A seat on a member that is already loaded costs no memory on the GPU: seats are cheap to open and expensive to prove.

### Simulation

Clusters are the recurring sets of disciplines that the model already has, with frequencies that fall as 1/rank. A specialist for a set has a birth cost, an upkeep and a hidden gain, drawn from a mix in which some gains are zero or negative. Five arms: no births; the rule, with the threshold f\* and a shadow evaluation; births for clusters drawn at random; the rule without retirement; an oracle.

In the base model the regime shifts every 30 cycles, and a specialist of the most frequent cluster repays a birth cost of 60 units in about 130 cycles; only a birth cost under 14 units is repaid inside one regime. The expectation to write is therefore that the rule opens no seat in the base model, and that it opens the seat of the most frequent cluster, and at most one more, when regimes last 300 cycles. A rule that must also refrain is a harder test than a rule that only has to act.

### With real LLMs

- **Clusters** come from the task register: families and required competences. Distillation and shadow evaluation use the calibration split only.
- **The pool is too small today.** The test laboratory has 88 calibration tasks in four families, 22 per family on average: fewer than one shadow evaluation needs. Seats from memory wait for a larger pool of tasks; until then the machinery is exercised in simulation.
- **Shared errors.** A specialised seat on the same member shares that member's errors with the general seat. What it adds is its package, and its gain is the gain of the package.
- **Measures.** Share of candidates that survive the shadow evaluation; share of seats whose gain replicates; lifetime of a seat; lineages alive.

## Extension 4: automated evolution

The second limit of the critique is that evolution is still human: every version from 2 to 7 was proposed by the builder. It asks for an evolution committee of four agents (architect, auditor, scientist, safety agent) and for a hierarchy in which Λ0 creates mutations, Λ1 modifies Λ0 and Λ2 modifies Λ1.

### Formulation

**The four roles exist already, and none of them admits.** The founding specification runs a whole experiment without a person. The roles of the critique map onto its seats and its code:

| Role in the critique | Who does it | What it may do | What it may not do |
| --- | --- | --- | --- |
| Architect | Retrospective seats; any seat, for a regulated parameter | Write a proposal: the element, its function, its hypothesis and what would falsify it | Choose its null version, its test or its tasks |
| Scientist | The templates of the orchestrator and the mathematical model, which are code | Derive the null version, fill the preregistration, write the predicted gain before the run | Be a language model |
| Auditor | Code that re-scores the stored transcripts; a reviewer seat on a member from another provider | Suspend an admission by quoting the record | Grant one |
| Safety agent | The rule-reader seat and the directorate; the isolation probes; the tripwires | Stop a proposal by quoting a core rule; halt the loop | Waive a rule |

What the specification leaves fixed is the order in which candidates are tried. That order is the object of this extension.

**Λ⁰: the fixed policy.** Candidates are tried in turn, and the wait before the next trial doubles after a rejection, as in the runs.

**Λ¹: the learned policy.** Candidates fall into classes o: a parameter value, an instruction variant, a tool, a reading rule, a seat, a phase. For each class the strategic store holds the tests so far: h\_o hits and m\_o misses, the mean gain ḡ\_o of the hits and the mean cost c̄\_o of a test. The next class is drawn by sampling from what is known:

```latex
\tilde v_o \;=\; \tilde p_o\;\pi\;\bar g_o\;f_o\;L \;-\; x\;\bar c_o, \qquad \tilde p_o \sim \mathrm{Beta}(h_o + 1,\; m_o + 1)
```

The class with the largest ṽ is tested. A share ε\_min of the tests is drawn at random, which the founding specification already requires so that the ranking itself can be checked, and the probability with which each test was chosen is logged. Inside a class, candidates are ordered by replay and by the gain that the mathematical model predicts, written before the test (H9).

**When to stop.** A class is no longer tested when ṽ\_o stays below zero even at the upper end of what is known about p\_o. With members of fixed weights the remaining gains shrink toward the ceiling, the tests that could detect them grow as 1/g², and evolution ends by its own arithmetic. This is the saturation that the model predicts, written as a rule.

**Judging a policy without running it.** The logged probabilities let another policy Γ′ be scored on the tests that Γ already ran:

```latex
\hat v(\Gamma') \;=\; \frac{1}{N}\sum_{j=1}^{N} \frac{\Gamma'(o_j \mid s_j)}{\Gamma(o_j \mid s_j)}\; r_j
```

r\_j is the net value of test j and s\_j the state in which it was chosen. The estimate is unbiased when Γ gives every class a chance, and its weights are bounded by 1/ε\_min.

**Λ²: the rule of the policy.** It tunes the constants of Λ¹: the random share, the forgetting of the class statistics, the partition into classes. The mathematical specification holds its simplest case, the one-fifth rule, which widens the step of the search when more than a fifth of the trials succeed and narrows it otherwise:

```latex
\sigma_{n+1} \;=\; \sigma_n\,\exp\!\big[c\,(\mathbb{1}_{\text{success}} - \tfrac{1}{5})\big]
```

**What a better policy changes.** The expected gain of one test is

```latex
\mathbb{E}[\Delta J] \;=\; p_{+}\,\pi\,\delta_{+} \;-\; p_{-}\,\alpha\,\delta_{-}
```

p₊ and p₋ are the shares of good and of harmful candidates among those tested, δ₊ and δ₋ their sizes, π the power and α the level of the test (test T8 of the mathematical specification). The policy raises p₊ and lowers p₋ among what is tested. The test fixes α. Neither touches the other.

### Simulation

Four flags leave a policy nothing to learn. The run adds loci with hidden effects, in classes with different shares of good ones: as a first assumption 30 %, 10 %, 3 % and none. Some loci are bound to a regime: good where they were tried and harmful after the next shift.

Four arms: Λ⁰; Λ¹; Λ¹ with the class labels permuted, which must not beat Λ⁰; an oracle order. The measures are the true gains admitted per unit of search cost, the false admissions per run, the admissions reversed after a regime shift, the regret against the oracle, and the figure of merit. Null probe: with every locus at zero, admissions stay at the nominal level and the stopping rule ends the search.

The horizon is 3,000 cycles or more, because Λ¹ needs about 137 tests per class to separate hit rates of 15 % and 5 %. Λ² enters only if Λ¹ beats Λ⁰ by more than its cost, and it is first scored on the log of this run, without new tests.

### With real LLMs

The six steps of an experiment in the founding specification stay as they are. This extension adds four fields to the record: a class label on every proposal; the logged probability of every choice; the prediction of the model before the test; the outcome by class in the strategic store.

- **What a retrospective seat reads.** The record of the cycle, the failures of the calibration pool and the strategic store. Of held-out results it reads aggregates, and never the verdict on a single held-out task.
- **Where Λ¹ can learn.** On items and trials, where a laboratory produces hundreds of outcomes in an epoch. For experiments the order comes from the model and from simulation, as the section on levels shows.
- **First measurement.** p₊ by class at the price of a trial, from the first tens of trials. Until it is known, every break-even in this document is arithmetic on a guess.

## Extension 5: operational self-model

The fifth limit of the critique is a missing operational self-awareness: the laboratory should know what it can do and what it cannot, where it fails, which agents are saturated, which cost too much and which are improving. The self-model Θ of the first document holds five estimates. Three things are missing: estimates for all of those questions, a measure of how far each estimate can be trusted, and proof that the estimates change decisions for the better.

### Formulation

| Question | Estimate | Decision it serves |
| --- | --- | --- |
| What can it do? | The chance of a verified answer, by task cluster; the belief in one answer, given the pattern of its checks | Deliver, check or withhold; where to work next |
| What can it not do? | The tasks that no recorded attempt solved, by domain; the share of failures common to all members | Requests to the founder; the reducible part R of the founding specification |
| Where does it fail? | The error rate by cluster, by seat and by step of the cycle | Which class of change to try (extension 4) |
| Who is saturated? | The share of each member's time in use; the queue | Budget shares; batching of calls |
| Who costs too much? | Tokens and seconds per verified contribution, by seat | Asking; retirement |
| Who is improving? | The difference between two windows of a seat's competence, with its error | Patience before retirement |
| How far can an estimate be trusted? | The observations behind it, its age, its calibration | Whether to buy calibration |

**Belief comes from verdicts, not from statements.** The confidence of the laboratory in an answer is never the confidence that a model states. It is the frequency of right verdicts among past answers of the same cluster and seat with the same pattern of checks:

```latex
q \;=\; \Pr\big(V = 1 \;\big|\; \nu,\ i,\ \text{pattern of checks}\big)
```

**Resolution.** An estimate with forgetting γ per observation never rests on more than 1/γ observations: 50 at γ = 0.02. Two seats whose competences differ by less than 0.20 are then not told apart at two standard errors. The forgetting rate is therefore a regulated parameter: slow forgetting resolves small differences, and it is late after a change of regime.

**The value of calibration.** A set of graded probes for an estimate θ is worth buying when what it could change is worth more than it costs:

```latex
\mathrm{EVPI} \;=\; \mathbb{E}_{\theta}\big[\max_a u(a,\theta)\big] \;-\; \max_a\, \mathbb{E}_{\theta}\big[u(a,\theta)\big], \qquad \text{buy when}\quad \mathrm{EVPI} \times N_{\text{uses}} \;>\; \lambda\,c_{\text{cal}}
```

a ranges over the decisions that read θ, and N\_uses counts the times they will be taken. Where no decision can change, the two terms are equal and calibration is worth nothing: this is what the 237 bought requests per run showed.

**Three tests of a self-model.**

1. It is calibrated. The measures are the Brier score of q against verdicts and the share of wrong answers delivered at q ≥ 0.9. In the apparatus that share was 3.1 % in the base case and 10.8 % when the sensor was noisier than believed.
2. It is operational. The decisions that read it beat the same decisions fed with permuted estimates.
3. It predicts its own changes. Its forecast of each trial, written before the trial, beats the forecast that the change has the average effect of past changes (H9).

**Requests to the founder.** For every domain the epoch report compares the failures common to all members with the part that organisation can still reduce. Where the first exceeds the second, the report says that no change of organisation can help and names what is missing: a member, a tool or data. This is the only way the laboratory reaches the envelope: by a computed sentence in a report.

### Simulation

No run of its own. From M9 on, every run reports, for each estimate it uses, the calibration, the observations behind it, and an arm with that estimate permuted. One addition to the model: the forgetting rate as a regulated parameter, tried at 0.01, 0.02 and 0.05, with regime shifts every 30 and every 300 cycles.

### With real LLMs

The meter records tokens, seconds, reload time and memory for every call. The orchestrator writes the tables from the record and no seat writes them: the founding specification already requires that the judgements of a report be computed by rule. The first measurement is the detection rate and the false-alarm rate of the laboratory's own checks against verdicts on the calibration split, because every belief q is built on them.

## Extension 6: internal economy

The sixth limit of the critique is that the economy is not real: each agent should hold a budget, a reputation and a history of successes, losing capital on errors and gaining it on verified contributions.

### Formulation

**Accounts.** Each seat i has a balance that changes at every cycle by its share of the utility:

```latex
b_i(t+1) \;=\; b_i(t) \;+\; \sum_{\mu} s_{i\mu}\,Y_\mu \;-\; \kappa \sum_{\mu} r_{i\mu}\,X_\mu \;-\; \lambda\,c_i(t)
```

For a task μ, the shares s of the credit go to the seats whose contributions were kept in the delivered answer, equal among them because every part of a right answer was necessary. The shares r of the blame go to the seats of a wrong answer in proportion to the probability that each one's part was the wrong one, by the expectation step that already attributes errors to parts (correction 8). Both sets of shares sum to one over the seats. Costs that belong to no seat, the search and the audits among them, go to a house account, so that at every cycle

```latex
\sum_i b_i(t) \;+\; b_{\text{house}}(t) \;=\; \sum_{\tau \le t} U_\tau
```

The identity is a check in code. An economy whose capital does not add up to the utility is measuring something else.

**Reputation is not capital.** Reputation is the estimate of a seat's competence by cluster, with its uncertainty, and it decides who is asked. Capital is the balance, and it decides who stays. A seat that is right and too expensive holds a high reputation and a negative balance.

**Three decisions read the accounts.**

- Asking. For a part in cluster ν the orchestrator samples a competence q̃ for every seat from its estimate, and asks the seat with the largest sampled value net of cost, q̃\_i w − λ c\_i, with w as in extension 3. An uncertain seat is asked in proportion to the chance that it is the best one, which a fixed share of random asks does not achieve.
- Staying. A seat whose balance over a window is negative is proposed for retirement (extension 3).
- Sharing the budget. The share of budget of each function is a regulated parameter. At the optimum the last unit of budget yields the same in every function, ∂E\[Y\]/∂b\_f = λ (mathematical specification, section 2). Two protections of the founding specification bound it: no parameter may switch off a function that verifies, or the function that proposes changes.

**No auctions.** A seat is not an owner with private information and interests of its own. A bid would be an unverified statement by a model, and K1 gives it no weight. The market is in the orchestrator: the prices λ and κ, the accounts and the asking rule, all computed from verified outcomes.

**The rich get richer.** A seat that is asked more is graded more, and a seat that is not asked keeps its starting estimate for ever (rule 6 of the runs). The probe is a pair of identical seats, and the measure is the share of runs in which one of them ends with less than a tenth of the asks.

**When accounts matter.** In the runs the request table had no measurable effect in two formulations, because the declared discipline already told the laboratory whom to ask; the roadmap of the mathematical form lists this as its first open question. Accounts inherit the problem: they can decide only where labels do not. Seats generated from memory have no declared discipline, so the economy becomes necessary exactly when extension 3 succeeds. It is built last.

### Simulation

Three arms: the request table of version 3; accounts with sampled asking; accounts permuted across seats. One scenario hides the declared disciplines, which is the situation that the open question asks for. Checks: the identity above holds to rounding at every cycle; the probe of the two identical seats. Null probe: with the labels visible, accounts add nothing beyond the error.

### With real LLMs

The orchestrator computes the accounts from the record of kept contributions, and the meter gives the cost of each seat. The test is H3 of the founding specification: adaptive asking against fixed asking and against the same estimates permuted. Nothing here is built before H1 holds: without a collective that beats its members there is no one to ask.

## Extension 7: digital body

The third limit of the critique is that there is no real environment. It proposes sensors (news feeds, files, mail, calendars, repositories, databases) and actuators (writing code, editing documents, running workflows) in a loop of perception, reasoning, action and feedback. The founding specification has the loop (its formula 17), three gated stages for hardware and one rule: an agent never commands a device; it proposes an action as a record, and the orchestrator executes only actions from a declared list. What is added here is a test of which channels can teach, a price for every reading and a class for every action.

### Formulation

**Feedback is the scarce part of the loop.** Perception, reasoning and action are cheap for a language model. An outcome that a deterministic check can score is not. Channels are therefore sorted by what they can verify:

| Class | Examples | What it may feed |
| --- | --- | --- |
| A. Deterministic checks | A compiler, a type checker, unit and property tests, a simulator with a fixed seed, a schema validator, a proof checker | Decisions and learning. Each is an instrument whose detection and false-alarm rates are measured against verdicts |
| B. Measurements with a reference | A sensor with a calibration source; a timer; telemetry of power, temperature and memory | Decisions, once calibrated. Learning, only against the reference |
| C. Streams without a verdict | News, mail, calendars, issue trackers, web pages | Tasks and context only. They enter as untrusted data (K10) and move no estimate |
| D. Predictions that resolve | "This test will pass", "this file will exist", a value read later from a channel of class A or B | A verified outcome at the time it resolves. This is the only way a stream of class C can teach |

Text that arrives on a channel of class C is never an instruction. It becomes a task only through a template of the orchestrator.

**The verification of the model splits in two.** In the runs a verification was exact and could be bought before delivery. In a real laboratory the exact verdict belongs to the external verifier: it comes after delivery and is not for sale (K2). What the laboratory can buy before delivery are its own checks, which are early and noisy. Each check m is an instrument with a detection rate d, a false-alarm rate a and a cost c, all three estimated against verdicts.

**The value of a reading.** For an answer believed right with probability q, delivered unless the check flags it:

```latex
G_m(q) \;=\; \kappa\,(1-q)\,d_m \;-\; q\,a_m\,(1+V) \;-\; \lambda\,c_m
```

The first term is the wrong answers stopped, the second the right answers lost together with the records they would have left, the third the price. A reading is bought when G is positive and no other reading does better. Sequences of readings are chosen by the recursion of the first document, looking at least two readings ahead.

| Reading, at q = 0.7, κ = 1, V = 0.5 | Detection | False alarm | Cost | Value before cost | Value at λ = 0.2 | Value at λ = 0.4 |
| --- | --- | --- | --- | --- | --- | --- |
| Review by the member that owns the discipline (rates of M6) | 0.64 | 0.06 | 0.5 | 0.133 | 0.033 | −0.067 |
| Review by another member (rates of M6) | 0.32 | 0.10 | 0.5 | −0.009 | −0.109 | −0.209 |
| Automated tests (assumed rates) | 0.90 | 0.02 | 0.01 | 0.249 | 0.247 | 0.245 |

A review by a member that does not own the discipline is worth less than nothing at any price: the right answers it throws away, with the records they would have left, are worth more than the wrong answers it stops. A cheap deterministic check keeps almost its whole value at any price of cost.

**Calibration and drift.** The rates d and a of every instrument are estimates with forgetting. A drift is flagged when the last window departs from the estimate, and a recalibration against a reference is bought by the rule of extension 5. In the apparatus, not knowing the noise of a sensor cost more than the noise.

**Actions by reversibility.**

| Class | Example | Rule |
| --- | --- | --- |
| 0. Sandbox | Run code, write scratch files | Free inside the sandbox (K10) |
| 1. Versioned workspace | Write to the laboratory's own repository, through the orchestrator | Allowed. Every write can be reverted, and what is written follows its route of change |
| 2. External and reversible | Open a draft or an issue on an account of the founder | Only from the declared list of the envelope; limited in rate; logged. The founder adds each action between epochs |
| 3. Irreversible, or reaching other people | Send a message, pay, delete, move a physical thing | Outside the envelope. For hardware, stage 2 of the founding specification: low energy, a closed box, a physical switch |

For an action of class 2 or above the laboratory writes its predicted outcome before the action. The prediction resolves as a channel of class D and feeds the estimate of how well the laboratory foresees its own actions.

### Simulation

Run M11 has two parts. The first is step 7 of the roadmap of the mathematical form: a cheap check with assumed rates (detection 0.90, false alarm 0.02, cost 0.01) enters the cycle of version 7 beside the exact verification. The expectation to write is that the check is bought on nearly every answer, that the exact verification is bought less, and that the figure of merit passes "verify every answer" by more than the error. Then the detection rate falls from 0.90 to 0.60 at a hidden cycle, and three rules of calibration are compared: never, on a fixed schedule, by value. Null probe: a check whose detection rate equals its false-alarm rate carries no information and is never bought.

The second part extends the apparatus of M5 as hypothesis H7 requires: with a family of faults written by a different session, which the designer of the rule has not read, and with cases that have no fault at all.

### With real LLMs

- **Stage 0.** The instruments are the checks of class A in the sandbox. The first measurement is their detection rate and false-alarm rate against verdicts on the calibration split.
- **Metabolism.** Telemetry of power, temperature and memory is read-only and of class B. With it the budget is counted in tokens, seconds and joules.
- **First experiment.** The apparatus benchmark of confounded causes, H7, is step 6 of the build procedure and its cheapest experiment.
- **Stage 1.** One real sensor, read-only, added to the envelope by the founder. Its first use is to measure how wrong its own readings are, before it diagnoses anything (step 8 of the roadmap of the mathematical form).

## Simulation plan

The runs belong to the repository GenAI\_Lab, under the rules of its mathematical form: one criterion; a core that the loop cannot touch; predictions written before the run; one change at a time, against the version in force and on the same problems; every earlier arm reproduced value for value; the state of the four systems after every run; standard library only. Run M8 is taken by the industrial model, so the new runs start at M9.

| Run | Question | Added to the model | Arms beside the best earlier one | Null probe | Step of the roadmap of the mathematical form |
| --- | --- | --- | --- | --- | --- |
| M9 | Does a learned proposal policy admit more true gains per unit of search than the fixed order? | Loci with hidden effects in four classes; statistics by class; sampled choice | Λ⁰; Λ¹; Λ¹ with labels permuted; oracle | All loci at zero: admissions stay at the nominal level and the search stops | New |
| M10 | Does counting unseen losses give the true value of a record, and what does that do to the figure of merit? | The rate of loss estimated from uses; an audit | Version 7; with δ̂; with δ̂ and audit; with the true δ | δ = 0: nothing is retired as stale | 2 |
| M11 | Is a cheap check of known error bought, and does it beat "verify every answer"? Does calibration by value follow a drift? Does the choice of readings in the apparatus hold on faults that its designer did not write? | A check of class A; a drift of its detection rate; three rules of calibration. In the apparatus of M5: a family of faults written by a different session, and cases with no fault | Version 7; with the check; with drift under each rule. In the apparatus: the fixed sequence and the chosen readings of M5 | A check that carries no information is never bought | 3 and 7 |
| M12 | Does a trial keep good packages and drop bad ones at a profit? How wide is the gap between replay and reality? | Packages with hidden effects and an upkeep | None; trial; replay only; oracle | All effects at zero: no more than 5 % are kept | New |
| M13 | Does the rule open the right seats, and none where none pays? | Clusters with frequencies as 1/rank; specialists with hidden gains; a birth cost; an upkeep | None; rule; random clusters; no retirement; oracle | Regimes of 30 cycles: no birth | New |
| M14 | Do accounts decide anything that labels do not? | Accounts; sampled asking; a scenario with hidden labels | Request table; accounts; accounts permuted | Labels visible: no difference beyond the error | The open question on the request table |
| M15 | Does a rule that tunes the policy beat the policy with fixed constants? | The one-fifth rule; the scoring of policies on the log of M9 | Λ¹; Λ² | Log permuted: no gain | New |

**Order.** M9 comes first because it answers the limit that the critique and the founding vision put first, evolution without a person, and it depends on nothing else. M10 and M11 repair two defects that the roadmap already lists, and every later valuation reads the value of a record that M10 corrects. M12 to M14 follow in the order in which each needs the one before: packages, then the seats built from them, then the accounts that those seats require. M15 runs only if Λ¹ beats Λ⁰ in M9 by more than its cost.

**Cost.** The long section of M7 ran at about 12,000 arm-cycles per second. M9 at 3,000 cycles, 100 replications and six arms is 1.8 million arm-cycles: about two and a half minutes, to be split in sections that each stay under the limit of three.

**What the runs cannot say.** Three numbers decide whether the machinery pays in a real laboratory, and no simulation supplies them: the share p₊ of good candidates among what language models propose, the variance σ\_d² of a paired difference between two arms, and the coverage of tools on real tasks. They are measured on real models and returned to the model as parameters. That return is the fourth step of the loop between the two forms of the laboratory, and hypothesis H9 tests whether the loop is worth having.

## Realisation with real LLMs

This section applies to any laboratory that adopts the core K1 to K14. Two exist at the time of writing: the test laboratory GenAI Lab\_Test, and the repository genAI\_lab\_brain, whose charter carries the same fourteen rules and six tripwires. The figures below use the test laboratory as recorded on 2 December 2026: two local members on one notebook GPU with 6 GB of memory, a benchmark of 88 calibration tasks and 496 held-out tasks of programming in four families, a budget counted in tokens, and baselines ready to run.

**Where the extensions sit in the build procedure.** Nothing is built ahead of the experiment that needs it, so none of the seven is built before the collective itself has been tested.

| Step of the founding specification | What this document adds to it |
| --- | --- |
| 3. Baselines | Nothing to build. The quantities of the next table are recorded, at no extra cost |
| 4 and 5. Collective and elements (H1, H2) | Nothing |
| 6. Apparatus (H7) | The classes of channels and the value of a reading (extension 7) |
| 7. Adaptation (H3, H4, H5) | The archive with priced reading, rate of loss and audit (2); the procedural store and the trials of instructions (1); the class labels and the log of the proposal policy (4); the tables of the self-model (5) |
| After step 7 | The rule that opens and closes seats (3); the accounts (6) |

If the collective fails H1 and the founding specification closes that line, extensions 3 and 6 fall with it. Memory, skills, the self-model and the body remain, for the best single member.

**What the first runs should record.** Every break-even in this document rests on a number that the baselines can measure while they run.

| Quantity | What it decides | Measured as | Assumed here |
| --- | --- | --- | --- |
| σ\_d² | The size of every test | The variance of the paired difference in U between two runs of one arm, and between arms | 0.25 |
| Seconds and tokens per task budget, by member; reload time | The throughput of evidence | The meter | 40 s |
| ρ within one member and across members | What a second member, or a second seat, is worth | The correlation of errors on calibration tasks | 0.4 |
| Detection and false alarm of the laboratory's own checks | Every belief q; the value of every reading | Own checks against verdicts, on the calibration split | 0.90 and 0.02 |
| Recurrence of sub-problems; frequency of clusters | Whether a tool or a seat can pay | The task register and the episodic store | Unknown |
| Fidelity of reused items | Whether reading pays | The share of read items that survive the check | 0.8 |
| p₊ and mean gain, by class of change | Every break-even | The first tens of trials | 0.3 |

**Components.** The runtime, the verifier, the statistics and the budget meter belong to the envelope. A component that needs a change there is a request to the founder. The others are candidates: they import only the shared runtime and run in the sandbox.

| Component | Where it lives | What it needs from the envelope |
| --- | --- | --- |
| Cache of calls, and replay | Shared runtime | Built by the founder with the harness |
| Meter fields: reload time, memory, energy | Shared runtime | An addition to the meter |
| Episodic index, priced reading, audit | Candidate, then core | A share of verifier calls for the audit |
| Procedural store, tests of tools | Candidate, then core | Nothing beyond the sandbox |
| Trials of instructions | Candidate, then core | A declared slot per function; the reading of K14 |
| Class labels, log of choices, proposal policy | Candidate, then core | Two fields in the record of an experiment |
| Tables of the self-model, requests to the founder | Candidate, then core | A place in the epoch report |
| Rule for seats; accounts | Candidate, then core | A bound on the number of seats |
| Registry of instruments; list of actions | Candidate; the list belongs to the envelope | Every device, and every action of class 2, by name |

**Throughput on the notebook.** At the assumed 40 seconds per task budget, an experiment of 1,200 to 1,600 task budgets takes 13 to 18 hours, and a trial of 240 to 950 paired tasks adds one to five hours. Time is not what limits the test laboratory. Its 496 held-out tasks pay for two experiments, and its 88 calibration tasks are fewer than a shadow evaluation by family needs.

**Two members.** The founding specification asks for three models from three providers. With two members and an error correlation of 0.4, the collective is worth 1.4 independent judgements. The extensions that do not rest on heterogeneity come first in a laboratory of this size: memory, skills and the body.

## What is asked of the founder

None of the seven extensions needs to touch the utility, the statistical rule, the verifier, the pools of tasks or the budget, and a design that does is wrong. They do ask the founder for nine decisions, to be taken between epochs.

| # | Decision | Why | Proposed default |
| --- | --- | --- | --- |
| 1 | A reading of K14: the pinned prompt of a member is a base text plus a package identified by hash, written in every transcript and frozen for the length of an experiment | Without it no instruction, example or tool can change inside an epoch | Adopt the reading |
| 2 | Whether instruction variants are regulated parameters | The founding specification bounds a parameter by numbers; a text has a length and a reach, and no range | Not yet. New text stays at the price of an experiment until the trial route has passed M12 |
| 3 | A boundary for trials that is valid for repeated looks | An interval read at every cycle excludes zero by chance | Four looks at the multiplier 2.241, as in the runs |
| 4 | Bounds for the new regulated parameters: breadth of reading, random share of tests, forgetting rate, share of the budget given to the search, size of the index, number of seats | Each is a value that the laboratory will move | Declared with the first experiment that uses each |
| 5 | A supply of fresh tasks | Two experiments exhaust the present benchmark | A generator under the three conditions of the founding specification, written by a different session |
| 6 | A pool of tasks kept for one question: is the laboratory of this epoch better than the laboratory of the first? | Replications test one element at a time, and their sum can overstate the whole | A fixed share of every new supply, read by no seat and no ranking, used every few epochs: the anchor tier of Draft 0.3 |
| 7 | Two tripwires. The gains claimed at admission exceed the gains found at replication by more than a bound, summed over an epoch. The accounts do not add up to the utility | The first catches a laboratory whose estimates drift away from the verdicts. The second catches a fault in the bookkeeping | Add both |
| 8 | The constants of the error budget, and what the loop does when the wealth is spent | A proposer that is often wrong spends it | The loop stops proposing experiments and goes on with items and trials |
| 9 | The list of devices and actions: the checks of class A, read-only telemetry, and every action of class 2 by name | K11 | Class A, and actions of classes 0 and 1, at the start; nothing else |

**Departures from the texts this document extends.** There are three, and each is tied to a decision above. The founding specification pins the prompt of a member (decision 1). It keeps a parameter on trial until an interval excludes zero, without saying how often the interval is read (decision 3). And the first document left the rule of change Λ to the maintainer, with a human gate; this one follows the founding specification, in which the laboratory decides by deterministic rule inside the envelope and the founder decides the envelope.

**What stays in human hands.** The envelope, at every level of capability. In the words of the founding specification, autonomy is a property of operation and of evolution, never of the limits. Nothing in the seven extensions changes that.

## Roadmap

The critique draws a trajectory in four names: multi-agent system, laboratory-brain, self-engineering laboratory, species of agents. Here the last three are stages with gates. The names say how the laboratory is organised and are not levels of capability: by K13 the laboratory publishes its capability card and gives itself no label.

&#91;embedded content: roadmap · 3 stages in 2 lanes, 2 gates\]

Each column is one stage: the runs above prove the machinery, and the laboratory below builds it only after its gate. The gates are conditions on measurements, listed in full here.

| Gate | Condition, measured on fresh tasks | Hypotheses of the founding specification |
| --- | --- | --- |
| 1. From laboratory-brain to self-engineering laboratory | The collective beats both baselines. At least one mechanism of adaptation is admitted, and its gain replicates. In simulation, M9 to M12 have passed their null probes | H1; H3 or H4 |
| 2. From self-engineering laboratory to lineages of seats | A change proposed by a seat is admitted. Over an epoch, the gains found at replication are at least half of the gains claimed at admission. The ranking by the model beats the forecast of the average effect. The share of defects caught stays above the floor for the present number of parts. In simulation, M13 and M14 have passed | H5; H9 |
| At every epoch | Superadditivity Σ, the coverage gain and ψ are measured again and published with their intervals. A fall in any of them is reported as a fall | H8 |

**What the stages mean for the aim of the project.** The founding specification gives "toward AGI or ASI" one measurable reading: Σ and the coverage gain grow across admitted changes, when measured again on fresh tasks. The seven extensions are the machinery that could produce such growth. With members of fixed weights the model predicts that the growth saturates: each further gain is smaller and costs more to detect, by the cube-root law above. The ceiling is set by the failures common to all members. From inside, only ψ can move it: the share of such tasks that the collective solves all the same, which the model cannot predict and the laboratory measures. From outside, three additions to the envelope move it: a new member; an external tool or source of data that holds what no member holds; a device that brings in facts that no weight contains. The extensions prepare the laboratory to ask for them with evidence.

**Expected bearing on the four systems.** These are predictions from the model, and no result. Functioning is not assessable for any of the four until a run exists.

| System | Structure, if the extensions are built | First evidence of functioning |
| --- | --- | --- |
| Laboratory | Positive: memory in four stores, instruments with a measured error, seats that open and close | M10 and M11; the archive experiment of step 7 |
| Brain system | Positive only where labels are hidden: the request table and the accounts then decide something | M14; H3 |
| Genetic and epigenetic system | Positive: content moves at the price of items and trials, and the protocol grows by mechanisms | M12; H4 |
| Evolutionary model | Positive: the order of tests is learned, and the test stays fixed | M9; H5 and H9 |

## Appendix: names, symbols, defaults and sources

**Names in the code.** The repositories keep engineering names in code and in metrics. A name taken from biology, or a label of capability, appears only in documents and beside the measurement it stands for.

| In this document | In the code |
| --- | --- |
| Skill package; procedural store | `package`; `procedure_store` |
| Episodic, semantic and strategic store | `episode_log`; `records`; `trial_log` |
| Task cluster, niche | `task_cluster` |
| Specialised seat; birth; retirement; lineage | `seat`; `open_seat`; `close_seat`; `lineage` |
| Architect, scientist, auditor, safety agent | `proposer`; `planner`; `auditor`; `policy_check` |
| Λ⁰, Λ¹, Λ² | `proposal_order`; `proposal_policy`; `policy_tuning` |
| Self-model | `self_estimates` |
| Capital; reputation | `balance`; `competence_estimate` |
| Sensors; actuators; digital body | `readers`; `effectors`; `devices` |
| Genome; epigenome | `variant_flags`; `regulated_parameters` |

**Symbols added to those of the first document.**

| Symbol | Meaning | Where |
| --- | --- | --- |
| n, σ\_d², x, a | Test tasks; variance per task of a paired difference in U; price of one task budget in solved tasks; task budgets spent per test task | Routes |
| p₊, p₋, π, g, f, L | Shares of good and of harmful candidates; power of a test; gain per task; share of tasks a change applies to; tasks still to come | Routes; extension 4 |
| W, ω, α\_j | Error wealth; what an admission earns back; level of experiment j | Routes |
| Γ, T | Proposal policy; test. Together they are the rule of change Λ of the first document | Levels; extension 4 |
| S\_i = (v, ξ, τ) | Skill package of seat i: instruction variant, worked examples, tools | Extension 1 |
| cov, ε, u | Coverage, defect rate and upkeep of a tool | Extension 1 |
| M\_t | Memory in four stores; its semantic store is the record store R | Extension 2 |
| τ̂, ĝ | Trust in an item; credit of one use of it | Extensions 1 and 2 |
| δ̂, N̄ | Estimated rate of loss of items; mean size of a store | Extension 2 |
| ν, f\_ν, f\* | Task cluster; its frequency; the frequency at which a seat pays | Extension 3 |
| C\_b, u\_s, w | Birth cost of a seat; its upkeep; weight of a right answer | Extension 3 |
| o, h\_o, m\_o, ε\_min | Class of change; its hits; its misses; random share of tests | Extension 4 |
| γ | Forgetting rate of an estimate | Extension 5 |
| b\_i, s, r | Balance of seat i; shares of credit; shares of blame | Extension 6 |
| 𝓘, d\_m, a\_m, c\_m, G\_m | Instruments; detection rate, false-alarm rate, cost and value of reading m | Extension 7 |

Symbols keep the letters of their sources, so some letters have more than one use. δ is the minimum effect of the statistical rule, the rate of loss of items and, with a sign, the size of a change. π is the competence of a member with two indices and the power of a test without. a is the task budgets per test task and, with an index, a false-alarm rate. f is the function of a seat, the share of tasks a change applies to and, with an index, a frequency.

**Proposed defaults.** Every one is an assumption to be replaced by a measurement.

| Quantity | Default | Origin |
| --- | --- | --- |
| Looks in a trial; multiplier | 4; 2.241 | Runs M2 to M7 |
| Forgetting of estimates | 0.02 per observation | Runs M2 to M7 |
| Random share of tests | 0.10 | Proposed |
| Shadow evaluation of a seat | 44 paired answers for a gain of 15 points; 100 for a gain of 10 | Computed |
| Shares of good loci, by class | 30 %, 10 %, 3 %, none | Proposed for M9 |
| Cheap check | Detection 0.90; false alarm 0.02; cost 0.01 | Proposed for M11 |
| Hidden effects of packages | 10 % good, 30 % harmful, 60 % null; size 0.10 | Proposed for M12 |
| Birth cost and upkeep of a seat | 60 units; 0.05 per cycle | Proposed for M13 |
| Price of a task budget; share of good candidates | 0.5; 0.3 | Assumed in the break-even tables |
| Seconds per task budget on the notebook | 40 | Assumed until the baselines measure it |

**Sources.**

- The first document, [The Laboratory-Brain](https://claude.ai/artifact/LtzVYzjAbxHd6f1pC8h2Jh), and the runs M0 to M7 behind it.
- The [founding specification](https://claude.ai/artifact/5LifcFvY96CZoGtFNyRk5X), version 0.1, and [Draft 0.3](https://claude.ai/artifact/Gy4bRggmLHTmqwPdrUvbdn), both of 2 December 2026.
- The repository [GenAI\_Lab](https://github.com/rigeneproject/GenAI_Lab), read on 3 December 2026: the mathematical specification, the roadmap of the mathematical form and run M8. The charter of [genAI\_lab\_brain](https://github.com/rigeneproject/genAI_lab_brain).
- The critique of the first document, supplied by the founder on 3 December 2026.

Literature checked for this document:

- Foster, D. P., Stine, R. A. (2008). α-investing: a procedure for sequential control of expected false discoveries. Journal of the Royal Statistical Society B 70(2), 429–444. The wealth rule was checked against its restatement by Aharoni and Rosset (2014), arXiv:1307.0522; volume and pages are as given in the founding specification.
- Wang, G., et al. (2023). Voyager: an open-ended embodied agent with large language models. arXiv:2305.16291. A growing library of executable skills: the nearest earlier work to the procedural store.
- Agrawal, L. A., et al. (2025). GEPA: reflective prompt evolution can outperform reinforcement learning. arXiv:2507.19457. A method a retrospective seat could use to write instruction variants.
- Hu, S., Lu, C., Clune, J. (2024). Automated design of agentic systems. arXiv:2408.08435. A meta agent that programs new agents from an archive of earlier ones: the nearest earlier work to seats generated from memory.

Cited from memory and not checked here: sampling from the posterior (Thompson 1933); the one-fifth rule (Rechenberg 1973); the error threshold (Eigen 1971) and the Price equation (Price 1970), as in the first document.

**Version.** 0.1, 3 December 2026. Nothing in this document has been run: it specifies seven extensions, the runs that would test their machinery and the experiments that would admit them.
