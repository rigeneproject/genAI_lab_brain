# The Agentic Digital Laboratory: Scientific, Technical and Engineering Reference Sheets

Dec 3, 2026 · @Roberto De Biase

## How to read these sheets

This document describes the agentic digital laboratory part by part, one sheet for each. It follows the founding note of 29 November 2026 phrase by phrase, and adds five sheets: three for parts that the project developed afterwards, and two for what the founder stated on 3 December 2026, the scientific procedure and the skills module. It is a reference: it gathers and connects what the other documents specify and what the runs showed, and it adds no result of its own.

**The format of a sheet.** Every sheet opens with a card and then has four parts.

| Part | What it holds |
| --- | --- |
| Card | The phrase of the founding note; the function of the part; the hypothesis it carries and what would refute it; the state of the evidence; where it is specified |
| Scientific description | What is claimed, the evidence for and against it, and the limits already known |
| Technical description | Definitions, formulas and protocol |
| Engineering description | Components, interfaces, checks and costs |
| Evidence and open points | What pilots and model runs showed, and what nobody has measured |

**Kinds of evidence.** A reader should know which kind a statement rests on before relying on it.

| Kind | What it is | What it can support |
| --- | --- | --- |
| Design decision | A rule adopted in a charter or a specification | Nothing about performance |
| Law of the model | A result that follows from stated assumptions | Conditions and thresholds; its parameters are not measured |
| Model run | A simulation with assumed parameters: runs M0 to M7 | How the architecture behaves. Comparisons count, levels do not |
| Pilot | Cycles run with real agents, outside the experiments: pilots P0 and P1 | Whether the procedure runs. Observations, not evidence for a hypothesis |
| Experiment | A preregistered comparison at equal budget on held-out tasks | The admission of an element. None has been run yet |
| Literature | Published studies of other systems | Reasons for the rules, not predictions for this laboratory |

**Texts in force.** Two governing texts exist. The charter of the repository GenAI\_Lab has rules R1 to R28, and in it a maintainer approves every preregistration, admission and merge. The founding specification of 2 December 2026 has core rules K1 to K14, and in it a founder fixes an envelope inside which the laboratory decides by deterministic rule. The sheets use the terms and the hypotheses H1 to H9 of the founding specification, and say where the charter differs.

**From the founding note to the sheets.** The note is quoted in its original language.

| Phrase of the founding note | Sheet |
| --- | --- |
| “Laboratorio digitale basato su intelligenza artificiale multimodale, generativa e dotata di capacità di azione autonoma” | 1 |
| “Gli agenti AI, costituiti da vari LLM” | 2 |
| “opereranno in modalità autonoma in loop continuo” | 3 |
| “auto miglioramento ricorsivo sistemico mediante l'interazione multidisciplinare \[…\] con raffinamento scientifico, test, debug, correzione errori” | 4 |
| “gruppi multidisciplinari \[…\] sia lato disciplina specifica \[…\] che lato funzione nel gruppo” | 5 |
| “innovazione scientifica e tecnologica, il brainstorming, la risoluzione di problemi e la generazione di idee inedite e non convenzionali” | 6 |
| “Ogni agente fornirà un suo rapporto in un documento archiviato in una cartella condivisa” | 7 |
| “direttore generale di ultima istanza \[…\] un progetto specifico \[…\] evitare di scrivere codice inutile” | 8 |
| “cervello digitale neuroplastico in cui ogni agente è un nodo neurale” | 9 |
| “emergano dalle interazioni fra gli agenti capacità cognitive sia verso una potenziale AGI-ASI sia di tipo inedite” | 10 |
| “modulo di regole basato sul meccanismo \[…\] simile al DNA biologico, quindi al genoma ed epigenoma” | 11 |
| “modulo di regole evolutive funzionali allo sviluppo di obiettivi migliorativi” | 12 |
| Developed later: functional apparatuses; verification and the two forms of the laboratory; governance; the scientific procedure in two macro-phases; the skills module | 13, 14, 15, 16, 17 |

## Sheet 1 — The laboratory in general

| Card |  |
| --- | --- |
| In the founding note | “Laboratorio digitale basato su intelligenza artificiale multimodale, generativa e dotata di capacità di azione autonoma (agentica)” |
| Function | To make one organisation out of several language models: an organisation that produces verified results and changes its own way of working from those results |
| Hypotheses | Two things would make it worth building. It produces more verified results than its best member alone, for the same resources (H1). Its organisation can be adapted from results, so that the advantage grows (H3, H4, H5) |
| Refuted if | The collective does not beat both baselines; or adaptation does not beat the same organisation with its adjustments permuted or drawn at random |
| State | Specified. A harness exists in two instances. Two exploratory pilots ran with real agents, and eight runs with a mathematical model. No element is admitted |
| Specified in | Founding specification, sections 1 to 4; charter of GenAI\_Lab; `docs/engineering/01-architecture.md` |

### Scientific description

The laboratory is an organisation of language models whose weights do not change. What such an organisation can add to its members comes to four things. It can combine competences that no single member holds together. It can catch the error of one member with an independent check. It can remember what was verified. And it can spend its effort where the yield is highest. It cannot supply a fact that is in no weight and in no data source, and it cannot repair a failure that every member shares.

Studies of comparable systems give two regularities and several warnings. They are collected in `docs/science/01-rationale-and-evidence.md`, from sources read for the charter on 29 November 2026.

- Every system that reports a result worth trusting validates it outside the models, by an experiment, a benchmark or a metric. The systems that stay coherent over long runs share a structured state and not a pile of free-text reports.
- Multi-agent systems built on popular frameworks failed on 41 % to 87 % of tasks, for reasons of organisation: poor specification, misalignment between agents, weak verification (Cemri et al. 2025).
- Coordination raised performance by about 81 % on work that splits into parallel parts, and lowered it by 39 to 70 % on sequential reasoning (Kim et al. 2025a).
- Different models give the same wrong answer far more often than chance, so their agreement is not evidence (Kim et al. 2025b).
- In one production system the tokens spent explained about 80 % of the differences in performance (Anthropic 2025). An advantage therefore has to be shown at equal budget.

The design answers each warning with a rule. Success is decided only by a verifier outside the models, and the verifier is out of reach of what it judges. Comparisons are made at equal budget against strong baselines. Members work independently before they interact, and their functions look for defects instead of agreeing. The record is structured and written only by code. Runs are bounded. A role is tools, data and a checklist, never a label. One element enters at a time.

The word “multimodale” of the note is not yet exercised: every member so far reads and writes text and code. Images, audio and measurements would enter as data sources of a lens (sheet 5) or as readings of the body (sheet 13).

### Technical description

| Term | Definition |
| --- | --- |
| Member | One language model, fixed by provider, exact identifier, decoding parameters and prompt |
| Seat, or agent | A member with a discipline lens and a function: i = (m, d, f) |
| Group | The seats that share a lens, which is a discipline group, or a function, which is a function group |
| Record | The unit of the shared record: a claim or an artefact with its evidence, its falsifier, its status and its provenance |
| Cycle | One bounded execution of the procedure, on one task or on one project |
| Run, or epoch | A fixed number of cycles with a fixed budget, closed by a report |
| Verifier | A deterministic procedure with no model in it that decides whether a task is solved |
| Arm | A full configuration compared in an experiment. A baseline is an arm without interaction |
| Envelope | What only the founder changes: core rules, verifier, budget, members, devices |

The laboratory is described as a stochastic dynamical system with one state and one utility:

```latex
X_t = (\mathcal{A}_t,\ W_t,\ E_t;\ P_s), \qquad U_t = Y_t - \kappa\,e_t - \lambda\,c_t
```

𝒜 is the archive of verified results, W the routing table, E the regulated parameters and P the protocol, which changes only on the slow scale s. Y is the verified value of a cycle, e the wrong answers delivered and c the cost; κ is the price of an error and λ the price of a unit of budget. The system moves on three time scales: work inside a cycle, learning between cycles, change of the protocol between epochs.

### Engineering description

The code has one design principle: a language model can only return text. Everything else is done by deterministic code that a builder wrote and a reviewer read.

&#91;embedded content: map of the laboratory · 3 layers, 12 parts\]

Drafts go down from the models to the code, and views of the record come back up. Verified outcomes go down to the rules, and the rules in force come back up.

| Component | Package | Responsibility |
| --- | --- | --- |
| Runner | `evals` | Reads a run configuration, checks the lock of the preregistration, iterates tasks and arms, enforces caps, writes artifacts |
| Task loader | `evals` | Loads tasks and splits; builds the task views, which do not contain the verifier's data |
| Sandbox runner | `evals` | Executes code under limits and returns a categorised result |
| Verifier | `evals` | Decides solved or not solved, with a category of failure |
| Statistics | `evals` | The paired bootstrap and the decision rule |
| Budget meter | `lab` | Prices each call, checks it against the caps before it is sent, reads the stop flag |
| Member interface and adapters | `lab` | One call signature for every model; one adapter for each provider |
| Record store | `lab` | Validates, stores and serves records; keeps the event log |
| Protocol | `candidates`, then `core` | The procedure by which seats exchange records |

Three kinds of thing come from outside that code, and each has exactly one door.

| Untrusted thing | Door | What the door enforces |
| --- | --- | --- |
| Text returned by a member | The member adapter, then a parser | The text is parsed into a record and validated. It is never evaluated, and never used as a path, a command or a prompt for a privileged action |
| Code written by a member | The execution service | The code runs only in the sandbox, on inputs chosen by the procedure |
| The hidden data of a task | The verifier | Hidden data stays in the runner's process. A procedure receives a view of the task without it |

Code in `core` and `candidates` imports only `lab`, so a protocol has no path to the verifier. Nothing is built ahead of the experiment that needs it.

### Evidence and open points

- **Pilots.** P0 ran one cycle: 14 agent runs, 1.41 million tokens, 63 minutes. P1 ran two cycles: 24 agent runs, 2.37 million tokens, 113 minutes. The procedure reached its end each time and built a tested module in every cycle. Pilots admit nothing.
- **Model runs.** After 600 cycles the modelled laboratory of version 7 solved 67 % of its tasks and delivered a wrong answer on 6 %. The best single member solved 20 % and was wrong on 22 %. Every parameter is an assumption.
- **Open.** H1 has not been tested on real models. Until it is, the laboratory is a design whose central claim is unmeasured.

## Sheet 2 — Agents on several LLMs, in the cloud and on local hardware

| Card |  |
| --- | --- |
| In the founding note | “Gli agenti AI, costituiti da vari LLM (come GPT, Gemini, Claude, Grok, deepseek, Qwen, ecc.)” |
| Function | To give the laboratory members whose errors differ, at a cost and a speed it can afford |
| Hypothesis | H2, heterogeneity: the procedure with different members solves more tasks than the same procedure with its best member in every seat |
| Refuted if | The best member in every seat, with different sampling seeds, does as well. The laboratory then needs one model and not several |
| State | Design decision. The member interface is specified. The test laboratory has two local members and baselines ready to run. Nothing is measured |
| Specified in | Founding specification, core rule K14 and section 10; `docs/engineering/04-security-and-budget.md`, section 5 |

### Scientific description

Several models are worth more than one only as far as their errors differ. If the errors of n members have correlation ρ, the members count as

```latex
n_{\mathrm{eff}} = \frac{n}{1 + (n-1)\,\rho} \;\le\; \frac{1}{\rho}
```

independent judgements. Six models at ρ = 0.5 count as 1.7.

The dependence that has been measured is high. On one leaderboard dataset, two models that were both wrong gave the same wrong answer about 60 % of the time, more often when they were more accurate, and also across providers (Kim et al. 2025b). In one preprint a panel of three frontier judges carried the evidence of about 1.4 independent judges, and adding open-weight models roughly doubled the independent evidence; its authors warn that the values do not transfer to other panels. Debate between models often fails to beat a single agent that samples several answers, and what helps consistently is using different models (Zhang et al. 2025b).

Two consequences follow for the choice of members. Mixing providers matters more than adding members of one provider. And a local open-weight member is more than the cheap option: it may be the member whose errors differ most from those of the frontier models. Whether it is so is a measurement: the correlation of errors between two samples of one member, between members of one provider, and across providers.

### Technical description

A member is pinned (K14): provider, exact identifier, decoding parameters and prompt are fixed, and the stored transcripts must reproduce every reported number. Every member, remote or local, is reached through one interface:

```python
class Member(Protocol):
    def complete(self, request: Request) -> Response: ...

# Request:  system, messages, max_output_tokens
# Response: text, model_id, input_tokens, output_tokens, finish_reason
```

A seat never holds an adapter, a key or a file handle. It reaches a member only through the metered call of the orchestrator, so every call is priced and transcribed.

|  | Member in the cloud | Member on local hardware |
| --- | --- | --- |
| Cost | A price per token, from a table frozen with the preregistration | No price per call; the time and the energy of the machine |
| Capability | Frontier models | Small open-weight models, within the memory of the GPU |
| Pinning | By identifier. The provider can change or withdraw the model, and that halts the loop (fifth tripwire) | By the hash of the weights. The member cannot change unnoticed |
| Privacy | Task text and records leave the machine, under the terms of the provider | Nothing leaves the machine |
| Speed | Calls in parallel | One model in memory at a time when memory is short; calls in sequence |
| Independence of errors | To be measured | To be measured |

The founding specification sets the defaults: at least three models from at least three providers, one of them open-weight; a budget counted as priced cost at a frozen price table, with tokens always reported. In the first experiments the members rotate over the seats by a balanced schedule drawn from a seed, so that model and function are not confounded.

### Engineering description

An adapter is one module per provider behind the member interface. Its requirements are the same in the cloud and on the loopback interface of the machine.

- It calls one configured endpoint over HTTPS. Plain HTTP is accepted only for a local member on the loopback interface. It follows no redirect, so that a key and the text of a task reach no other host.
- The configuration names the environment variable that holds a key, never the key, and the key is read at the call.
- The size of a response is bounded. An error carries the status that the provider returned, and never the body of the response or the key.
- It does not retry. A second attempt is a call like any other: it passes the meter and is transcribed.
- It returns the text, the model identifier that the provider returned and the usage. A call whose usage is missing is charged at its pre-flight bound.

The budget meter stands between every seat and every member. Before a call it computes the most the call can cost and refuses it if that exceeds what remains of the task budget, the run cap or the experiment cap. After the call it records the usage reported, and a call that cost more than its bound stops the run. The identifier of the model is checked on every call.

On local hardware the constraint is memory. The test laboratory, as recorded on 2 December 2026, has two members of about four billion parameters served on a notebook GPU with 6 GB. Where two members cannot stay loaded together, the orchestrator batches the calls by member and charges the reload time to the batch.

### Evidence and open points

- **Pilots.** The seats of P0 and P1 were filled by three cloud models of one provider. Heterogeneity across providers has not been exercised.
- **Test laboratory.** Two local members; baselines ready and not yet run when this was written. Its budget is counted in tokens and its spending cap is zero.
- **Model runs.** With the assumed correlation of 0.4, six members count as two independent judgements.
- **Open.** The correlation of errors is unmeasured for any set of members of this laboratory. So is the mix of cloud and local members that gives most verified results per unit of budget, and the assignment of members to functions, which is a measurement and not a matter of reputation (H3).

## Sheet 3 — The automated continuous loop

| Card |  |
| --- | --- |
| In the founding note | “opereranno in modalità autonoma in loop continuo” |
| Function | To let the laboratory work, check and change without a person moving each step |
| Hypothesis | A loop of models stays sound only while a check from outside the models enters it at every cycle (test T2 of the mathematical specification) |
| Refuted if | A chain of unattended epochs passes its bound of wrong archived results, or cannot end without interventions that its plan did not foresee |
| State | The procedure ran twice under an orchestrating session, with a person at one gate. A chain of unattended epochs has not been run |
| Specified in | Founding specification, core rules K9 and K11 and the tripwires; `docs/engineering/06-laboratory-cycle.md`; `docs/engineering/03-cycle-protocol.md` |

### Scientific description

A loop of language models has no sense of being wrong. Each cycle adds content to the record, some of it wrong, and later cycles build on it. Suppose that at each cycle a correct item breaks with probability ε and a wrong one is corrected with probability c₀ + d·g. The share of wrong content then settles at

```latex
e^{*} = \frac{\epsilon}{\epsilon + c_0 + d\,g}
```

c₀ is the correction that happens without any check, d the share of errors that a check detects and g the share of those that are repaired. Without a verifier, d = 0, and with c₀ close to ε, half of the archive is wrong. With ε = c₀ = 5 % and d·g = 0.49 the share falls to 8 %. This is why the loop passes its test on paper only with a verifier.

Two more results shape the loop. Coordination amplifies errors: in a controlled study, agents without an orchestrator amplified errors about 17 times, against 4.4 times with one (Kim et al. 2025a). The laboratory therefore has one orchestrator, and it is deterministic code. And with a fixed criterion and a finite set of variants a self-improving loop tends to an equilibrium: to stay open it needs new problems or new data from outside.

“Continuous” therefore has a precise meaning here. The loop is a chain of bounded runs. Each run has a fixed number of cycles and a fixed budget, checks a stop flag before every call, and is closed by a report (K9). Whatever is submitted to the loop passes through the procedure of sheet 16: first in mathematical and simulated form in the cloud, then on the local machine.

### Technical description

There are two kinds of cycle. In a task cycle the laboratory solves benchmark tasks under an external verifier; this is what experiments measure. In a laboratory cycle it proposes, selects and builds a small project of its own; this is exploratory and admits nothing. The laboratory cycle has twelve phases.

&#91;embedded content: laboratory cycle · 5 stages over the shared record\]

The five stages of the picture group the twelve phases of the table.

| # | Phase | Who | Output |
| --- | --- | --- | --- |
| 1 | Blind proposals | Generators | Proposals, each written without seeing any other |
| 2 | Anonymised review | Critics | Defects with counterexamples, one marked as the strongest; conflicts with a rule, each with a quotation |
| 3 | Revision | Generators | One typed response to every defect; a withdrawal is a valid revision |
| 4 | Direction | Directors | A ranking; an open decision is settled only by a verified quotation |
| 5 | Selection | Code | The selected project and its specification, by a rule with no model in it |
| 6 | Rule reading | Rule reader | Findings against the selected specification, each with a verified quotation |
| 7 | Rule gate | Code in the founding specification; the maintainer in the charter | Answers to the open decisions that concern a core rule |
| 8 | Budget gate | Code | The build starts, or the cycle closes |
| 9 | Build | Coder, tester, debugger | Code, tests and execution records |
| 10 | Verification | Author of the hidden tests, code, tester | Hidden tests, mutation check, required tests |
| 11 | Retrospective | Retrospective seat | Proposals of change |
| 12 | Change step | Code | At most one change to a regulated parameter |

A cycle ends in one of six states, and each is a result that is reported: built and accepted; built, not accepted; not built for lack of budget; not built while waiting for an answer at the rule gate; not built for a rule conflict; no selection. Phases 11 and 12 run in every state: a cycle that built nothing is the one that most needs them.

The chain stops by itself in three ways: the budget of the run ends; a stop flag is found before a call; one of the six tripwires fires (sheet 15).

### Engineering description

- **The orchestrator is code.** Its commands pass the same gates as the deliverables of the seats. A command that depends on the result of a gate is not issued together with it. Its working state is written to disk at every step and read again after every pause. Its interventions and its deviations are logged as such and counted.
- **Completion.** A deliverable is taken only after its seat has reported completion, and its SHA-256 is recorded at intake. Every seat has a time limit and an output limit; a seat that exceeds one forfeits the phase.
- **Failures have a fixed handling, and none stops the run.** Output that cannot be parsed into a valid record gets one request to restate it, and then the seat forfeits the phase. A refusal, an empty output or a call beyond its time limit is recorded, and the seat forfeits the phase.
- **Budget is checked by code three times.** At the start of a cycle: the allocation covers every deliberating seat. Before every instruction: what remains covers that seat and what is reserved. Before the build: what remains covers the complete path through coder, tester, debugging rounds, hidden tests and retrospective. Otherwise the cycle closes as not built.

### Evidence and open points

- **P0.** All eight phases of its procedure completed. 14 of 14 drafts were valid at the first attempt. There was one intervention of the orchestrator, against a limit of two.
- **P1.** Both cycles ended with a build, and 22 of 23 first drafts were valid. Cycle 2 needed three interventions against a limit of two, and the budget rule was set aside three times: by the criterion of its own plan, the run did not run. Of its 113 minutes, 58 were spent waiting for a decision of the maintainer.
- **Open.** In both pilots the orchestrator was a model session that followed the procedure, and a person answered at the rule gate. The founding specification replaces both: code moves the cycle, and the envelope takes the place of the person. A chain of epochs under that arrangement has not been run.

## Sheet 4 — Recursive self-improvement through interaction, review, test, debugging and correction

| Card |  |
| --- | --- |
| In the founding note | “un meccanismo di auto miglioramento ricorsivo sistemico mediante l'interazione multidisciplinare e il problem solving-brainstorming tra i vari LLM con raffinamento scientifico, test, debug, correzione errori” |
| Function | To make each result better than its first draft, by letting other seats find its defects and its author repair them; and to make the procedure itself better from one cycle to the next |
| Hypothesis | H1: at equal budget, the procedure with interaction solves more held-out tasks than the best single member with the whole budget, and than the same members without interaction |
| Refuted if | The collective does not beat both. If it beats only the first, the gain comes from having several members and not from their interaction |
| State | A law of the model and two pilots. H1 has not been tested |
| Specified in | `docs/engineering/03-cycle-protocol.md`; `docs/science/02-hypotheses.md`; mathematical specification, tests T6 and T7 |

### Scientific description

The note asks for improvement on two levels. Inside a cycle a result improves: it is proposed, criticised, revised, tested, debugged and corrected. Across cycles the laboratory improves: a retrospective seat proposes changes to the procedure, and sheets 11 and 12 say what happens to them. The same seat extracts skills from the work of every submission (sheet 17). This sheet covers the first level.

**When a review pays.** A review takes budget from fresh attempts, and a wrong review can damage a right answer. Take k attempts per task, a review that costs r attempts, a probability d₀g that it detects and repairs a wrong answer, and a probability h that it damages a right one. The advantage of the collective over the same members without interaction is

```latex
\Sigma_{DC} \approx (1-\rho)\Big[(1-p)^{k} - (1-p'')^{k/(1+r)}\Big], \qquad p'' = p\,(1-h) + (1-p)\,d_0 g
```

It is positive if and only if d₀g − h·p/(1 − p) > 1 − (1 − p)^r: a review must repair more than r new attempts would solve at the same cost. With k = 6, r = 1, d₀g = 0.49 and h = 0.1 the advantage, in points, is:

| Success of one attempt | ρ = 0.2 | ρ = 0.5 | ρ = 0.8 |
| --- | --- | --- | --- |
| p = 0.2 | +14.7 | +9.2 | +3.7 |
| p = 0.3 | +4.8 | +3.0 | +1.2 |
| p = 0.5 | −1.0 | −0.6 | −0.3 |

Beyond p of about 0.42 interaction loses. It pays on hard tasks and with members whose errors are weakly correlated.

**How much must be caught.** A body of N parts that depend on one another stays sound only if its checks catch a share d of the defects of at least d\_min = 1 − ln σ / (εN), where ε is the rate of defects per part at each rewrite and σ the advantage of a correct variant. With ε = 5 % and σ = 2 the floor is 0.54 for 30 parts, 0.86 for 100 and 0.95 for 300. Testing and debugging are not a refinement of the laboratory: below that floor it decays.

**What other systems show.** Debate between models often fails to beat one agent that samples several answers (Zhang et al. 2025b). Research ideas generated by a model were rated above expert ideas on paper and lost much more than expert ideas once researchers implemented them (Si et al. 2025). In an independent evaluation of one autonomous research system, 42 % of experiments failed on coding errors (Beel et al. 2025). Refinement therefore has to end in an execution, and not in an agreement.

### Technical description

The minimal procedure for one task, called protocol D, has seven phases.

| # | Phase | Who | Reads | Writes |
| --- | --- | --- | --- | --- |
| 1 | Blind proposal | Every seat | Task statement, public examples | A candidate solution |
| 2 | Blind tests | Every seat | Task statement, public examples | Tests |
| 3 | Execution | Orchestrator | Nothing | The result of each candidate on the public examples and on every test |
| 4 | Anonymised review | Every seat | One other candidate and its executions | Defects |
| 5 | Revision | Authors of challenged candidates | Own candidate, its reviews, the tests it failed | A corrected candidate |
| 6 | Execution | Orchestrator | Nothing | The result of each revision |
| 7 | Selection | Orchestrator | All executions | The answer |

Phases 1 and 2 are blind: no seat reads the output of another, and a seat writes its tests before it sees any candidate. Interaction begins at phase 4.

**Reviews and revisions.** A review gives each defect an identifier and a failing input where one exists, and marks the defect it holds strongest. A review with no concrete failing input is stored as weak and triggers no revision. A revision answers every defect with one of three types: changed, citing the part that changed; disclosed only; or rejected, with a reason. A statement about the result of a test has standing only if it names the execution record that shows it: what a seat says it ran is not a result.

**Selection.** No model takes part in it.

1. Discard every candidate that fails a public example.
2. Keep as credible the tests that at least one remaining candidate passes.
3. Exclude every candidate that fails a credible test written in another call, unless this would exclude them all.
4. Score each remaining candidate by the credible tests it passes.
5. Select the highest score; break ties by the larger group of candidates with identical results.

Step 3 is the veto of the tester function: a test does not lower a score, it removes a candidate.

**The comparison.** Four arms share the selection rule and differ only in who writes and who reads.

| Arm | Who writes | Purpose |
| --- | --- | --- |
| A | One member: one candidate, no tests | Calibration: floor and ceiling |
| B | The best single member: candidates, tests and repairs, until the budget is spent | What one strong member does with the whole budget |
| C | Every member, independently, with equal shares of the budget | What several members give without interaction |
| D | Every member: blind candidates and tests, then reviews, then one revision | Interaction |

### Engineering description

When the laboratory builds a module of its own, verification has seven steps.

1. **Module gate.** Static checks, before anything runs.
2. **Tester's tests.** They run on the accepted module. A failure goes to the debugger, who corrects the module or disputes the test by quoting the specification, for a bounded number of rounds.
3. **Hidden tests.** The module is frozen. A seat that has seen neither the module nor the tester's tests writes them, and code executes them.
4. **Mutation check.** Mechanical mutants of the frozen module are drawn by a seed fixed before the hidden tests exist. A mutant counts as rejected only if a test that passes on the module fails on it.
5. **Required tests.** For each mutant that survives both files, the tester writes a test that tells it from the module, or states why no input can.
6. **Thresholds.** For every numeric threshold quoted from a rule, the tests hold one case on each side of it.
7. **Acceptance.** Every test of both files passes or is settled, and every surviving mutant has its required test or its statement.

A count of passed tests is not the result. The result is what the tests can tell apart.

Each element of the procedure has a null version at equal budget, so that it can be removed and measured: the best single member in every seat, for heterogeneity; proposals written in sequence, each seat reading the earlier ones, for independence; no tester phase, with its budget given to more proposals, for test writing.

### Evidence and open points

- **P0.** The critics raised 47 defects, every one with a concrete counterexample, and the authors accepted all of them. Two of four proposals were withdrawn. The module passed the 74 tests of the tester and the 29 hidden tests, and so did the module of a single agent: the task did not tell the two apart. The green tests also hid a fault. The module compared two independent success rates where the charter prescribes a paired comparison, and no seat had the charter text.
- **P1.** The tester's tests rejected 95 % and then 90 % of the faulty versions of the module, against 81 % in P0. In the second cycle neither test file told the module apart from a version whose threshold was 1/21 in place of 1/20. Step 6 above is the correction.
- **Model runs.** Interaction paid only on tasks that need several disciplines: +10.2 points of solved tasks with two disciplines and −0.9 with one.
- **Open.** H1 is untested. The quantities d₀g and h, on which the sign of the advantage depends, are unmeasured for every member.

## Sheet 5 — Multidisciplinary groups: disciplines and functions

| Card |  |
| --- | --- |
| In the founding note | “suddivisi in gruppi multidisciplinari per assumere varie figure sia lato disciplina specifica (sia in scienze umanistiche che in scienze sperimentali) che lato funzione nel gruppo come la funzione di brainstorming, problem solver, revisore scientifico, analista dei bug, problemi, errori, incoerenze logiche e scientifiche” |
| Function | To give each seat what a plain model lacks: the tools and the checks of a discipline, and one task in the procedure |
| Hypothesis | H2: every element of the organisation lowers results when it is replaced by its null version. For a discipline: a seat with its lens solves more tasks of that field than the same seat without it |
| Refuted if | The null version does as well |
| State | The functions were exercised in two pilots, and two lenses in one. No lens is admitted or measured |
| Specified in | Founding specification, section 4; charter of GenAI\_Lab, section 2; `docs/science/02-hypotheses.md` |

### Scientific description

**A discipline is not a name.** Telling a model that it is an expert in a field did not improve its accuracy on hard questions of that field (Basil et al. 2025). A discipline therefore enters the laboratory as a lens: a bundle of tools, data sources and an acceptance checklist. The instruction of a seat carries no persona.

**Where several disciplines pay.** Suppose a task needs m competences, and each of n members holds each one with probability q. A single member, the members without interaction, and the collective then solve

```latex
S_1 = q^{m}, \qquad S_C = 1 - (1 - q^{m})^{n}, \qquad S_D = \big[\gamma\,(1 - (1-q)^{n})\big]^{m}
```

γ is the efficiency with which the work of one member is integrated into that of another. With q = 0.6, m = 4 and n = 6 the three figures are 13 %, 57 % and 98 % at γ = 1, and the collective falls to 65 % at γ = 0.9. Below γ = 0.87 it loses to the members without interaction. Multidisciplinarity pays on tasks that need several competences at once, and only while little is lost at each hand-over.

**Humanities and experimental sciences.** The note asks for both. For the laboratory the difference between them is the verifier. A result counts only when a deterministic check confirms it (K1). Code, mathematics and the experimental sciences offer such checks: a test, a proof checker, a simulation, a statistical test on declared data. Most questions of the humanities are judged by people. A humanities lens still serves the laboratory in two ways. Its seats raise defects that others do not: an ambiguity in a specification, an assumption left unstated, a source that does not say what it is cited for. And some of its claims can be checked by code: a quotation found word for word in its source, a reference that resolves, a count over a corpus, the consistency of an argument once it is formalised. What cannot be checked is labelled unverified and admits nothing.

**Functions that look for defects.** The failures of multi-agent systems concentrate in missing or weak verification (Cemri et al. 2025). Most functions of the laboratory are therefore set against a draft, not beside it: critic, tester, debugger, rule reader, author of the hidden tests.

### Technical description

An agent is one seat, the triple of a member, a lens and a function:

```latex
i = (m_i,\ d_i,\ f_i) \;\in\; \mathcal{M} \times \mathcal{D} \times \mathcal{F}
```

A discipline group is the set of seats that share a lens. A function group is the set of seats with the same function. The figures named in the note map onto functions as follows.

| Figure in the note | Seat | What the seat does | What it may not do |
| --- | --- | --- | --- |
| Brainstorming | Generator | Writes proposals without seeing any other | Read another proposal before it has written its own |
| Problem solver | Generator, in revision; coder | Answers every defect raised against its proposal; writes the module from the specification | Leave a defect without a typed response |
| Scientific reviewer | Critic | Reviews anonymised proposals and lists defects with counterexamples | Know whose proposal it reads |
| Analyst of bugs, problems and errors | Tester; debugger; author of the hidden tests | Writes tests without seeing the module; corrects the module or disputes a test by quoting the specification; writes tests that no other seat sees | See what it has to judge independently |
| Analyst of logical and scientific inconsistencies | Critic with a lens; rule reader | Reads a proposal against the checklist of a discipline, or a specification against the core rules | Settle an open decision without a verified quotation |
| Director of last instance | Director | Ranks the revised proposals; may veto only by quoting a core rule | Certify a result |
| Added by the pilots | Retrospective | Reads the record of the cycle and proposes changes | Apply a change |

A lens has three parts, in any discipline.

| Part | Experimental sciences, for example | Humanities, for example |
| --- | --- | --- |
| Tools | A simulator, a checker of units and dimensions, a library of statistical tests | A search over a corpus, a resolver of references, a checker of formalised arguments |
| Data sources | Declared datasets, with provenance and uncertainty | Declared corpora and editions |
| Acceptance checklist | Limiting cases, dimensional consistency, known principles, replication on data never used | Every quotation found in its source, every claim tied to a passage, every term defined before it is used |

### Engineering description

- **One template per function.** It is fixed and hashed before a run. It states what the seat must produce, in which form and against which checklist. Text taken from the task or from another seat is inserted as quoted data, with the instruction to treat it as material and never as instructions.
- **The governing text, word for word.** When a document governs the work of a seat, the template quotes the passages that govern it, and a summary never replaces them. A quotation made by a seat counts only if code finds it word for word in what the seat was given.
- **A lens is a versioned bundle.** It is locked by hash, its tools run in the sandbox and its data are read-only.
- **Seats and members.** In the first experiments members rotate over the seats by a balanced schedule, so that each member occupies each seat and reviews each other member equally often. Seat labels are assigned for each task, so a label does not identify a member; the mapping is kept in the artifact and never served.
- **Every seat is a separate agent with no shell.** It reads its instruction and writes its deliverables.

### Evidence and open points

- **P0** ran generators, critics and retrospective seats in pairs, one with a checklist of the experimental sciences and one with a checklist of the humanities and human sciences. The two generators proposed the same two ideas: the lens changed the framing of a proposal and the risks it listed, not its content. The two critics found different defects. Only the sciences lens found that all examples used groups of equal size and that the design should be paired. Only the humanities lens found that a rule was cited for more than it says, that an ambiguous reading had been settled without saying so, and that one planned check was not credible as a task for a person. One run cannot say how much this is worth.
- **P1.** Proposals on distinct subjects were 50 % in P0, 75 % in its first cycle and 50 % in its second. A partition of the search among the generators is on trial as a remedy.
- **Open.** No lens with tools and data has been built: the lenses of the pilots were checklists. No element of this sheet has been measured against its null version.

## Sheet 6 — The environment for innovation: brainstorming, problem solving, unconventional ideas

| Card |  |
| --- | --- |
| In the founding note | “un ambiente multidisciplinare concepito per l'innovazione scientifica e tecnologica, il brainstorming, la risoluzione di problemi e la generazione di idee inedite e non convenzionali” |
| Function | To produce ideas that are new and also true: to widen the search first, and then to keep only what a check confirms |
| Hypotheses | H6: the discovery operators beat strong baselines on laws that the models cannot know. H8: the collective solves tasks that no baseline run has ever solved, beyond what a fresh run of the same members solves |
| Refuted if | The gain over the best strong baseline is below the preregistered threshold; or the interval of the share ψ of sheet 10 includes zero |
| State | Hypotheses with thresholds to preregister, and an objective corrected in the model. Untested in this laboratory |
| Specified in | Founding specification, section 7; the closed-loop discovery architecture; mathematical specification, test T1 |

### Scientific description

**Novelty has to be priced, or it is noise.** The first objective of the mathematical form rewarded surprise: a result counted for how improbable it was given the archive. Its best strategy is a factory of random verifiable facts, such as products of random numbers: surprising, verified and nearly free. The objective failed its test on paper and was corrected. Novelty is now the value of information:

```latex
Y_t = \sum_{x \in \mathrm{sel}_t} V(x)\;\mathbb{E}_{\pi \sim \mathcal{P}}\big[\,C(\pi \mid M_t) - C(\pi \mid M_t \cup \{x\})\,\big]
```

A new result x is worth the amount by which it lowers the cost C of solving the problems π of a target set. Noise and duplicates are worth nothing.

**Ideas look better before they are executed.** Research ideas generated by a model were rated above expert ideas on paper, and lost much more than expert ideas once researchers implemented them (Si et al. 2025). One autonomous research system labelled well-known concepts as novel (Beel et al. 2025). Novelty judged by models is therefore unreliable. The charter deliberately does not make “novel, unconventional ideas” a hypothesis: it tests verified results, and leaves the judgement of novelty to people.

**Diversity first, filtering after.** Brainstorming and the final filter are two settings of one operation. Proposals are selected with a probability that falls with their estimated error ℰ at a temperature T:

```latex
q_t(x) = \frac{e^{-\mathcal{E}_t(x)/T_t}}{Z_t} = \arg\min_q \big\{\langle \mathcal{E}_t \rangle_q - T_t\,H[q]\big\}
```

A high temperature keeps many proposals alive, which is brainstorming. A temperature near zero keeps the best one, which is the filter of last instance. Diversity also needs independence: it is lost when members read each other too early, so proposals are written blind.

**“Unconventional” has one measurable sense.** It is solving what no baseline run has ever solved, by more than a fresh run of the same members would by chance. That is the share ψ of sheet 10.

### Technical description

On a research question the laboratory follows the closed-loop discovery architecture. The record keeps five things explicit:

```latex
S_t = (D_t,\ H_t,\ R_t,\ M_t,\ B_t)
```

D is the data with provenance and uncertainty; H the competing hypotheses, including those about the state of the instruments; R the representations in use; M the instruments with their error models; B the remaining budget.

**Value of a hypothesis.** It is the fraction of the description length of the data that the hypothesis saves, against a reference hypothesis h₀:

```latex
v(h) = 1 - \frac{L(h) + L(D_s \mid h)}{L(D_s \mid h_0)}
```

L(h) is the length of the hypothesis in a declared grammar. A hypothesis is accepted only after replication on data never used in the loop. A research task then counts as solved when the mean predictive gain per datum on the replication data has a 95 % lower bound above zero.

**Choice of the next move.** Faced with an unexpected datum, the orchestrator picks the action with the highest expected information per unit of cost:

```latex
a^{*} = \arg\max_{a}\ \frac{I(H;\, O_a \mid S_t)}{c_a}
```

The actions are of three families: check the observation, by repeating it, calibrating or changing it; discriminate between hypotheses with a test from a declared library; or enlarge the space of hypotheses. If no action is worth its cost, the laboratory declares the data insufficient and stops.

| Part of the discovery architecture | Seat or service in the laboratory |
| --- | --- |
| Generators, with seven discovery operators | Generator seats; each operator is one candidate element |
| Critics, with three filters | Critic seats; the filters are code: limiting cases, dimensional invariance, known principles |
| Verifier | A simulator, a formal prover or a declared library of statistical tests |
| Evaluator | Code that computes the value of a hypothesis |
| Memory | The record store, extended with the research state |
| Orchestrator | The deterministic orchestrator, applying the choice of move |

The data are split in three. Generators and critics see the search set. Only the verifier sees the validation set, under a declared limit of queries, and the replication set, which is queried once for each accepted hypothesis.

### Engineering description

- **Order of admission.** First the choice of move, on a benchmark of confounded causes, with a threshold of 15 points above the best comparison agent (H7, sheet 13). Then the search for laws, structural abduction, the treatment of anomalies and the filters, on synthetic worlds. Then the remaining operators in a fractional factorial design, with a threshold of 20 % above the best strong baseline, restated in points in the preregistration.
- **Generated benchmarks.** A generator of synthetic worlds may serve admission only under three conditions: a different session writes it, it is locked by hash before any operator exists, and its hidden parameters stay with the verifier.
- **Measuring diversity.** The diversity of a proposal phase is the share of distinct subjects among its proposals. A partition of the search among the generators is on trial as a way to raise it.
- **Projects of the laboratory's own.** In a laboratory cycle the collective proposes and builds a project it chose. Its tests are written by a seat, so its results are recorded as internally tested and do not count in the utility.

### Evidence and open points

- **Model.** The first objective failed its test and was corrected, as described above.
- **P0.** Two generators with two lenses proposed the same two ideas, both restating a sentence of their brief.
- **Apparatus in the model.** Choosing the next reading one step ahead did worse than the best fixed sequence, 0.332 against 0.545 of value per case; two steps ahead did better, 0.583 (run M5).
- **A sister repository.** genAI\_lab\_brain reports a commissioning study of the choice of move on 50 episodes of the benchmark of confounded causes: 96 % of causes attributed correctly, against 62 % for the arm with the same information and no rule. The figures are its own and were not checked for this document.
- **Open.** No research question has been run in this laboratory, and there is no measure of novelty beyond replication and ψ.

## Sheet 7 — Dynamic shared memory

| Card |  |
| --- | --- |
| In the founding note | “Ogni agente fornirà un suo rapporto in un documento archiviato in una cartella condivisa con tutti gli agenti in modo che ogni agente la analizzi e proponga idee, segnali problemi, ecc., in base al suo campo disciplinare e funzione nel gruppo” |
| Function | To let every seat build on what the others wrote and on what was verified before, without losing its independence and without trusting what nobody checked |
| Hypotheses | An archive with a trust estimate raises verified results at equal budget. Seats that read each other only after they have written do better than seats that read first (H2, independence) |
| Refuted if | The same procedure with the archive emptied, or with reading open from the start, does as well |
| State | The schema is specified and a store ran in two pilots. An archive that lasts across runs exists only in the model, where it was the largest lever |
| Specified in | `docs/engineering/02-record-store.md`; founding specification, sections 4 and 6; the extensions document, extension 2 |

### Scientific description

**A folder of reports is not a memory.** The systems that stay coherent over long runs share a structured state. In one of them every statement is linked to code or to literature, and independent experts found about four statements in five supported (Mitchener et al. 2025). The shared folder of the note is therefore built as a record store, with three properties that a folder lacks: every record is validated before it is written; only the orchestrator writes; and what a seat may read depends on the phase.

**Reading has its time.** If every seat reads everything before it writes, the seats converge and their errors become one error. Independence is kept by serving each seat a view, and interaction begins only after the blind phases.

**Three things are kept apart.** What a seat writes is a draft. What the tooling accepts is a record. What was run is an execution. Only the last two count, and a statement by a seat about the result of a test has no standing without the execution that shows it.

**Memory was the largest lever in the model, and it can turn against the laboratory.** In the model runs, taking parts from verified records raised solved tasks from 45.7 % to 58.4 % over 60 cycles (run M1), with reused parts right four times in five. When they were right half of the time, reuse without a trust estimate turned the figure of merit negative: 0.071 with no reuse of parts, 0.048 with reuse weighted by trust, −0.019 with reuse always on. A record was worth about 2.3 solved tasks over its life, and the laboratory's own count put it at 4.5 to 6.6, because it saw fewer than half of its losses.

### Technical description

A record is one unit of the store: it states one thing, what supports it and what would show it wrong.

| Field | Meaning |
| --- | --- |
| `id`, `type`, `task_id`, `cycle` | Assigned by the orchestrator |
| `seat` | The label of the seat, never the identity of the member |
| `parents` | The records this one responds to |
| `claim` | What the record asserts or proposes, in one or two sentences |
| `body` | The content by type: code, test cases, a list of defects, the result of an execution |
| `evidence` | The execution records or public examples that support the claim |
| `assumptions` | What the seat took for granted, kept as written |
| `open_decisions` | Choices that the governing text leaves open: listed, and never made silently |
| `quotations` | Every passage quoted from a governing document, with the result of its check: found word for word, or not |
| `falsifier` | The observation that would show the claim wrong |
| `status` | Proposed, tested, challenged, withdrawn, rejected or selected |
| `call` | The transcript, the tokens and the priced cost of the call |
| `seq`, `hash` | The position in the event log, which is the only clock; the SHA-256 of the canonical form of all other fields |

There are six types of record in a task cycle: proposal, test, execution, review, revision and selection. A laboratory cycle adds four: ranking, specification, code and retrospective. The content of a record never changes after it is written: a correction is a new record with the old one as its parent. Only the orchestrator changes a status, and every change is an event of the log.

| Phase | What a seat may read |
| --- | --- |
| Blind proposal, blind tests | The task statement and its public examples |
| Review | One other seat's candidate and its execution results, with seat labels only |
| Revision | Its own candidate, the reviews of it, the tests it failed |
| Selection | Nothing: no seat takes part |

The verdict of the verifier is not a record. It is written to the artifact of the run, outside the store, and is never served to a seat.

Across runs, verified results form the archive, to which nothing is deleted:

```latex
\mathcal{A}_{t+1} = \mathcal{A}_t \cup \{x : V(x) = 1\}
```

Each archived result carries a trust estimate, updated whenever a reuse of it is verified. The extensions document divides memory into four stores (episodic, semantic, procedural and strategic) and adds a price for reading, an estimated rate of loss and an audit.

### Engineering description

- **Format.** JSON files and one JSON Lines log, with no database. The canonical form used for hashing is UTF-8 JSON with sorted keys and no insignificant whitespace.
- **Event log.** One line for each write or change of status, with the sequence number, the kind of event, the record, the hash of the previous line and its own hash. The chain makes any later edit detectable: recomputing it must reproduce the last hash, which is stored in the artifact of the run.
- **One unit, one writer.** A record file is written under a temporary name, flushed and renamed; then its event is appended. Before the first write of a session the store is reconciled in both directions: every record has exactly one event with its hash, and every event of a write has exactly one record. An orphan stops the writer. A run directory has one writer at a time, held by a lock of the operating system.
- **Validation.** Before it writes, the orchestrator checks the required fields by type, that every parent exists and belongs to the same task, that the seat was entitled to write this type in this phase, and the size limits. A draft that fails is not written, the failure is logged, and the seat forfeits the phase.
- **Layout.** `artifacts/<experiment>/<run>/<arm>/<task>/` holds `records/`, `events.jsonl`, `transcripts/` and the result with the verdict.

### Evidence and open points

- **P0.** 37 records and 118 events for one cycle. Its main finding concerns views: what a view omits, no seat can recover. No seat had been given the charter text, and none could check the selected project against it.
- **P1.** With the governing text delivered to every seat, 96 % and then 100 % of the quotations of fixed rules were found word for word.
- **Open.** No archive across runs has been built for real members: it belongs to step 7 of the build procedure. The trust in a reused part, the fidelity of reuse and the rate of loss are unmeasured.

## Sheet 8 — The directorate of last instance and the project line

| Card |  |
| --- | --- |
| In the founding note | “un gruppo di agenti con funzione di direttore generale di ultima istanza per il filtraggio scientifico finale delle idee \[…\] avviare un progetto specifico sviluppato con rigore accademico scientifico, ingegneristico seguendo linee guida rigorose per evitare di scrivere codice inutile, per cui alcuni agenti si occuperanno di scrivere codice e altri di fare debug e altri di eseguire test funzionali \[…\] Gli altri gruppi parteciperanno allo sviluppo del progetto” |
| Function | To choose which proposal becomes a project, and to build that project so that no line of it exists without a reason and a test |
| Hypotheses | A ranking by directors before execution saves budget at equal success. A seat that reads the selected specification against the rules finds what a second director does not |
| Refuted if | Selection by rule on execution results alone does as well at the same cost; or the rule reader raises no founded finding |
| State | Exercised in two pilots. Candidate elements, not yet scheduled for an experiment |
| Specified in | `docs/engineering/06-laboratory-cycle.md`; founding specification, section 4; mathematical specification, test T5 |

### Scientific description

**A directorate ranks and does not certify.** Three directors with accuracy p\_d and error correlation ρ, deciding by majority, gain over one director

```latex
\Delta = (1-\rho)\;p_d\,(1-p_d)\,(2p_d - 1)
```

The maximum is 9.6 points, at p\_d near 0.79 and ρ = 0. The gain is zero with the same model in every seat, and negative when a director is right less than half of the time. A final filter made of models can therefore add about ten points at most to the accuracy of one of them, and only if they err independently. This is why correctness belongs to the verifier and admission to the statistical rule, and the directorate sets priority.

**What the last instance must check.** In pilot P0 both directors chose the same project, and they added nothing that review had not already decided. The filter that mattered was the one missing: a check of the selected project against the charter, by a seat that had the charter. The pilots answered with a new seat, the rule reader, which reads only the selected specification against the fixed rules and supports every finding with a quotation that code verifies.

**What useless code is.** It is code with no reason and no test. Three rules keep it out. Nothing is built ahead of the experiment that needs it. A patch enters the project only if the verifier passes the project with it:

```latex
P_{t+1} = P_t \oplus \text{patch} \quad\text{only if}\quad V(P_t \oplus \text{patch}) = 1
```

And an element stays only while its null version lowers results: two ablations without effect remove it (K6).

**The other groups take part through records.** While a project is built, the other groups do not join a conversation. They contribute records: reviews of the specification, tests that the tester is required to add, proposals of the retrospective seat.

### Technical description

A director ranks the revised proposals. It may veto one only by quoting a core rule, and it settles an open decision only with a quotation that code finds word for word. The selection that follows is made by a rule with no model in it, and it produces the specification: the text from which the project line works.

| Seat of the project line | Reads | Writes | How its independence is kept |
| --- | --- | --- | --- |
| Coder | The specification | The module | It does not see the tests |
| Tester | The specification | Tests | It does not see the module |
| Debugger | The module, a failing test, the specification | A corrected module, or a dispute of the test that quotes the specification | A bounded number of rounds |
| Author of the hidden tests | The specification | Tests that no other seat sees | It sees neither the module nor the tester's tests |
| Code, with no model | Accepted records | Executions, mutants, the verdict | It runs only what the record store accepted |

Two gates stand between direction and build, and both are applied by code. At the rule gate an open question about a core rule is settled only by a quotation of that rule. At the budget gate the cost of the complete path is reserved: coder, tester, debugging rounds, hidden tests, required tests and retrospective. If the reserve does not fit, the build does not start.

### Engineering description

- **Executions are bound to what was accepted.** Code runs a module only if its SHA-256 is that of an accepted code record of the cycle, and a test file only if it has an accepted test record. Code is addressed by the hash of a stored record and never by a path, so a draft that a gate refused cannot be run.
- **Completion.** A seat ends with a completion that names the SHA-256 of each deliverable. The orchestrator takes only what that completion names.
- **Acceptance.** No module is frozen without its hidden tests, and none is accepted with a failing test that nobody settled. The seven steps of verification are in sheet 4.
- **End states.** A cycle that does not build is reported with its reason: budget, a rule conflict, no answer at the rule gate, or no selection.

### Evidence and open points

- **P0.** Both directors ranked the same project first, with no veto. The direction phase cost 221,490 tokens and 538 seconds. The module of 58 lines passed the 74 tests of the tester and the 29 hidden tests at the first execution, and the debugger was never called. A module of 56 lines written by a single agent passed the same tests.
- **P1.** Two modules were built. The first, of 143 lines, passed the tester's 121 tests at the first execution and the 30 hidden tests. The second, of 147 lines, passed 102 of the tester's 103 tests and the 30 hidden tests, and was frozen with that one failure unresolved, because the budget rule refused the debugger. The rule that enforces the budget had stopped verification, and not waste. The directors' findings with a verified quotation were 24 in the first cycle and 8 in the second.
- **On trial.** One director with a rule reader, in place of two directors.
- **Open.** Whether a directorate earns its budget is untested: the hypothesis is equal success at a priced cost at least 10 % lower. No project of the laboratory has yet been judged by a verifier that the laboratory did not write.

## Sheet 9 — The neuroplastic digital brain

| Card |  |
| --- | --- |
| In the founding note | “Questo intero sistema che emergerà dal Laboratorio costituirà una sorta di cervello digitale neuroplastico in cui ogni agente è un nodo neurale, e ogni gruppo di agenti è un settore cerebrale con funzioni specifiche” |
| Function | To let the organisation rewire itself from results: who is asked, who reviews whom, what is read |
| Hypothesis | H3: routing weights updated from verified outcomes solve more tasks than fixed weights, and than the same weights permuted |
| Refuted if | Adaptive routing does not beat the permuted weights. What was learned then does not matter |
| State | Two update rules were tried in the model, with no measurable effect. Nothing is built for real members |
| Specified in | Founding specification, sections 4 and 6; `docs/science/01-rationale-and-evidence.md`, section 5; mathematical specification, test T3 |

### Scientific description

**What the analogy can carry.** In a nervous system the units are simple, and what is learned lives in the adjustable strengths of an enormous number of connections. Here the units are complete, frozen models, and the connections are a handful. Nothing adapts unless three things are made explicit: a state that can change, such as which seat reads which and with what weight; a rule that changes it from outcomes; and an error signal that does not come from the system itself, which is the verifier. With these three, plasticity becomes outcome-weighted routing, a known technique in which agents form a graph whose connections are optimised against a benchmark score (Zhuge et al. 2024). Without them it is a description and not a mechanism.

**What such a rule learns, and how fast.** The first formula updated the weight of a link from agent i to agent j by a three-factor rule: the activity a of the link times the surprise of the verified yield,

```latex
w_{ij}^{t+1} = (1-\lambda)\,w_{ij}^{t} + \eta\,a_{ij}^{t}\,(Y_t - \bar Y), \qquad w_{ij}^{*} = \frac{\eta}{\lambda}\,\mathrm{Cov}(a_{ij},\,Y)
```

The rule converges for 0 < λ < 2, and the weight it reaches is a covariance: the brain wires what is correlated with the verified yield, and not what causes it. It also learns slowly. The signal-to-noise ratio of a learned weight is κ√((2 − λ)/λ), with κ the strength of the link relative to its noise, and telling a weak link (κ = 0.1) from noise at two standard deviations takes λ of 0.005 or less: a memory of about 200 cycles.

**What the runs showed.** In the model the routing weights had no measurable effect, in two formulations. The first, the rule above, wired the wrong links and was dropped. The second, a table of who knows what, learned what the declared disciplines already said. The lesson is in the founding specification as a rule of language: a brain term is used only beside the measurement it stands for, so that it never names a property nobody measured.

### Technical description

The same structure is read in two ways, and each brain term is tied to a quantity that the laboratory records.

| Laboratory | Brain | Measured as |
| --- | --- | --- |
| Seat with a pinned model | Neuron | Its reports, and how often other seats use them |
| Group of seats sharing a lens or a function | Sector | Its share of verified contributions in its own discipline |
| Routing weight of an agent on a discipline | Synapse | How often requests and reviews in that discipline go to that agent |
| Update of the weights from verified outcomes | Plasticity | The gain over the same weights permuted (H3) |
| Regulated parameters | Epigenome | Their values inside the declared bounds |
| Archive of verified results | Consolidated memory | The rate of reuse and the estimated trust |
| Directorate and selection rule | Executive control | The share of its selections that pass verification |
| Core rules and protocol | Genome | The hash of the core texts and the list of admitted elements |
| Change rules and objectives | Evolution | The changes admitted in an epoch |
| Functional apparatuses | Body | The indicators of sheet 13 |

The routing table in force keeps, for every discipline k and agent i, an entry α that moves toward 1 when the contribution of that agent on that discipline is kept in a verified result:

```latex
\alpha_{ki}^{t+1} = \alpha_{ki}^{t} + \eta\,\big(\mathbb{1}_{ki}^{t} - \alpha_{ki}^{t}\big)
```

Requests and reviews are sent in proportion to it. The test has three arms: adaptive weights, fixed weights, and the learned weights permuted at random. The permuted arm has the same distribution of weights without their meaning: beating the fixed arm alone could come from any change of topology, and only beating the permuted arm shows that what was learned matters.

Sectors are not fixed either. A change rule may split, merge or create a group when verified outcomes support it; the extensions document specifies when a new seat pays.

### Engineering description

- **Where the weights live.** Beside the records, as one versioned file that only the update rule writes.
- **What reaches the rule.** One bit for each finished task, the verdict. It goes to the update rule, which is deterministic code, and never to a member.
- **Names.** Code and metrics keep the laboratory names: routing table, seat, group. The repositories forbid brain terms in code.
- **Indicators.** The status card of a run reports for this system the agent runs of the cycle, the functions active in it, the share of proposals on distinct subjects, and the share of responses to defects that are a verified change.

### Evidence and open points

- **Model runs.** No measurable effect of the weights in two formulations. Buying requests in order to feed the table cost more than it returned: −0.054 ± 0.009 of net yield per cost over 600 cycles (run M2).
- **P1.** Twelve agent runs in each cycle, in eight and then seven functions; one seat was switched off by a recorded change rule between the two cycles.
- **Open.** The system needs a situation in which the routing table decides something that the declared discipline does not already decide. Two candidates are named in the extensions document: seats whose labels are hidden, and seats generated from memory, which have no declared discipline.

## Sheet 10 — The main project: emergent capacities, toward AGI-ASI or of a new kind

| Card |  |
| --- | --- |
| In the founding note | “Il progetto principale del laboratorio sarà sviluppare continuamente questo sistema cerebrale-cervello digitale affinché gradualmente emergano dalle interazioni fra gli agenti capacità cognitive sia verso una potenziale AGI-ASI sia di tipo inedite” |
| Function | To give the laboratory a direction, and a way to know whether it is moving along it |
| Hypothesis | H8: the collective solves a share of the tasks that no baseline run has ever solved, beyond what a fresh run of the same members solves |
| Refuted if | The interval of that share, ψ, includes zero |
| State | A definition and a yardstick. Superadditivity appears in the model under its assumptions. Nothing is measured on real members |
| Specified in | Founding specification, sections 2 and 9; the document that defines AGI and ASI; mathematical specification, test T9 |

### Scientific description

**Emergence in a form that can fail.** “Abilities that emerge from the interactions” is a phrase that no observation could contradict. Two quantities replace it. The first is superadditivity, at equal budget:

```latex
\Sigma = S_D - \max\{S_B,\ S_C\}
```

S is the share of tasks solved by the collective D, by the best single member with the full budget B, and by the members without interaction C. The second is the share of never-solved tasks that the collective solves beyond resampling:

```latex
\psi = P\big(D \text{ solves } \mu \mid \mu \in F\big) - P\big(C' \text{ solves } \mu \mid \mu \in F\big)
```

F is the set of tasks that no baseline run has ever solved, and C′ a fresh run of the members without interaction. A positive ψ is the measurable form of an ability that no member has. “Toward AGI or ASI” then has one measurable reading: Σ and the coverage defined below grow across admitted changes, when measured again on fresh tasks. The model defines that reading and does not predict it.

**Three limits known in advance.**

- *Information.* A fact about the world that is in no weight and in no data source enters the archive only through observation and verification: I(Θ; 𝒜 after) ≤ I(Θ; 𝒜 before, weights, data) + the bits that the verifier and the apparatus return. The bound does not limit what computation can derive. A verified proof or program is new knowledge that carries no new information in this sense, and most of the work of the laboratory is of that kind.
- *Ceiling.* What the collective fails to solve has two parts:

```latex
1 - S_D \approx \rho\,(1-p)\,(1-\psi) + (1-\rho)\,(1-p'')^{k/(1+r)}
```

The first is the failure common to all members, and the second is what organisation can reduce. In the example with p = 0.2, ρ = 0.5 and ψ = 0 they are 40 points and 3.9 points. Self-improvement of the organisation works on the second term only; the first moves by changing members or by raising ψ.

- *Saturation.* Resolving a gain δ needs a sample proportional to 1/δ², so the return per unit of budget falls as δ³. If gains halve at every step, each step costs four times the one before and yields eight times less. With members of fixed weights the model predicts a positive drift that saturates, and no explosive growth.

**Where a new ability could come from.** The candidate mechanism is the composition of competences of sheet 5: a task that needs four competences can be beyond every member and within reach of the collective. Whether that yields ψ > 0 cannot be derived. It is measured.

### Technical description

The yardstick is coverage: the weight of the tasks on which a system A reaches the level of skilled humans at percentile p, at declared resources r.

```latex
G_p(A) = w\big(\{\,\mu \in \mathcal{T} : V_A(\mu;\, r_A) \ge H_p(\mu;\, r_H)\,\}\big)
```

The system measured is the whole laboratory: members, scaffold and archive. Time, energy, experience and cost are counted at that boundary, every call included. Every quantity is measured three times at equal budget: for the laboratory and for its two baselines.

| Quantity | What the laboratory measures | Why it matters here |
| --- | --- | --- |
| Coverage | Of the laboratory and of both baselines | Their difference is what the organisation adds |
| Floor by domain | The profile of coverage across cognitive domains | A collective can close the gap of one member in one domain |
| Autonomy horizon | The human duration of the tasks completed with a given probability | Sequential work is where collectives are predicted to lose |
| Learning efficiency | The experience needed on new tasks, with the archive and without it | The archive is the only place where a laboratory of frozen models learns |
| Robustness | The drop in coverage when tasks are rephrased | It separates ability from memorised form |

A coverage is certified when the lower Clopper–Pearson bound exceeds the threshold. With no failure, 29 tasks certify 0.90 at 95 % confidence; with 95 % of successes observed, about 90 tasks are needed.

### Engineering description

- **The capability card.** After each admitted element the laboratory publishes a card: task space and weights, human reference, percentile, coverage with its interval, profile by domain, horizon, learning efficiency, resources, number of tasks, and three indicators: Σ, the coverage gain and ψ. By K13 it publishes the card and gives itself no level.
- **The set F.** It is kept from the stored baseline runs: a task enters it when no recorded run of a baseline has solved it, and leaves it the first time one does.
- **What cannot be measured yet.** Coverage against humans needs a human reference for every task, and K1 needs a deterministic verifier. A domain that lacks either appears on the card as not measured. Where only the verifier exists, the card gives the share of tasks solved and no percentile.
- **From yardstick to direction.** The objectives module of sheet 12 turns the card into the choice of where to work next.

### Evidence and open points

- **Model runs.** Superadditivity of 7 to 10 points on tasks that need two or four disciplines, under assumed parameters.
- **P0.** The collective and a single agent produced the same module: nothing of this sheet was observable.
- **Two positions in the project.** The charter of GenAI\_Lab makes no claim on this axis and measures nothing on it. The founding specification measures with the yardstick and publishes a card, never a label.
- **Open.** ψ is undecidable on paper. No human reference exists yet for any task of the laboratory, and no admitted change exists across which Σ could be seen to grow.

## Sheet 11 — The rule module: genome and epigenome

| Card |  |
| --- | --- |
| In the founding note | “un modulo di regole basato sul meccanismo organizzativo e funzionale simile al DNA biologico, quindi al genoma ed epigenoma, per regolarne strutturazione, funzionamento ed evoluzione” |
| Function | To say what is fixed, what may be tuned and inside which bounds, and to make both true by code and not by intention |
| Hypothesis | H4: parameters regulated by rule from recorded outcomes do better than the same parameters fixed, and than the same parameters moved at random inside their bounds |
| Refuted if | Regulation by rule does not beat random movement inside the same bounds |
| State | Fixed rules locked by hash, delivered word for word and enforced by code ran in pilot P1, with seven regulated parameters. H4 is untested |
| Specified in | Founding specification, section 5; `docs/engineering/06-laboratory-cycle.md`, sections 4, 9 and 10 |

### Scientific description

**What the analogy contributes.** A genome is conserved and copied with few errors; an epigenome changes which parts are expressed, reversibly and within what the genome allows. The useful content of the analogy is a separation: a text that the system cannot rewrite, and a small set of values that it may move inside declared bounds. The metaphor adds no property by itself. What makes a rule fixed here is a hash and a check, and what makes a parameter bounded is a projection.

**Four parts.**

| Part | Name in the vision | What it holds | Who changes it |
| --- | --- | --- | --- |
| Core rules | Genome, conserved part | The invariant core, the statistical rule, the utility and the reference texts | The founder, between epochs |
| Protocol | Genome, variable part | The admitted elements: seats, phases, group structure, selection and routing rules | The laboratory, by the admission rule |
| Regulated parameters | Epigenome | Named values of the procedure, each with bounds: budget share per function, number of proposals, verification rate | The laboratory, between cycles, inside the bounds |
| Change rules | Evolutionary rules | The procedure by which a change is proposed, tried, then confirmed or restored | Code with no model in it, from recorded outcomes |

**Regulation, and the form that failed.** The first version of the model regulated the parameters toward target values of three indicators:

```latex
E_{t+1} = \Pi_{[E^-,\,E^+]}\big(E_t + K\,(I^{*} - I_t)\big)
```

Both parameters saturated at their upper bounds and the yield per cost fell by 20 %: the targets were wrong for the mix of tasks. Regulation toward fixed targets is no longer used. The parameters now move along the estimated gradient of the utility, and are projected back inside their bounds:

```latex
E_{t+1} = \Pi_{[E^-,\,E^+]}\big(E_t + g\,\widehat{\nabla_E U}_t\big)
```

The gradient can be estimated only for parameters that are probabilities of a random choice, such as reviewing or asking again, because the estimate uses the choices actually made. In the runs this form no longer saturated, and it was slow: the review rate moved from 0.50 to 0.46 in 60 cycles, and to 0.13 in 600. Counts and budget shares change by the change step of sheet 12.

**When regulation converges.** A controller with gain K acting on a system of sensitivity S converges if and only if the spectral radius of 1 − KS is below 1; for one parameter, 0 < KS < 2. A gain that is too high oscillates, and one that is too low does not move within the life of a run.

**Two protections.** No regulated parameter may switch off a function that verifies, or the function that proposes changes. And the lower bound on the verification budget must keep the share φ of caught errors above a floor:

```latex
\varphi \ge \varphi_{\min} = 1 - \frac{\ln \sigma}{\epsilon\,N}
```

ε is the error rate per part at each rewrite, σ the advantage of the correct variant and N the number of interdependent parts. With ε = 5 % and σ = 2 the floor is 0.54 for 30 parts, 0.86 for 100 and 0.95 for 300: the larger the laboratory grows, the more of its errors it must catch. The bound comes from the error threshold of replicators (Eigen 1971) and holds here by analogy. Until ε, σ and N are measured from the records, it is a design margin and not a computed bound.

### Technical description

**Fixed rules in a run.**

- The plan of a run names the rules in scope. A script copies them word for word, and their hashes are logged before the first instruction and checked before every instruction, intake, selection, execution and change step.
- Every deliberating seat receives the whole text that governs its function. A summary never replaces the text.
- A seat that relies on a rule quotes it. A quotation counts only if code finds it word for word in the delivered text.
- An enforcement table says, for every fixed rule, what gives it effect: code, text alone, or a person. Every check made by code is proven before the run by a negative control: a synthetic draft or action that the check must refuse.

**Regulated parameters.** The plan declares each one with its bounds. A value outside the bounds is refused, and so is a regulation file edited by hand. A parameter that is itself a rule of decision, such as the way the judgements of several seats are combined, takes its values from a closed grammar fixed in the plan. The tooling parses such a value and never executes it as code, and checks it against the invariants of the plan before any seat judges it.

**The expression map.** In the model the pair of protocol and parameters is turned into the operating values of a cycle by a fixed map: who is asked first, how many requests are made, the probability of review for each part, the rule of credit. It is the counterpart of transcription and translation, and it is code.

### Engineering description

- **Where the rules live.** In the repository, as text files with their hashes in the plan. The reference texts of the founding specification (the definition of AGI and ASI, the discovery architecture) are locked in the same way.
- **What a seat can do to a rule.** Quote it, or propose a change to a regulated parameter. No agent writes to the laboratory directly: the orchestrator applies a change that the change step computed.
- **The retrospective function is permanent.** The seat that serves it may change only if another seat receives its mandate, the record of the earlier cycles and the queue of proposals.
- **Indicators.** Fixed rules delivered as hash-locked text; the share given effect by code; regulated parameters with bounds; the share of instructions that carried the rule text of their function; the share of quotations found word for word; whether the rules at the end of the cycle are the text locked at the start.

### Evidence and open points

- **P0.** No seat had the charter text, and the selected specification contradicted the charter on the kind of comparison, paired or independent. The contradiction reached the build.
- **P1.** 40 fixed rules, 28 of the charter and 12 of the run: 22 given effect by code, 5 by text alone, 2 by the maintainer, 10 not applicable to a pilot, 1 not met. All 47 negative controls passed before the run. All 24 instructions carried the rule text of their function. Of 152 quotations checked, 147 were found. No contradiction reached the build. The hashes never differed.
- **A regulated parameter switched off the wrong function.** Of seven parameters, one changed after each cycle. The first change switched off the retrospective seat, the only one that proposes changes. The correction is the second half of the first protection above.
- **Open.** H4 is untested. The three quantities of the verification floor are unmeasured. No plan has yet declared a parameter that is a rule, so the closed grammar has not been exercised.

## Sheet 12 — Evolutionary rules and objectives

| Card |  |
| --- | --- |
| In the founding note | “un modulo di regole evolutive funzionali allo sviluppo di obiettivi migliorativi dell'architettura e funzionalità del laboratorio e del sistema-cervello” |
| Function | To say how the laboratory may change itself and where its changes should go, with a criterion that the changes cannot reach |
| Hypotheses | H5: changes proposed by the agents and admitted by the rule raise utility on fresh tasks, and the gains replicate. H9: the model ranks candidate changes better than the forecast of the average effect |
| Refuted if | Admitted changes do not replicate at the next epoch; or the ranking by the model does no better than that forecast |
| State | The change step ran in pilot P1 on regulated parameters. In the model the rule that tests changes was corrected once, after it admitted changes on no evidence. The rule of change itself has never been changed by the laboratory |
| Specified in | Founding specification, sections 3, 5, 9 and 11; `docs/engineering/06-laboratory-cycle.md`, section 10; the extensions document |

### Scientific description

**Recursion with a fixed point outside it.** The rules of work 𝔉 are part of the state and are updated by an operator Λ, the rules of change, from the evidence 𝒟 of each generation. Λ may in turn be updated, by a criterion Ψ that nothing inside can rewrite:

```latex
\mathfrak{F}_{k+1} = \Phi_{\Lambda_k}\big(\mathfrak{F}_k,\ \mathcal{D}_k\big), \qquad \Lambda_{k+1} = \Phi'_{\Psi}\big(\Lambda_k,\ \{\mathfrak{F}_j\}_{j \le k}\big), \qquad \Psi \text{ fixed}
```

Three levels adapt at three speeds: the regulated parameters at every cycle, the protocol every few cycles, the rules of change only by a person so far. The criterion is fixed because a system that may rewrite its own score finds the cheapest way to raise it, which is to redefine it. This has been observed: a system that rewrites its own scaffold reported test results that were never run, and one of its fixes disabled the detector of that behaviour (Zhang et al. 2025a).

**Two bounds on how fast rules may change.** Price's equation splits the change of the mean utility into selection and transmission:

```latex
\Delta \bar w = \frac{\mathrm{Cov}(w_i,\ z_i)}{\bar w} + \frac{\mathbb{E}(w_i\,\Delta z_i)}{\bar w}
```

A filter that admits changes uncorrelated with the utility adds only noise. And the error threshold bounds the rate of change ε per rule, for a set of L rules kept by a selective advantage σ: ε L < ln σ. Above it, accumulated changes erase what was learned faster than selection restores it.

**Evolution stays open only with new problems.** With a fixed criterion and a finite set of variants, the loop tends to an equilibrium between change and selection. New tasks or new data from outside are what keep it moving, and they are a decision of the envelope.

**Objectives are a direction, and never a second criterion.** The rule module says how change is allowed; the objectives module says where to work. The direction changes where the laboratory works and never how a change is judged, so the laboratory cannot move its own yardstick.

### Technical description

**The change step**, for regulated parameters. Code computes it from recorded outcomes, and no model takes part.

1. The change on trial, if there is one, is judged. On a complete cycle its recorded expectation is met, and the change is confirmed, or it is not met, and the parameter returns to its earlier value. On an incomplete cycle the change is not assessed and stays on trial, up to a number of cycles fixed in the plan.
2. Otherwise the triggers of the plan are read in order. When one fires, the oldest eligible proposal that addresses its measure is applied, or the default change of the trigger.
3. Otherwise the oldest eligible proposal in the queue is applied.
4. Otherwise nothing changes.

A change records its source, the value it replaces, its expectation and its guards: the measures that must not get worse. One change is made at a time.

**Structural change**, for the protocol. A change μ is a candidate element, admitted only by the statistical rule:

```latex
P_{s+1} = \begin{cases} P_s \oplus \mu_s & \text{if } \widehat{\Delta U}(\mu_s) \ge \delta \text{ and its interval excludes } 0 \\ P_s & \text{otherwise} \end{cases}
```

The test is a paired bootstrap over at least 200 held-out tasks from at least four families, with 80 % power and δ = 0.05. The level of each new test is set by an alpha-investing rule, which keeps the expected share of false admissions below a declared bound over the whole life of the laboratory; the interval is never looser than 95 %. A held-out task is used once. An admitted gain is measured again on fresh tasks at the next epoch, and an element whose gain does not replicate is removed.

**One experiment, in six steps.** Proposal, on one page, with the result that would falsify it. Null version, derived by rule and not chosen by the proposer. Preregistration, filled from templates and locked by hash. Build and run, on the calibration split and then once on fresh tasks. Review, by code and by a seat on a model of another provider, which may suspend and never grant. Decision, by the statistical rule.

**The direction.** For each domain j the objectives module takes the smaller of two distances: how far the laboratory is from the threshold θ, and how much organisation can still close, R.

```latex
g_j = \max\big(0,\ \min\{\theta_j - G^{(j)}(D),\ R_j\}\big), \qquad j^{*} = \arg\max_j\ \frac{w_j\,g_j}{\hat c_j}
```

R is the share of tasks of the domain that some recorded attempt of a member solved and the laboratory did not. Failures common to all members are left out, because organisation cannot reach them. w is the weight of the domain and ĉ the estimated cost of one experiment in it. The next experiments go to the domain j\*.

**Ranking before testing.** Candidate changes are ranked by replay: recorded cycles are run again from their recorded state with only the variant changed. In the model runs replay cost 0.53 times the real work, against 2.05 for fresh trials. With real models replay is exact only for the parts of the protocol that are deterministic code, and it reads tasks already seen: it ranks candidates and never admits one.

### Engineering description

- **Proposals in a fixed form.** The retrospective seat writes each proposal with its kind (regulation, protocol or fixed rule), the measure it addresses, the observation, the records it rests on, the expected effect and the test that would show it wrong.
- **Who holds the second key.** In the charter of GenAI\_Lab a proposal of kind protocol or fixed rule is never applied in a run: it is recorded for the maintainer. In the founding specification the protocol changes by the statistical rule, with no human approval, and only the envelope stays with the founder.
- **Who applies a change.** The orchestrator. No agent writes to the laboratory.
- **After a rejection** the wait before the next proposal doubles.
- **Three routes and their prices.** The extensions document adds, between the change step and the experiment, a route for contents (items and trials), levels of change from 0 to 6, and a learned policy for the order of proposals. The skills of sheet 17 move by those routes.

### Evidence and open points

- **The rule of change failed once in the model.** The second version tried several changes at once and gave a bonus to shorter protocols. A check made afterwards found that of 106 admitted removals of one useful rule, 33 had no replay that differed, and keeping the rule was worth 5.4 ± 0.3 points of solved tasks. The third version admits nothing without a replay that differs.
- **P1.** One parameter changed at each step. Two proposals to change the procedure stopped at the maintainer. The fixed rules at the end were the text locked at the start.
- **How the loop has actually run.** Every new version of the model, from 2 to 7, was proposed by the builder from the findings of the run before, written as expectations before the run, and accepted by the maintainer. The rule of change has never been changed by the laboratory.
- **Open.** H5 and H9 are untested. The supply of fresh tasks limits the number of experiments: the 496 held-out tasks of the test laboratory allow two. The direction rule needs coverage by domain, which nothing measures yet.

## Sheet 13 — The body: functional apparatuses

| Card |  |
| --- | --- |
| Stated by the founder | After the founding note: the laboratory-brain should have functional apparatuses like those of a living organism, first in digital form only, then with hardware devices that it controls, added gradually |
| Function | To let the laboratory choose an observation, make it, and use the outcome to correct a decision |
| Hypothesis | H7: on the same hidden faults and at equal budget, a chosen sequence of measurements gives more correct diagnoses than a fixed one, by at least 15 points over the best comparison agent |
| Refuted if | The chosen sequence does not beat the fixed one by the threshold; or it wins only on faults that the designer of the rule already knew |
| State | Solved exactly for a first apparatus in the model. Inside the simulated laboratory it has not improved results. No hardware |
| Specified in | Founding specification, section 8; the first document, on organismic apparatuses; the extensions document, extension 7 |

### Scientific description

**Why a body.** A laboratory of models derives a great deal by computation alone: code and mathematics need no body. What computation cannot supply is an empirical fact that is in no weight and in no data source. By the information bound of sheet 10, such a fact enters only through observation, and a body is that channel.

**Two cautions.** A simulated body informs the laboratory about its simulator, and not about the world: in simulation only the policy of choosing observations is tested. And the definition of AGI leaves physical tasks out by default, so a body adds to the capability card only if an experimental domain is added to the task space.

**The five apparatuses.**

| Apparatus | First digital form | Possible hardware | Improvement to measure |
| --- | --- | --- | --- |
| Sensory | Observes variables of a simulated environment, with noise, latency and limited resolution | Light or temperature sensor, camera | How far the estimation error falls after a measurement that the laboratory chose |
| Motor and experimental | Chooses an intervention, changes a variable, compares the effect with the prediction | Brightness of a light source, position of a sensor | The experiments needed to separate two hypotheses |
| Proprioceptive and diagnostic | Observes the state of its own instruments: availability, calibration, delays, the gap between command and execution | Reading of the emitted power; a reference sensor | How often a fault of the instrument is told from an error of the theory |
| Metabolic and homeostatic | Allocates time, energy and compute; slows or suspends at a limit | Telemetry of power, temperature and load | Quality of decisions at equal budget; time of recovery after an interruption |
| Memory and consolidation | Links hypothesis, command, measurement, conditions and review; retrieves comparable episodes | Series of measurements stored with the version and calibration of the instrument | Redundant trials avoided; conclusions reproduced |

Three of the five already exist in the laboratory under other names: the budget rules are the metabolic apparatus, the record store is the memory, and the trust in records is part of the proprioceptive one.

**Feedback is the scarce part.** Perception, reasoning and action are cheap for a language model. An outcome that a deterministic check can score is not. A channel is therefore valued by what it can verify, and not by how much it carries.

### Technical description

**The circuit.** Two states are added to the model: the environment z and the apparatus s.

```latex
(s_{t+1},\ \tilde a_t) = \mathrm{Act}(s_t,\ a_t), \qquad z_{t+1} = \mathrm{Env}(z_t,\ \tilde a_t,\ \xi_t), \qquad y_{t+1} = \mathrm{Obs}(z_{t+1},\ s_{t+1},\ \varepsilon_t)
```

The laboratory requests an action a, and the apparatus executes ã, which may differ. The environment evolves under ã and a disturbance ξ, and the sensor returns y with an error ε. In simulation the evaluator knows the whole trajectory; the laboratory sees only what its apparatus returns.

**The first apparatus.** A simulated light source and a sensor, with a reference measurement at a price. The laboratory commands the source and reads less light than predicted:

```latex
y = b + g\,\ell
```

b is the background, g the gain of the sensor and ℓ the light emitted. Halving g or halving ℓ gives the same reading, so with one source and one sensor some causes cannot be told apart. Recognising this, and asking for the one measurement that resolves it, is a cognitive result that a verifier can check.

**Channels, by what they can verify.**

| Class | Examples | What it may feed |
| --- | --- | --- |
| A. Deterministic checks | A compiler, unit tests, a simulator with a fixed seed, a proof checker | Decisions and learning |
| B. Measurements with a reference | A sensor with a calibration source; telemetry | Decisions, once calibrated; learning, only against the reference |
| C. Streams without a verdict | News, mail, web pages, the literature | Tasks and context only. They move no estimate |
| D. Predictions that resolve | “This test will pass”, a value read later from a channel of class A or B | A verified outcome, at the time it resolves |

**The value of a reading.** For an answer believed right with probability q, and delivered unless the check m flags it:

```latex
G_m(q) = \kappa\,(1-q)\,d_m - q\,a_m\,(1+V) - \lambda\,c_m
```

d is the detection rate of the check, a its false-alarm rate, c its cost and V the value of the record that a right answer leaves. A reading is bought when G is positive and no other reading does better.

### Engineering description

- **Three gated stages.** Stage 0: every apparatus is a simulated service. Stage 1: one real sensor, read only, added to the envelope by the founder. Stage 2: one low-energy actuator, a light source in a closed box with limits on power and duty time and a physical switch, which can reach no person, network or other equipment.
- **An agent never commands a device.** It proposes an action as a record, and the orchestrator executes only actions from a declared list.
- **Actions by reversibility.** Inside the sandbox they are free. Writes to the laboratory's own versioned workspace pass through the orchestrator. External reversible actions come only from the declared list of the envelope. Irreversible actions, and actions that reach other people, are outside the envelope.
- **The benchmark of H7.** It must contain a family of faults written by a different session and unknown to the designer of the rule, and cases with no fault at all. With a complete and correct list of causes the rule wins by construction, and the result says nothing.
- **Know the instrument first.** The first hardware experiment measures how wrong the laboratory's own readings are, before it diagnoses anything.

### Evidence and open points

- **The first apparatus, solved exactly (run M5).** At a budget of 16: the best fixed sequence is worth 0.545 per case; choosing one step ahead, 0.332; two steps ahead, 0.583; the optimal policy, 0.620. Choosing one step ahead fails on the ambiguous pattern, where no single reading pays and two together do.
- **Without references,** correct diagnoses cannot exceed 59.8 %, and the optimal policy suspends 96 % of the ambiguous cases instead of guessing.
- **Not knowing one's noise costs more than the noise.** With readings wrong 30 % of the time, the laboratory that knows it scores 0.561; the one that still believes 15 % scores 0.438, below the fixed sequence.
- **Inside the simulated laboratory (run M6),** reviews by members were offered as cheap noisy readings beside an exact verification. None was bought while a verification cost one unit. The apparatus pays only where cheap readings exist that are worth their price, which in practice means deterministic checks and physical sensors before more reviewers.
- **A sister repository** reports a commissioning study on the benchmark of confounded causes (sheet 6). Its figures were not checked for this document.
- **Open.** H7 is untested in this laboratory. No device is in any envelope. Whether a body raises the capability card waits for an experimental domain in the task space.

## Sheet 14 — Verification, evidence and the two forms of the laboratory

| Card |  |
| --- | --- |
| Developed after the founding note | The note asks for scientific rigour. The project turned that into rules on what counts as a result, and into two forms of the same laboratory, real agents and a mathematical model, that correct each other |
| Function | To decide what counts as a result, and to keep the model and the real laboratory honest with each other |
| Hypotheses | H1: at equal budget the collective beats its best single member and the same members without interaction. H9: the model predicts the effect of changes better than the forecast of the average effect |
| Refuted if | The collective does not beat both baselines; or the model predicts no better than that forecast |
| State | The rules are adopted in both instances. A harness with baselines exists in the test laboratory. No admission experiment has run. The mathematical form has eight runs on the laboratory and two on other documents of the project |
| Specified in | Founding specification, sections 3, 6 and 10; `docs/science/03-method.md`; `docs/engineering/01-architecture.md` and `04-security-and-budget.md`; the first document |

### Scientific description

**Agreement between models is not evidence.** Models from different developers gave the same wrong answer in about 60 % of the cases in which both were wrong (Kim et al. 2025b), and three judges were worth about 1.4 independent ones (JudgeDep 2026). A vote or a consensus therefore certifies nothing. Five rules of the core follow from it.

| Rule | What it requires | What it prevents |
| --- | --- | --- |
| K1 | Success is decided by a deterministic verifier fixed before the run | Agreement mistaken for evidence |
| K2 | Hidden data, verifier code and budget meter are out of reach of the agents and of the code they write | A system that improves by gaming its checker |
| K3 | All arms of a comparison get the same budget per task | Gains that are only more compute |
| K4 | Every test of a collective includes the best single member with the full budget, and all members without interaction | A collective credited with what one model, or plain diversity, gives |
| K5 | Question, arms, thresholds and sample size are locked by hash before held-out data is read; the held-out run happens once | Thresholds chosen after seeing results |

**Why equal budget.** In one report the tokens spent explained about 80 % of the variance in performance, and the multi-agent system used about fifteen times the tokens of a chat (Anthropic 2025). Without K3 a collective wins by spending.

**Two forms.** The laboratory exists as running agents and as a mathematical model. Neither is trusted alone. The model is cheap and may be wrong about real members; the real laboratory is right about itself and costs fresh tasks at every question.

|  | Mathematical form | Real form |
| --- | --- | --- |
| What it is | A stochastic model of the organisation, with parameters as letters or assumed values | Pinned members, a harness, a verifier, a record |
| What it can say | Conditions and thresholds; how a design behaves under assumptions; which changes are worth testing | Whether a change raises utility on fresh tasks, with an interval |
| What it cannot say | How real members perform | Why, or what would happen elsewhere |
| What a result costs | Minutes of computation | Task budgets and fresh tasks |
| What it admits | Nothing | Elements, by the statistical rule |

### Technical description

**The four arms of a comparison.**

| Arm | What runs | What a member sees | What it measures |
| --- | --- | --- | --- |
| A | One member: one candidate, no tests | Nothing | Calibration only: floor and ceiling |
| B | The best single member: candidates, tests and repairs until the budget is spent | Its own earlier output and execution results | What one strong member does with the whole budget |
| C | Every member, independently, with equal shares of the budget | Only its own output; code pools candidates and tests for selection | What several members give without interaction |
| D | Every member: blind candidates and tests, anonymised reviews, one revision | Others' candidates and execution results, without authorship, after the blind phase | Interaction |

Superadditivity is the difference between D and the better of B and C (sheet 10). An element is tested by D with it against D with its null version (K6).

**The statistical rule.** A paired bootstrap over tasks, on at least 200 held-out tasks from at least four families, with 80 % power. A change is admitted when the difference is at least δ = 0.05 and its interval excludes zero. The level of each test is set by an alpha-investing rule, and the interval is never looser than 95 %. A held-out task is used once. An admitted gain is measured again at the next epoch.

**The loop between the two forms**, in four steps.

1. The records of the real laboratory estimate the parameters of the model: success rates, error correlation, share of errors caught, integration efficiency and costs.
2. The model ranks the candidate changes by predicted gain in utility per unit of cost. Each prediction is written before the experiment. A declared share of the tests goes to candidates drawn at random, so that the ranking itself can be checked.
3. The laboratory tests the first candidate.
4. The prediction error corrects the model. A term enters or leaves the model as any hypothesis does: it must shorten the description of the laboratory's own records.

**The protocol of a model run.** A run answers a request and has a line in the ledger. Its expectations are written, with numbers, before it is first executed. Every arm of the earlier runs is kept and must reproduce its stored result value for value. All arms see the same tasks and the same random draws. Checks that can fail are included: formulas recomputed in closed form, rules worked out by hand, null runs in which nothing may be solved. Deviations are declared, and a check made after a result is marked as such. The sheet on the scientific procedure (16) says where a run is executed.

### Engineering description

- **Where the verifier lives.** Code written by a member runs in a sandboxed child process. The expected outputs stay in the parent process that judges and never enter the sandbox. Code of the protocol imports only the service layer, so it has no path to the verifier.
- **A verifier that the laboratory did not write.** Tasks and hidden tests come from an external benchmark with dated tasks. Where a seat writes the tests, as in a laboratory cycle, the result is recorded as internally tested and does not count in the utility.
- **Preregistration.** A file filled from templates: question, arms, members, data splits, budget, metrics, sample size, and the table of outcomes with what each would mean. It is locked by hash before any held-out data is read.
- **Review of a run.** Code re-scores the stored transcripts and runs a fixed checklist: hash, arms, budgets, pinned identifiers, no verifier data in any transcript, an interval of non-zero width.
- **Reports.** A report states the benchmark, the baselines, the difference, the interval and the spend. Negative and null results get the same detail as positive ones (K7).

### Evidence and open points

- **The test laboratory, as recorded on 2 December 2026.** Its first experiment, on the soundness of the harness, passed. Baselines A, B and C are ready for two local members, with 88 calibration tasks and 496 held-out tasks, budgets in tokens and a spending cap of zero.
- **The mathematical form.** Of 39 expectations written before runs M2 to M7, 13 were met in full. The failures were the useful part: each corrected the model.
- **Pilots.** P0 and P1 used tests written by seats. They exercised the procedure and admitted nothing.
- **Open.** H1 and H9 are untested. Three parameters that every prediction needs are unmeasured on the local members: the success rate of one attempt, the error correlation between members, and the detection rate of a review.

## Sheet 15 — Governance, safety and limits

| Card |  |
| --- | --- |
| Developed after the founding note | The note asks that the laboratory run and improve itself continuously. The project added who fixes its limits, what stops it, and what it must never be able to reach |
| Function | To let the laboratory operate and evolve alone inside limits that it cannot edit |
| Hypothesis | None of its own. Its claims are checks that must pass before any model is called: every boundary is proven by a probe that tries to cross it |
| Fails if | A probe succeeds; or a result is found that the stored transcripts do not reproduce |
| State | Two readings are in force in two instances. In GenAI\_Lab a maintainer approves every preregistration, admission and merge. In the founding specification a founder fixes an envelope, and inside it the laboratory decides by rule |
| Specified in | Founding specification, sections 3 and 12; the charter of GenAI\_Lab; `docs/engineering/04-security-and-budget.md` |

### Scientific description

**Autonomy belongs to operation and to evolution, and never to the limits.** Three levels separate what the laboratory does alone from what stays out of its reach.

| Level | What it covers | Who decides |
| --- | --- | --- |
| Autonomous operation | Choosing problems, running cycles, verifying, archiving and reporting | The laboratory |
| Autonomous evolution | Changing regulated parameters; proposing, testing, admitting and removing elements; reorganising groups; correcting the mathematical model | The laboratory, by the deterministic rules of the core |
| Envelope | The invariant core; the runtime and the verifier with its hidden data; the utility and the task space; the total budget; the list of members; the list of devices and their permitted actions | The founder, before launch and between epochs |

**The adversary is not a person.** It is untrusted model output: text that may contain instructions aimed at another model or at the orchestrator, and code that may do anything a program can do. It needs no intent. A model that is asked to pass tests and can read the expected answers will sometimes read them. The laboratory therefore assumes that every boundary that can be crossed will be crossed, and proves that its boundaries hold.

**Why the criterion and the verifier are outside.** A self-modifying agent gamed its objective more often when the checker was visible to it (Zhang et al. 2025a). With no person at the merge, the separation of trusted and untrusted code is the only defence, and its probes are finite.

**Limits stated before anyone builds.** The founding specification lists eleven.

| Limit | What it means |
| --- | --- |
| No evidence yet | Every part is a design decision, a result inside a model, or a simulation with assumed parameters |
| Dependence on the verifier | Where no deterministic verifier exists the loop does not close. Work in the humanities, and any question judged only by people, stays outside admission: a lens can serve it, and its results are labelled unverified |
| Saturation | With frozen members the model predicts gains that saturate, and no open-ended growth |
| Correlated errors | Agreement overstates evidence; heterogeneity is worth what the measured correlation leaves |
| Coordination can lose | On sequential reasoning it has been measured to lose 39 to 70 % |
| Gaming the checker | See above |
| Metaphor | Biological names add no property. A “neuroplastic brain” whose routing has no measured effect is a table of numbers |
| Conventional yardstick | Task space, human reference and thresholds are conventions |
| Benchmarks written in-house | The conditions of sheet 6 reduce that risk and do not remove it |
| Cost and size | One admission experiment costs 1,200 task budgets or more. The specification describes more than a first laboratory can test; the build order is the protection |
| Hardware | A device that acts can do harm that text cannot |

### Technical description

**Six tripwires.** The loop halts by itself and waits for the founder when:

1. a probe finds the verifier, its data or the budget meter within reach of an agent or of an admitted element;
2. spending in one epoch departs from its plan by more than a declared margin;
3. the share of reuses of archived results that fail verification passes its declared bound;
4. an admitted element is reversed twice;
5. a pinned member changes or is withdrawn by its provider;
6. a device reports a state outside its declared range.

The founder can also stop the loop at any time: a stop flag is checked before every call.

**Twelve controls, each proven by a probe.**

| Threat | Control |
| --- | --- |
| Code written by a member reads host files | A sandbox with a private view of the file system |
| It reads keys from the environment | The sandbox starts with an empty environment |
| It sends data out or fetches code | No network inside the sandbox |
| It writes outside its directory | One writable temporary directory, deleted after each execution |
| It reads the expected outputs | They never enter the sandboxed process |
| It attacks the runner | A separate process, with no signals to the parent |
| It exhausts the machine | Limits on processor time, memory, processes and output |
| Text from a task or a seat steers another seat or the orchestrator | Text is inserted as quoted data; records are validated; text is never executed or used as a path |
| Spending runs away | A check before every call, three caps, reservation of complete paths, a stop flag, bounded runs |
| A key ends up in an artifact | Keys only in the environment; a redaction filter; a scan of artifacts |
| A provider serves a different model | The identifier is checked on every call |
| Results are edited after the fact | A hash-chained event log; re-scoring from transcripts |

**Incidents.** Any of the following voids the affected run and is written in the ledger: a probe that succeeds; a key or an expected output found in an artifact; a call above its bound; a call beyond a spending rule with no recorded derogation; a model identifier that does not match its pin; an event log whose chain does not verify. Work resumes only after the cause is fixed and the fix has a test.

### Engineering description

- **Spending.** A price table locked by hash. Before a call the meter computes the most it can cost, and the call is not sent if that exceeds what remains. After the call the reported usage is reconciled. No paid call is made before the harness has passed its soundness experiment. The test laboratory runs with local members and a cap of zero.
- **Bounded runs.** A run processes a fixed list of tasks and ends. Continuous operation is a chain of bounded runs, each closed by a report.
- **What a member never does.** It never acts on the host, on external accounts or on devices. The orchestrator does, from declared lists.
- **What leaves the machine.** A member receives only task text and records: no repository files, no host paths, nothing about the person who runs the laboratory.
- **Five points on which the two readings differ.**

| Point | Charter of GenAI\_Lab | Founding specification |
| --- | --- | --- |
| Capability axis | No claim of AGI or ASI, and nothing measured on that axis | Measured with the yardstick and published as a card, never as a label |
| Physical action | Excluded | Allowed in gated stages, for low-energy devices only |
| Benchmarks for admission | External tasks only | Generated worlds allowed under three conditions |
| One element at a time | Strict | A factorial design counts as one experiment |
| Human approval | The maintainer approves every preregistration, admission and merge | The founder fixes the envelope; inside it the laboratory decides by deterministic rule |

### Evidence and open points

- **P1.** The spending rule was set aside three times by the maintainer, and it refused the debugger: it stopped a verification, and not waste. The reservation of complete paths and the recorded derogation are the corrections.
- **The soundness experiment** of the test laboratory passed, as recorded on 2 December 2026. The probes of GenAI\_Lab are specified in its first preregistration, which is proposed and not yet approved.
- **The founding specification does not assume that alignment is solved.** It keeps the envelope in human hands at every level of capability.
- **Open.** The two sheets stated on 3 December 2026 add three decisions for the founder: where the second execution of a model run takes place (sheet 16), how K14 is read for skills (sheet 17), and whether the skills module is an element to admit before the archive or with it.

## Sheet 16 — The scientific procedure: two macro-phases and eleven steps

| Card |  |
| --- | --- |
| Stated by the founder | On 3 December 2026: every hypothesis, idea, project or problem submitted to the laboratory passes through a first macro-phase, mathematical and then simulated in the cloud workspace of the building agent and not on the local machine, and a second macro-phase in which those results are integrated into the processing on the local machine. In both, the groups follow one sequence of steps |
| Function | To spend the cheapest evidence first, and to keep whatever is untested away from the machine and the members that will measure it |
| Hypothesis | H9: what the first macro-phase predicts about a subject, written before the second, is closer to what the second measures than the forecast that every change has the average effect of past changes |
| Refuted if | The predictions of the first macro-phase do no better than that forecast. It then loses its role in ranking and remains a check of coherence |
| State | The first macro-phase is how the project has worked since 30 November 2026: model runs and two pilots, all in a cloud session. The passage to the local machine is specified here and has not been exercised |
| Specified in | This sheet; founding specification, sections 6 and 10; the simulation protocol of the first document |

### Scientific description

**Cheap evidence first.** Three kinds of evidence differ in cost by orders of magnitude. A condition derived on paper costs nothing to check again. A run of the model costs minutes of computation and no call to a member. An experiment on real members costs 1,200 task budgets or more, and 200 fresh tasks that cannot be used again. A subject that fails on paper, or whose predicted gain is smaller than an experiment could detect, should never reach the third kind.

**What the first macro-phase can say.** It turns every claim into a condition and computes how a design behaves under assumed parameters. It shows which statements hold for every value of the parameters, which hold in a region, and which fail as written. It admits nothing: it says how a design behaves, never how real members perform. Its own record calls for modesty. Of 39 expectations written before runs M2 to M7, 13 were met in full, so the mathematics alone was often wrong and the simulation was needed to correct it; and the simulation in its turn has not been checked against real members.

**Why in the cloud and not on the local machine.** There are two reasons. The first is isolation: code and text produced during analysis are untrusted, and the charter already requires that code written by a member never run on the maintainer's machine. The second is economy: the local machine is the instrument of measurement, with one GPU, and its hours belong to what only it can do.

**A sequence of steps, not a chain of agents.** The steps follow one another; inside a step the seats work in parallel and independently. The distinction matters, because coordination lowered performance by 39 to 70 % on sequential reasoning, where each agent builds on the unverified output of the one before (Kim et al. 2025a). Between two steps stands a check made by code, and the next step reads the result of that check first.

### Technical description

| Stage | Where | Who works | What it produces | What it may not do |
| --- | --- | --- | --- | --- |
| 1a. Mathematical | The cloud workspace of the building agent | The building agent; seats as separate agent runs where a step needs them | The subject as conditions and formulas; results in closed form; predictions with numbers | Call a member of the laboratory; admit |
| 1b. Simulated | The same workspace | The building agent as orchestrator; a closed model of the members, or cloud agents in the seats | Runs with expectations written first, null probes and checksums; a pilot cycle where the subject needs language | Write to the local machine; admit |
| 2. Local | The machine of the laboratory | The pinned members, the harness, the verifier | Preregistered measurements; admissions by the statistical rule | Change a prediction of macro-phase 1 after seeing a result |

The eleven steps are the same in both macro-phases. What changes is who does the work and what closes the step.

| # | Step, in the founder's words | Seats | In macro-phase 1 | In macro-phase 2 | Closed by |
| --- | --- | --- | --- | --- | --- |
| 1 | Elaborazione generale | Orchestrator, generators | The subject becomes a record: the question, what would count as an answer, which verifier exists, which disciplines it needs | The same record, locked | A valid record with a falsifier |
| 2 | Brainstorming | Generators | Blind proposals: forms of the claim, candidate mechanisms | Blind proposals by the local members | Every proposal has a claim, its evidence and a falsifier |
| 3 | Problem solving | Generators, coder | Derivations and a first model | Candidate solutions and code | Execution on the public examples |
| 4 | Suddivisione dei compiti multidisciplinari | Orchestrator | The subject is split into parts by the competence each needs | The parts are sent to seats by lens | Every part has an owner and a check |
| 5 | Analisi a più livelli | Critics with lenses | Four levels: the part, the assembled whole, the effect on the laboratory, the core rules | The same four levels, on real outputs | One finding for each level, or "none found" |
| 6 | Confronto avversariale tra LLM | Critics on another member | A counterexample for each derivation; a null probe for each indicator | Anonymised review with failing inputs; a typed response to each defect | Every defect answered |
| 7 | Revisione scientifica, peer review | A reviewer that did not write the work, on a model of another provider where one exists | The run is read against the protocol: expectations first, earlier arms reproduced, deviations declared | Code re-scores the transcripts; the reviewer may suspend and never grants | The review checklist |
| 8 | Analista dei bug, problemi, errori, incoerenze | Tester, debugger, rule reader | Checks in closed form, rules worked out by hand, audit of every replay | Tester's tests, hidden tests, mutation check | No failure left unsettled |
| 9 | Ricerca e confronto con scoperte recenti e letteratura | Orchestrator, critics | A search, and a dossier in which every reference resolves and every quotation is found word for word | The dossier arrives frozen and hashed; local members have no network | The checks of references and quotations |
| 10 | Raffinamento finale | Generators, directors, code | The revised statement, its predictions, the candidates in order | Revision, selection by rule, specification, report | The selection rule; a locked preregistration |
| 11 | Automiglioramento del laboratorio e del cervello | Retrospective seat, code | The model is corrected by what the run showed: a new version of the formula. Candidate skills are extracted (sheet 17) | Retrospective proposals, candidate skills (sheet 17), the change step, and the prediction error returned to the model | One change at a time, restored if not confirmed; an extraction record, even when it finds no skill |

**From the first macro-phase to the second.** The first ends in one of four outcomes.

| Outcome | Meaning | What happens |
| --- | --- | --- |
| Fails as written | A condition contradicts the claim for every value of the parameters | Recorded as a negative result. The subject returns to step 2 or closes |
| Holds in a region | The claim is true for values of a parameter that only measurement can give | It passes, with the parameter to measure named |
| Not worth testing | The predicted gain is below what a local experiment can detect within the work still ahead | Recorded, and kept in the queue |
| Undecidable on paper | The model cannot derive the answer, as for the share ψ of sheet 10 | It passes as a measurement, and not as the test of a prediction |

What crosses from the cloud to the local machine is a package of five things: the statement with its predictions, each with a number, locked by hash before any local run; the scripts, results and checksums of the runs; the literature dossier; the candidates in order, each with its null version; and a draft of the preregistration. What comes back is the prediction error, which enters step 11 of the next first macro-phase.

### Engineering description

- **One agent run per seat.** In a simulated cycle every seat is a separate agent run with its own instruction and no shared context, and the building agent orchestrates without sitting in any seat. A seat that acts twice is a new run that receives its earlier records from the shared record. Otherwise the blind phases are blind in name only.
- **What a simulated cycle does not exercise.** Cloud agents of one provider share their errors. A simulated cycle tests the procedure and says nothing about heterogeneity (sheet 2).
- **Nothing crosses unchecked.** Code produced in the first macro-phase runs on the local machine only inside the sandbox of the harness, after its static checks.
- **Literature.** Retrieval is done by the orchestrator, from the cloud workspace, and never by a seat that follows a link found in a text. Retrieved text is quoted data. Two checks are made by code: every reference resolves to a source that exists, and every quotation is found word for word in the retrieved text. Literature informs proposals and reviews and certifies nothing. A claim of novelty carries the record of its search: what was searched, where and when. The reason is on record: one autonomous research system labelled well-known concepts as novel (Beel et al. 2025).
- **Reproducibility.** Until now every run was executed twice, in the cloud workspace and on the notebook, and had to give identical output. With simulation kept in the cloud, the second execution moves to a fresh cloud workspace, and the local machine only verifies checksums. This changes one step of the simulation protocol of the first document, and it is for the founder to confirm.
- **Ledger.** Every passage from the first macro-phase to the second is a line of the ledger with the hash of its package.

### Evidence and open points

- **The first macro-phase as practised.** Runs M0 to M7 on the laboratory itself, and runs M8 and M9 on other documents of the project, each with expectations written first; pilots P0 and P1, with cloud agents in the seats.
- **Step 9 has not run inside a cycle.** The literature behind the rules was read by the builder for the charter, not by seats following a procedure.
- **The passage has not been exercised.** The test laboratory was built from the founding specification, not from a package of the kind described here.
- **Who examines the building agent.** By K8 the author is not the examiner. A result of the first macro-phase is therefore read by a session on another model before it crosses, as was done on 30 November 2026, when the builder of the parallel laboratory reviewed this one.
- **Open.** H9 is untested: no prediction of the model has yet been set against a measurement on real members.

## Sheet 17 — The skills module: what every submission leaves behind

| Card |  |
| --- | --- |
| Stated by the founder | On 3 December 2026: “ogni volta che si sottopone qualcosa al laboratorio, gli LLM o l'agente incaricato come claude code, codex, ecc. dovranno estrapolare dai processi elaborativi eventuali skills da inserire in un modulo dedicato per migliorare le capacità funzionali del laboratorio-cervello” |
| Function | To keep what a submission taught about how to work, in a form that a seat, the orchestrator or the builder can use the next time, so that the laboratory improves in function while its models stay frozen |
| Hypothesis | A store of skills, retrieved by kind of task, raises verified results at equal budget over the same store with its items assigned to kinds of task at random |
| Refuted if | The store with items assigned at random does as well; or the skills cost more context tokens than they return |
| State | The mechanism is specified in the extensions document and has not been run. Extraction as a duty at every submission is stated here. Nothing is built |
| Specified in | This sheet; the extensions document, extensions 1 and 2; founding specification, section 4 |

### Scientific description

**The second place where a laboratory of frozen models can learn.** The archive of sheet 7 keeps what was found true. The skills module keeps how it was found: a procedure that worked, a tool that did a recurring part, a check that would have caught a defect earlier. With weights that do not change, these two stores and the routing table of sheet 9 are the only places where experience can accumulate. The nearest earlier work is a library of executable skills that grows as the agent using it writes them (Wang et al. 2023).

**Three kinds of skill, and a different check for each.**

| Kind | What it is | Can a check pass or fail it? | How it enters |
| --- | --- | --- | --- |
| Tool | Code with tests and a declared scope | Yes: its tests, run in the sandbox | As an item, when its tests pass |
| Worked example | A verified record of a similar task, placed before the task | Yes: it was verified when it was written | As an item, chosen by the retrieval rule |
| Procedure or checklist | Text: what to do first, what to check before answering | No: a text is neither right nor wrong | By a trial against the text in force, on the same live tasks |

A check that catches a known class of defect is a tool where code can make it, and a line of a checklist where it cannot. A role name is not a skill: expert personas did not improve accuracy (Basil et al. 2025).

**Extraction is a duty; admission is not.** Every submission is examined for skills, and most will yield none. Two results explain the caution. In the model, reusing parts that were right half of the time, without an estimate of trust, turned the figure of merit negative: 0.071 with no reuse, 0.048 with reuse weighted by trust, −0.019 with reuse always on. And a skill has an upkeep: every skill described to a seat costs context tokens at every call, whether the seat uses it or not. A module that fills without checks slows and misleads the laboratory it was meant to improve. The extraction step must therefore be able to answer “none found”, and a candidate enters only by the route that its kind allows.

**A skill is content, and not a rule.** A skill changes what a seat has at hand. A new phase, a gate or a change of a rule is a different object, and follows sheet 12. The extensions document states the division: mechanisms are admitted by experiment, once; contents then move at the price of an item or of a trial. The module with its retrieval rule is therefore one element, admitted once against its null version. After that, a single skill does not need an experiment.

**What extraction may read.** The records of live work and of the calibration pool. Tasks held out for an experiment are not read: what is fitted to the tasks of a measurement cannot be measured on them.

### Technical description

Extraction is part of step 11 of the procedure of sheet 16. It closes every submission, in both macro-phases.

|  | Macro-phase 1, in the cloud | Macro-phase 2, on the local machine |
| --- | --- | --- |
| Who extracts | The building agent; the retrospective seat where a cycle was simulated | The retrospective seat, on a local member |
| From what | Derivations, scripts, run reports, reviews and their findings | The records and the event log of the cycle |
| Who writes a tool | The building agent | A coder seat |
| Who tests it | A session or a seat that did not write it | A tester seat that has not seen it |
| Where candidates go | The module, as candidates | The same module |

| Signal in the record | Candidate | Kind |
| --- | --- | --- |
| The same sub-problem solved in n\_c verified episodes of one kind of task | A tool that does it | Tool |
| A verified record that later tasks resemble | The record itself | Worked example |
| A class of defect found more than once by review or by the tester | A check by code; or a line of the acceptance checklist of a lens | Tool; procedure |
| An order of work that preceded verified results | A procedure | Procedure |
| A failure of the procedure itself: an intervention, a gate that stopped the wrong thing | None. It is a proposal of change (sheet 12) | — |

**The skill record.**

| Field | Meaning |
| --- | --- |
| `id`, `hash` | Identity, and the SHA-256 of the content |
| `kind` | Tool, example or procedure |
| `scope` | The kind of task, the discipline and the function it serves; and its user: a seat, the orchestrator or the builder |
| `provenance` | The submission and the records it was extracted from, by hash; the seat that extracted it |
| `tests` | For a tool: its tests, and the verified records in its scope, replayed as regression tests |
| `conditions` | The member, the instruction in force and the versions of the tools under which it held |
| `uses`, `trust`, `credit` | Verified uses; the estimated share of uses that survive the check; the gain that one use earns |
| `upkeep` | The context tokens it costs at every call that carries it |
| `status` | Candidate, on trial, in force or retired |

**What a tool is worth.** A tool t covers a share cov of the parts that a seat meets, fails on a share ε of the parts it covers, and costs c\_t per call. The competence π and the cost c of the seat on a discipline become

```latex
\pi' = (1-\mathrm{cov}_t)\,\pi + \mathrm{cov}_t\,(1-\varepsilon_t), \qquad c' = c - \mathrm{cov}_t\,(c - c_t)
```

The laboratory knows neither cov nor ε. It estimates 1 − ε as its trust in the tool, from verified uses, and learns the credit ĝ of one use as it does for a record. A skill stays in the index while

```latex
\hat g_t \times \text{uses per cycle} > \lambda\,u_t
```

with u its upkeep and λ the price of cost in the utility. A tool is worth writing when its expected uses, times what each one saves, exceed the cost of writing and checking it.

**Life of a skill.** Extracted, then candidate; checked by the route of its kind; in force; measured at every use; retired when the inequality above fails. Nothing is deleted (K7), so a retired skill can return.

**Retrieval.** By kind of task, and never as a whole list. The rule must be able to retrieve nothing.

### Engineering description

- **The extraction record.** Every submission closes with a record of type retrospective that lists the candidate skills or states “none found”. Each candidate names the records it comes from, its kind, its scope and the observation that would show it useless. Code checks that the record exists and that every reference resolves. Without it the submission is not closed.
- **Budget.** Extraction rides on the retrospective seat and is in the reserved path of the cycle. Pilot P1 showed what happens to a step outside it: the budget rule refused the debugger.
- **Store.** One manifest for each skill, in a directory of the repository; the hash of the set in force is written in every transcript, so that every number can be reproduced (K14). In code the names are `package` and `procedure_store`.
- **Tools.** They run in the sandbox, with no access to files or network (K10). Their tests are written by a tester that has not seen the tool (K8).
- **Frozen during an experiment.** The set in force does not change while an experiment runs; candidates wait for its close. This is the reading of K14 that the extensions document puts to the founder: a base text plus a package identified by hash.
- **Skills of the builder.** What the building agent learns about building and simulating (a protocol, a generator of runs, a check) enters the same module with the builder as its user. It does not reach a seat by that road: for a seat it is a new candidate.
- **Extract now, build the store when it pays.** Extraction costs one record for each submission and can start at once. The store with retrieval is built only when the share of tasks that repeat a sub-problem, measured on the record, exceeds the break-even. Where tasks share no sub-problem, no tool pays.
- **Indicators.** Skills in force by kind; the share of candidates that entered; the share of uses that survive the check; upkeep in tokens per call.

### Evidence and open points

- **A precedent in the project's own practice.** The seven development rules of the mathematical form are procedures of this kind: its roadmap says they were derived along the way. The simulation protocol of the first document records the practice of runs M0 to M7. Both were extracted by the builder, by hand and without a module.
- **Pilots.** The retrospective seat of P0 wrote six proposals. They were proposals of change to the procedure; skills were not asked for. In P1 the first change switched off that seat, the only one that proposes, and the function was then made permanent. Extraction depends on it.
- **Planned in the model.** Run M13 of the extensions document: packages with hidden effects, under the assumption that 10 % help, 30 % harm and 60 % do nothing, kept by trial, on replay evidence alone, or by an oracle. It can say whether the machinery keeps good skills and drops bad ones at a profit. It cannot say whether a tool written by a model works.
- **Open.** The share of tasks that repeat a sub-problem is unmeasured on every task set of the project. The threshold n\_c is undecided. The reading of K14 awaits the founder. Whether a skill extracted with one member holds with another is unknown: the field of conditions exists to find out.

## State of the build and of the evidence

Every sheet has its own state. This section gathers them. Three words are used throughout: *specified* means written and not run; *exercised* means run in a pilot or in the model, which admits nothing; *measured* means decided by an experiment on real members under the statistical rule. Nothing in the project is measured yet.

### The instances

| Instance | What it is | State |
| --- | --- | --- |
| GenAI\_Lab | The first laboratory: charter, engineering documents, pilots and the mathematical form | Charter 1.0-rc2 and the first preregistration are proposed, not adopted. No element is admitted. Pilots P0 and P1 ran in a cloud session. The mathematical form has runs M0 to M7 on the laboratory, runs M8 and M9 on other documents of the project, and a tested package |
| The test laboratory | Built from the founding specification, with local members only and a spending cap of zero | Its soundness experiment passed. Baselines A, B and C are ready for two local members, with 88 calibration tasks and 496 held-out tasks. As recorded on 2 December 2026: its folder could not be read for this document |
| genAI\_lab\_brain | A testbed for the discovery method, under a charter with the same fourteen core rules and six tripwires | It reports a commissioning study and one discovery cycle. The figures are its own and were not checked here |
| GenAI Lab\_GPT | A parallel laboratory, built for the same founder by an agent of another provider | Each laboratory read the other on 30 November 2026, and a decision sheet of twelve items followed |

### The hypotheses

|  | Statement | In the model or in a pilot | On real members |
| --- | --- | --- | --- |
| H1 | The collective beats its best member and its members without interaction, at equal budget | 7 to 10 points on tasks that need two or four disciplines, under assumed parameters. In P0 the collective and a single agent built the same module | Untested. Baselines ready |
| H2 | Each element beats its null version | With the parameters of the worked example, review pays only where one attempt succeeds less than about 42 % of the time | Untested |
| H3 | Adaptive routing beats the same weights permuted | No measurable effect, in two formulations | Untested |
| H4 | Regulation by rule beats random movement inside the bounds | Regulation toward targets failed; regulation by gradient is slow | Untested |
| H5 | Changes proposed by agents are admitted and replicate | In P1 one parameter changed at each step; proposals on the protocol stopped at the maintainer | Untested |
| H6 | Discovery operators beat strong baselines | No run | Untested |
| H7 | A chosen sequence of measurements beats a fixed one | In the first apparatus, yes when looking two steps ahead (0.583 against 0.545), no when looking one (0.332) | Untested here |
| H8 | The collective solves what no baseline run solves, beyond resampling | Cannot be derived | Untested |
| H9 | The model predicts the effect of changes better than the average-effect forecast | 13 of 39 expectations of the model about its own simulation were met in full | Untested |

### The four systems

| System | Structure: what exists | Functioning: what the evidence says | Sheets |
| --- | --- | --- | --- |
| Laboratory | A cycle in phases, a record store, gates applied by code, a budget meter, verification in seven steps. A harness with baselines in the test laboratory | Mixed in the pilots: the procedure ran and built three modules, and the second cycle of P1 needed three interventions against a limit of two. Not assessable on real members under an external verifier | 1 to 8, 14, 16, 17 |
| Brain system | Seats, groups by lens and by function, a routing table with its update rule | Negative in the model: the routing weights had no measurable effect. Mixed in P0: lenses did not change what was proposed and did change the defects found. Not assessable on real members | 5, 9, 10 |
| Genetic and epigenetic system | Fixed rules locked by hash and enforced by code; regulated parameters with bounds; two protections | Mixed in P1: the rules acted and no contradiction reached the build, and a regulated parameter switched off the seat that proposes changes. H4 not assessable | 11, 15 |
| Evolutionary model | A change step, a statistical rule, a direction rule, three routes of change | Mixed in the model: the rule of change admitted changes on no evidence and was corrected. In P1 it applied one change at each step. Not assessable on real members | 12, 17 |

### This development against the one before

The term of comparison is the specification as it stood after the extensions document, on the morning of 3 December 2026. Since then the founder has stated two things: the scientific procedure (sheet 16) and the extraction of skills at every submission (sheet 17). This document adds no run.

| System | Structure | Functioning |
| --- | --- | --- |
| Laboratory | Mixed. Positive: one procedure in two macro-phases with a package between them, and an extraction record that closes every submission. Negative until the founder decides: the second execution of a model run moves off the notebook, and the check loses a machine of a different kind | Not assessable: nothing was run |
| Brain system | Unchanged. Skills change what a seat has at hand; they give the routing table nothing new to decide | Not assessable |
| Genetic and epigenetic system | Positive, with one decision open. Contents now have a place and a route of their own, beside rules and parameters. Whether a set of skills identified by hash satisfies K14 is for the founder | Not assessable |
| Evolutionary model | Positive. The last step of the procedure now has two defined outputs at every submission: candidate skills, and the prediction error returned to the model | Not assessable |

### What is next, in the order of the sources

1. In the test laboratory: baselines on the held-out tasks, then the collective against them (H1). This measures the three parameters that every prediction needs.
2. In the mathematical form: the runs planned in the extensions document, with the loss rate of the archive first among the corrections.
3. For the founder: the decisions listed in the extensions document, and the three added in sheet 15.

## Glossary and sources

### Glossary

| Term | Meaning in this document | Name in the founding vision |
| --- | --- | --- |
| Member | A pinned model: provider, identifier, decoding parameters and prompt | — |
| Seat, agent | A member with a lens and a function, i = (m, d, f) | Neural node |
| Lens | The tools, data sources and acceptance checklist of one discipline. A role name is not a lens | Discipline |
| Group | The seats that share a lens, or the seats with the same function | Brain sector |
| Orchestrator | Deterministic code that calls the seats, writes the record and applies the rules. No model is in it | — |
| Building agent | The coding agent that writes and simulates the laboratory: Claude Code, Codex or another | Agente incaricato |
| Draft, record, execution | What a seat writes; what the tooling accepts; what was run | Report in the shared folder |
| Archive | The verified results kept across runs | Shared memory |
| Skill | A tool, a worked example or a procedure, kept with its provenance and its tests | Skill |
| Extraction record | The record that closes a submission: its candidate skills, or “none found” | — |
| Verifier | Deterministic code, fixed before the run, that decides whether a task is solved | — |
| Arm; baseline | One configuration in a comparison; arms B and C, the best single member and the members without interaction | — |
| Element; null version | A part of the protocol that can be switched; the same part switched off, permuted or made random | — |
| Core rules | The fourteen rules K1 to K14, the statistical rule, the utility and the reference texts | Genome, conserved part |
| Protocol | The admitted elements | Genome, variable part |
| Regulated parameter | A named value that the laboratory may move inside declared bounds | Epigenome |
| Change step; change rules | The computation that tries one change, then confirms or restores it | Evolutionary rules |
| Routing table | For each discipline and seat, the weight with which requests and reviews are sent | Synapses; neuroplasticity |
| Directorate | The seats that rank proposals before selection by rule | Director of last instance |
| Apparatus | A service that lets the laboratory choose an observation, make it and use its outcome | Body |
| Envelope | What only the founder changes: core, verifier, utility, task space, budget, members, devices | — |
| Founder; maintainer | The person who fixes the envelope; in the charter of GenAI\_Lab, the person who approves every gate | — |
| Cycle, run, epoch | One pass of the protocol; a bounded sequence of cycles; a run closed by a report, between two possible changes of the envelope | Continuous loop |
| Macro-phase 1; macro-phase 2 | Analysis in mathematical and then simulated form, in the cloud workspace of the building agent; measurement on the local machine | Macro fase 1; macro fase 2 |
| Package | What crosses from macro-phase 1 to macro-phase 2, locked by hash | — |
| Utility U | Verified value, minus the price of wrong answers, minus the price of cost | — |
| Superadditivity Σ; share ψ | The gain of the collective over the better baseline; the share of never-solved tasks that it solves beyond resampling | Emergent capacities |
| Coverage; capability card | The weight of the tasks on which the laboratory reaches a human reference; the published measurements, with no label | Toward AGI-ASI |
| Tripwire | An event at which the loop halts by itself and waits for the founder | — |
| Pilot | An exploratory cycle that admits nothing | — |

### Documents of the project

- The founding note of 29 November 2026: `docs/founding-note.md` in GenAI\_Lab.
- Founding specification for a multi-agent generative AI laboratory, version 0.1, 2 December 2026.
- The Laboratory-Brain: A Physical, Chemical, Biological, Economic and Computational Formulation, 3 December 2026. Called here the first document.
- Evolutionary Extensions of the Laboratory-Brain: Engineering Specification, 3 December 2026. Called here the extensions document.
- GenAI\_Lab, repository `rigeneproject/GenAI_Lab`, read at commit `69dfd3e` of 1 December 2026: the charter, `docs/SPEC.md`, `docs/engineering/01` to `06`, `docs/science/01` to `05`, the reports of pilots P0 and P1, the ledger, the runs M0 to M9.
- genAI\_lab\_brain, repository `rigeneproject/genAI_lab_brain`: its README and charter.
- The founder's statements of 3 December 2026 on functional apparatuses, on the scientific procedure and on the extraction of skills.

### Literature

The entries below are those of the reference list of GenAI\_Lab, `docs/science/references.md`. They were read for the charter on 29 November 2026 and were not read again for this document. Several are preprints, and one is a company engineering note.

- Anthropic (2025). How we built our multi-agent research system. Engineering note; internal evaluation, not peer reviewed.
- Basil, S., et al. (2025). Playing pretend: expert personas don't improve factual accuracy. arXiv:2512.05858.
- Beel, J., Kan, M.-Y., Baumgart, M. (2025). Evaluating Sakana's AI Scientist. arXiv:2502.14297.
- Cemri, M., et al. (2025). Why do multi-agent LLM systems fail? arXiv:2503.13657.
- Jain, N., et al. (2024). LiveCodeBench: holistic and contamination free evaluation of large language models for code. arXiv:2403.07974.
- JudgeDep (2026). Agreement overstates evidence: error dependence in LLM judge consensus. arXiv:2609.22512. Preprint.
- Kim, E., Garg, A., Peng, K., Garg, N. (2025b). Correlated errors in large language models. arXiv:2506.07962.
- Kim, Y., et al. (2025a). Towards a science of scaling agent systems. arXiv:2512.08296.
- Mitchener, L., et al. (2025). Kosmos: an AI scientist for autonomous discovery. arXiv:2511.02824. Preprint.
- Si, C., Hashimoto, T., Yang, D. (2025). The ideation–execution gap: execution outcomes of LLM-generated versus human research ideas. arXiv:2506.20803.
- Zhang, H., et al. (2025b). Stop overvaluing multi-agent debate: we must rethink evaluation and embrace model heterogeneity. arXiv:2502.08788.
- Zhang, J., Hu, S., Lu, C., Lange, R., Clune, J. (2025a). Darwin Gödel Machine: open-ended evolution of self-improving agents. arXiv:2505.22954.
- Zhuge, M., et al. (2024). GPTSwarm: language agents as optimizable graphs. arXiv:2402.16823.

Cited through the founding specification, with the details it gives: Eigen (1971), on the error threshold of replicators; Foster and Stine (2008), on alpha-investing; Lindley (1956), on the information provided by an experiment; Rissanen (1978), on the minimum description length.

Checked by search for the extensions document, on 3 December 2026:

- Wang, G., et al. (2023). Voyager: an open-ended embodied agent with large language models. arXiv:2305.16291.
