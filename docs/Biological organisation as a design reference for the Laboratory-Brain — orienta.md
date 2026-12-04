# Biological organisation as a design reference for the Laboratory-Brain

Orientation draft 0.1 · Dec 4, 2026 · @Roberto De Biase

## Abstract and scope

| Card |  |
| --- | --- |
| Stated by the founder | The laboratory-brain is conceived as part of an emerging artificial superorganism (SPEACE), whose "gestation" and ecosystem role should be assessed against those of plants, animals and humans |
| Function of this document | To turn that comparison into measurable quantities and testable hypotheses for the laboratory-brain |
| Main result | Comparative biology supports no single ladder of complexity. It does supply six measurable conditions for calling a group of cooperating units one integrated unit |
| State | Literature-based orientation. No simulation run and no run with real LLMs. Nothing here is admitted under any charter |
| Depends on | `lab_specification_v0.3`; the mathematical formulation of the laboratory-brain; the evolutionary extensions; the companion document *A comparative framing of living beings* (draft v0.2) |

The laboratory-brain is a multi-agent system built, provisioned and maintained by its founder; by the criteria of evolutionary biology it is a cooperative group, not an integrated individual. This document states which measurements would show a move from the first condition towards the second, and which would show none.

The document has three purposes.

1. To extract from comparative biology the findings that constrain the design of the laboratory-brain, each with its source.
2. To map biological processes onto laboratory functions that already exist, and to mark where the mapping is only an analogy.
3. To define six organisational indicators (`ORG1` to `ORG6`), three hypotheses with refutation conditions (`HB1` to `HB3`) and one reporting rule.

What is claimed is limited.

- **No biological equivalence.** The words *organism*, *superorganism*, *gestation*, *metabolism* and *heredity* name engineering functions by analogy. This follows the retirement of metaphors from normative rules in `lab_specification_v0.3`, section 1.
- **No evidence about the laboratory.** Every statement about the laboratory-brain here is a proposal or a prediction. No indicator has been computed.
- **No planetary claim.** The hypothesis of a planetary-scale superorganism is out of scope. The laboratory-brain is treated as the smallest system on which the indicators can be measured at all.
- **Proposed, not normative.** Indicators, thresholds, rules and event fields are proposals to the founder. None changes the charter, the release rule-set or the event schema until admitted by their own route of change.

## Notation and glossary

This document adds no single-letter symbol to the system glossary of `lab_specification_v0.3`. New quantities carry code names (`ORG`, `HB`, `BR`) and multi-letter variable names, and their event fields sit in a new namespace `org.*`.

**Symbols reused unchanged from `lab_specification_v0.3`**

| Symbol | Meaning there | Use here |
| --- | --- | --- |
| M\_t | Append-only hash-chained shared event archive | The hereditary record of the laboratory |
| Γ\_s | Versioned admitted protocol rule-set at release epoch s | The inherited rule-set |
| W\_t, E\_t | Routing matrix; bounded operating vector | Regulated, non-inherited state |
| Δ\_pair | Paired task-level utility difference, challenger minus incumbent | Basis of `ORG3`, `ORG4`, `ORG5` |
| ρ\_err, n\_eff | Pairwise member error correlation; effective independent judgements | Complementarity of unlike units |
| `IC1`–`IC14` | Immutable charter rules | Referenced, never modified |

**Names introduced here**

| Name | Meaning | Unit or range |
| --- | --- | --- |
| Unit | One seat: a model version with a discipline and a function | — |
| Instance | One running laboratory with its own M\_t, W\_t, E\_t and Γ\_s | — |
| Lineage | The chain of instances linked by copy, recorded by parent hash | — |
| Maintenance event | Restart, repair, dependency update, recalibration, re-baselining after provider drift | count |
| Founder action | Any intervention on the instance by a person, outside the declared envelope | count |
| `ORG1`–`ORG6` | Organisational indicators (section on the technical description) | see each |
| `HB1`–`HB3` | Hypotheses of this document | — |
| `BR1` | Reporting rule of this document | — |
| Σ\_sup | Superadditivity as defined in the mathematical formulation: score of the laboratory minus the larger of best member and plain ensemble, at equal cost | score units |

One collision is avoided on purpose. In `lab_specification_v0.3` the letter Σ denotes both the compiled manifest Σ\_i(Γ\_s, E\_t) and a collective indicator. Here the collective indicator is always written Σ\_sup.

## Scientific description

Comparative biology does not rank living beings on one scale; it describes each lineage by a profile and reserves the word *individual* for groups that meet stated conditions. Ten findings follow, each with its source and its consequence for the laboratory-brain. The full comparative treatment is in the companion document.

| # | Finding | Source | Consequence for the laboratory-brain |
| --- | --- | --- | --- |
| F1 | Complexity has several types; a rising trend is well documented for only one | McShea 1996 | No single score ranks versions of the laboratory. Report a profile |
| F2 | Major transitions are changes in how information is stored and transmitted | Maynard Smith and Szathmáry 1995; [Szathmáry 2015](https://doi.org/10.1073/pnas.1421398112) | An improvement counts only if it persists through M\_t and Γ\_s across releases |
| F3 | A transition has two steps: a cooperative group forms, then becomes an integrated entity. The marks of the second are mutual dependence and negligible conflict | [West et al. 2015](https://doi.org/10.1073/pnas.1421402112) | A multi-agent system is at step one by construction. Step two must be measured |
| F4 | Unions of unlike units (egalitarian) gain from complementary functions; unions of like units (fraternal) gain from scale | Queller 1997 | Model families are unlike units. Their value is complementarity, measured by low ρ\_err, not their number |
| F5 | New units of reproduction require high fidelity of reproduction | Szathmáry 2015 | Copying an instance must preserve verified performance, or there is no lineage to improve |
| F6 | Cumulative culture is the transmission and progressive accumulation of beneficial modifications | [Mesoudi and Thornton 2018](https://doi.org/10.1098/rspb.2018.0712) | A ratchet needs faithful transmission and selection. Only verified records may accumulate |
| F7 | Information processing without a centre exists (bacterial collectives, plants). Its reading as cognition is contested | [Lyon et al. 2021](https://doi.org/10.1098/rstb.2019.0750); [Taiz et al. 2019](https://doi.org/10.1016/j.tplants.2019.05.008) | A central directorate is a design choice to be tested against routing-only variants, not a necessity |
| F8 | Humans are about 0.01% of biomass and yet outweigh wild mammals tenfold; impact is not proportional to mass or to complexity | [Bar-On et al. 2018](https://doi.org/10.1073/pnas.1711842115) | The laboratory is a consumer of external resources. Count every input. Impact is not capability |
| F9 | Planetary intelligence is defined as self-maintaining; the present technosphere is described as immature | [Frank et al. 2022](https://doi.org/10.1017/S147355042100029X) | Self-maintenance is a measurable property. Today it is supplied by the founder |
| F10 | A popular claim on tree-to-tree transfer through fungal networks outran its evidence through positive citation bias | [Karst et al. 2023](https://doi.org/10.1038/s41559-023-01986-1) | Rejected and null results stay on record. No claim rests on unverified positive runs |

Two corrections to the founder's starting statement follow from F1 and F3.

- **"Gestation" is not the right term.** Gestation is the nourishment of an embryo inside a viviparous animal. The biological precedent for a union of unlike units is the origin of the eukaryotic cell from an archaeon and a bacterium. The engineering terms are *assembly*, *commissioning* and *integration*.
- **"More complex than plants, animals and humans" is not a measurable statement.** It names no type of complexity (F1). The measurable question is whether the system meets the conditions of F3 and F5.

## Mapping from biological process to laboratory function

Most functions that biology assigns to an organism already have a counterpart in the laboratory's specifications; three do not: governed copying of an instance, measured conflict among units, and any capture of its own energy. The status column uses four values: *exists* (specified in a document read for this draft), *partial*, *absent*, *analogy only*.

| Biological process | Function it serves | Laboratory counterpart | Status |
| --- | --- | --- | --- |
| Heredity with fidelity | Passing a working configuration to the next generation | Rule-set Γ\_s and hash-chained archive M\_t; exact replay of a cycle from its recorded seed | Exists |
| Regulation without change of heredity | Adjusting behaviour to conditions | Operating vector E\_t and routing matrix W\_t | Exists |
| Selection | Keeping variants that do better | Paired challenger-versus-incumbent release test with an anytime-valid e-process | Exists |
| Development in gated stages | Building capacity in an order that limits risk | Commissioning Step 0, Study A, Study B; hardware stages 0 to 2 | Exists |
| Maternal provisioning (matrotrophy, gestation) | External supply to a unit that cannot yet sustain itself | Founder envelope: budget, accounts, hardware, maintenance | Exists; it marks dependence |
| Union of unlike units | Complementary functions | Seats from different model families; blind critics from a distinct family; gate at ρ\_err ≤ 0.80 | Exists |
| Suppression of internal conflict | Aligning the parts with the whole | Blind review, deterministic directorate, external verifier | Exists as mechanism; conflict is not measured |
| Homeostasis and metabolism | Staying within resource limits | Budget guard, shadow price of budget, justified suspension `TA4` | Exists |
| Dormancy (spores, seeds) | Surviving an interruption | Suspension and restart from the archive | Partial: recovery time is listed as a measure, no value reported |
| Cumulative culture | Accumulating verified improvements | Verified records reused across tasks; decay of records modelled | Exists |
| Sensing and acting on an environment | Obtaining facts no computation supplies | Five apparatuses; channel classes A to D; action classes 0 to 3 | Specified; no hardware in any envelope |
| Reproduction by copy (binary fission) | Multiplying the unit | Copy of an instance with its M\_t and Γ\_s | Absent as a governed operation: event schema v0.3 has no lineage field |
| Horizontal gene transfer | Acquiring working parts from another lineage | Transfer of verified records or skills between instances | Partial: a skills module exists; cross-instance transfer was not found in the documents read |
| Decentralised signalling versus a central nervous system | Two ways to coordinate | Routing matrix W\_t versus deterministic directorate | Both exist; the trade-off is untested |
| Quorum sensing | Acting only when enough independent units agree | n\_eff as the effective number of independent judgements | Analogy only |
| Decomposition | Returning failed material to use | Rejected candidates stored with their reason (`IC7`) and used to prune duplicates | Analogy only |
| Autotrophy | Capturing one's own energy | None | Absent by construction |

The mapping is a reading aid. A row marked *exists* says that the laboratory has a mechanism with the same function, not that the mechanism behaves like its biological counterpart.

## Technical description: organisational indicators

Six indicators turn the conditions of findings F3, F5 and F9 into quantities computable from the ledger. They form a read-only card, in the manner of the optional capability yardstick of `lab_specification_v0.3`, section 6: they describe the instance and gate nothing.

| Indicator | Condition measured | Finding | Range | Better is |
| --- | --- | --- | --- | --- |
| `ORG1` Maintenance autonomy | Self-maintenance | F9 | 0 to 1 | Higher |
| `ORG2` Resource closure | Dependence on external supply | F8 | 0 to 1, two components | Higher |
| `ORG3` Internal conflict | Negligible conflict among units | F3 | 0 to 1 | Lower |
| `ORG4` Mutual dependence | Units and whole need each other | F3, F4 | score units | Higher |
| `ORG5` Heredity fidelity | A copy performs like its parent | F5 | 0 to 1 | Higher |
| `ORG6` Net yield per external cost | Useful output per unit of everything supplied from outside | F8 | yield per cost | Higher |

**`ORG1` Maintenance autonomy.** Share of maintenance events in a window that closed without a founder action.

```latex
\mathrm{ORG1} = \frac{N_{\mathrm{auto}}}{N_{\mathrm{auto}} + N_{\mathrm{founder}}}
```

A window with no maintenance event leaves `ORG1` undefined; it is not reported as 1.

**`ORG2` Resource closure.** Two components, reported separately. The energy and material component is zero by construction: every joule and every token is supplied from outside. The informational component is the share of work, in cost units, served from verified records instead of fresh member calls.

```latex
\mathrm{ORG2}_{\mathrm{energy}} = 0, \qquad \mathrm{ORG2}_{\mathrm{info}} = \frac{c_{\mathrm{records}}}{c_{\mathrm{records}} + c_{\mathrm{fresh}}}
```

**`ORG3` Internal conflict.** Share of masked-ablation pairs in which removing a unit's contribution raises the paired utility of the laboratory. Masked ablation on paired tasks is the method `lab_specification_v0.3` already requires for certifying causal contribution.

```latex
\mathrm{ORG3} = \frac{\#\{\,\text{pairs with } U(\text{lab} \setminus i) > U(\text{lab})\,\}}{\#\{\,\text{pairs}\,\}}
```

A value near 0.5 means contributions are indistinguishable from noise; a value near 0 means units rarely work against the whole.

**`ORG4` Mutual dependence.** Two numbers. The first is the superadditivity Σ\_sup: the whole does what no unit and no plain ensemble does. The second is the mean relative loss when one unit is removed.

```latex
\mathrm{ORG4a} = \Sigma_{\mathrm{sup}} = S_{\mathrm{lab}} - \max(S_{\mathrm{best}},\, S_{\mathrm{ensemble}}), \qquad \mathrm{ORG4b} = \frac{1}{n}\sum_{i=1}^{n} \frac{U(\text{lab}) - U(\text{lab} \setminus i)}{U(\text{lab})}
```

Dependence is mutual only if both are positive with a confidence interval above zero.

**`ORG5` Heredity fidelity.** An instance is copied with its Γ\_s and M\_t. Parent and copy run fresh paired tasks in interleaved order. Fidelity is one minus the absolute mean paired difference, scaled by the utility bound B\_U of `lab_specification_v0.3`.

```latex
\mathrm{ORG5} = 1 - \frac{\left|\,\overline{\Delta}_{\mathrm{pair}}(\text{copy},\ \text{parent})\,\right|}{B_U}
```

The accompanying test is an equivalence test with margin δ\_use, the minimum practically useful gain already defined there (default 0.05).

**`ORG6` Net yield per external cost.** The figure of merit of the mathematical formulation, with every externally supplied resource counted: tokens, seconds, joules where measured, and the replays of the search.

```latex
\mathrm{ORG6} = \frac{\sum_t Y_t - \kappa \sum_t X_t}{\sum_t c_t}
```

Here Y, X, κ and c keep the meaning they have in the mathematical formulation: right delivered answers, wrong delivered answers, price of an error, cost. Founder actions are not folded into the cost; they are counted by `ORG1`.

**No thresholds are proposed.** A threshold on any indicator would be arbitrary without data. The only reference values taken from existing specifications are δ\_use = 0.05 for the equivalence margin and "confidence interval above zero" for Σ\_sup. The rest is for the founder to preregister.

## Hypotheses and reporting rule

Three hypotheses follow from the findings; each can be tested first in simulation at no model-call cost, and each has an outcome that would count against it. All three are untested.

| Card | `HB1` Profile, not ladder |
| --- | --- |
| From | F1 |
| Hypothesis | Versions of the laboratory are not ordered identically by the six indicators: at least one pair of versions reverses order between two indicators |
| Refuted if | Every indicator orders every compared pair of versions the same way. A single score would then suffice |
| First test | Compute the indicators that the ledgers of runs M0 to M7 allow, for the seven simulated versions |
| State | Untested. Which indicators those ledgers allow has not been checked |

| Card | `HB2` Complementarity of unlike units |
| --- | --- |
| From | F3, F4 |
| Hypothesis | At equal budget, Σ\_sup falls as ρ\_err among the seats rises. Above the Step 0 gate (ρ\_err > 0.80) the confidence interval of Σ\_sup includes zero |
| Refuted if | Σ\_sup shows no negative dependence on ρ\_err across at least three seat configurations; or Σ\_sup stays positive, interval above zero, at ρ\_err > 0.80 |
| First test | Sweep the common-mode correlation in the simulator, where it is a parameter of the member model |
| State | Untested. Two existing records are consistent with it and do not test it: collective and single-agent builds tied on a single-domain task (Fable P0), and baseline `C1` tied on a single-discipline task in pilot cycle `CYCLE-001` |

| Card | `HB3` A ratchet needs verified heredity |
| --- | --- |
| From | F2, F5, F6 |
| Hypothesis | At fixed cost, a lineage of copies that carries verified records gains verified performance over generations. A lineage that carries unverified records gains less, or loses |
| Refuted if | The verified-records lineage does not exceed a memoryless control, interval above zero; or the unverified-records lineage does as well as the verified one |
| First test | Three arms in simulation: memoryless, verified records only, all records. Requires the copy operation of the engineering section |
| State | Untested. The copy operation does not exist |

**Reporting rule `BR1`.** The laboratory reports the `ORG` card as numbers. It never applies to itself the labels *organism*, *superorganism*, *living* or *integrated individual*. This extends the intent of `IC13`, under which the laboratory publishes numeric cards only and never self-applies the labels AGI, ASI or emergent.

**An outcome against the starting vision is a valid result.** If, with real models, `ORG1` stays near zero and the interval of `ORG4a` includes zero, the laboratory is a tool operated by its founder, and not an integrated unit. The indicators are built so that this can be seen.

## Engineering description

Nothing in this section is in force: it lists what would have to be built and decided for the indicators to be computed, in order of cost.

**Proposed rules.**

- **`PB1` Terms.** Biological words appear in descriptive text only. Rules, field names and code use engineering names, as in `lab_specification_v0.3`.
- **`PB2` The card is read-only.** The `ORG` card is computed outside the seats, from the ledger, once per epoch. It is never an input to a release decision. An indicator that gates admission becomes a target and stops measuring.
- **`PB3` Copy through the orchestrator only.** An instance is copied by one orchestrator operation that records the hash of the parent's ledger head. The copy inherits the parent's holdout ledger: a replication split retired by the parent (`IC5`) is retired for the copy.
- **`PB4` Every maintenance event names its actor.** The schema already lists `founder_envelope` among actors; `ORG1` needs each maintenance event to carry it.
- **`PB5` Reporting rule `BR1`.**

**Proposed event fields.** A new namespace `org.*` beside `env.*`, `lab.*`, `disc.*` and `ver.*`. Adding it requires a schema version change by the schema's own route.

```json
{
  "schema_version": "0.3.0-proposal",
  "actor": "orchestrator",
  "event_type": "org.copy | org.maintenance | org.card",
  "payload": {
    "org.lineage_parent": "<64-hex-sha256 of parent ledger head>",
    "org.maintenance_kind": "restart | repair | dependency_update | recalibration | rebaseline",
    "org.closed_by": "orchestrator | founder_envelope",
    "org.card": {"ORG1": null, "ORG2_info": null, "ORG3": null, "ORG4a": null, "ORG4b": null, "ORG5": null, "ORG6": null}
  }
}
```

**Measurement plan, cheapest first.**

1. **From existing ledgers, no new run.** Check which of `ORG2_info` and `ORG6` the ledgers of runs M0 to M7 allow, and compute them. Run the first test of `HB1`.
2. **In simulation, existing code.** Sweep the common-mode correlation for `HB2`.
3. **In simulation, new code.** Write the copy operation and `ORG5`. Run the three arms of `HB3`.
4. **With real LLMs.** Only after Step 0 and Study A of the commissioning protocol. Compute `ORG1`, `ORG3` and `ORG4` from real ledgers.

**Null probes, to be passed before any figure is reported.**

- A unit that returns noise must drive `ORG3` towards 0.5 and `ORG4b` towards zero.
- A copy whose archive is shuffled must lower `ORG5`.
- A window in which the founder closes every maintenance event must give `ORG1` = 0.

**What is asked of the founder.**

- [ ] Decide whether the `ORG` card is wanted at all, and by which route it would be admitted
- [ ] Decide whether copying an instance is a goal; without it `ORG5` and `HB3` have no object
- [ ] Preregister thresholds, if any, before the first computation

## Evidence and open points

There is no evidence about the laboratory in this document: it rests on literature and on a reading of the project's specifications.

- **No indicator has been computed.** `ORG1` to `ORG6` are definitions. Whether existing ledgers hold the fields they need is unchecked.
- **Partial reading of the project documents.** `lab_specification_v0.3` was read in full. Of the mathematical formulation, the evolutionary extensions and the reference sheets, only the sections on scope, notation, organismic apparatuses, the digital body and the AGI/ASI criteria were read. The founding specification, the discovery architecture, the two definition drafts and the PDF were not read. Statements marked *absent* in the mapping mean "not found in what was read".
- **Symbol reconciliation is pending.** `ORG6` uses Y, X, κ and c from the mathematical formulation, where `lab_specification_v0.3` writes the price of an error as β\_err. One of the two notations must be chosen before the card enters any schema.
- **`ORG3` measures one kind of conflict.** It detects a unit whose contribution lowers the paired utility. It does not detect collusion among units, or a unit that games its reviewer.
- **`ORG4b` can be negative or unstable** when the utility of the laboratory is near zero. A floor on the denominator is needed.
- **`ORG5` depends on what is copied.** Hosted models can change behind a pinned name; the drift canary of `lab_specification_v0.3`, section 7, applies to parent and copy alike, and a copy made after a drift event is not a copy.
- **The analogy has limits that the indicators do not remove.** A laboratory that scored well on all six would still not reproduce, capture energy or evolve by natural selection. The card describes integration of a designed system, nothing more.
- **Contested science is flagged, not resolved.** Finding F7 rests on the basal-cognition approach, which Taiz and colleagues reject for plants.
- **Literature verification.** For the sources in the first list below, bibliographic data and abstracts were checked, not full texts. Those in the second list are cited from memory.
- **Not peer-reviewed.** This draft was written and checked by one model in one session.

## Sources

**Documents of the project, from `genAI_lab_brain/docs`**

- *Building an autonomous GenAI lab — Specification v0.3 (Complete)* (`lab_specification_v0.3.md`). Read in full.
- *The Laboratory-Brain: A Physical, Chemical, Biological, Economic and Computational Formulation*. Read in part.
- *Evolutionary Extensions of the Laboratory-Brain: Engineering Specification*. Read in part (extension 7).
- *The Agentic Digital Laboratory: Scientific, Technical and Engineering Reference Sheets*. Read in part (sheet 13).

**Companion document**

- [A comparative framing of living beings](https://claude.ai/artifact/MSBhgkLyncB81BEhBKvA4Z), draft v0.2.

**Literature: bibliographic data and abstracts checked**

- Bar-On Y.M., Phillips R., Milo R. (2018). The biomass distribution on Earth. *PNAS* 115, 6506-6511. [doi](https://doi.org/10.1073/pnas.1711842115)
- Frank A., Grinspoon D., Walker S. (2022). Intelligence as a planetary scale process. *Int. J. Astrobiol.* 21, 47-61. [doi](https://doi.org/10.1017/S147355042100029X)
- Karst J., Jones M.D., Hoeksema J.D. (2023). Positive citation bias and overinterpreted results lead to misinformation on common mycorrhizal networks in forests. *Nat. Ecol. Evol.* 7, 501-511. [doi](https://doi.org/10.1038/s41559-023-01986-1)
- Lyon P., Keijzer F., Arendt D., Levin M. (2021). Reframing cognition: getting down to biological basics. *Phil. Trans. R. Soc. B* 376, 20190750. [doi](https://doi.org/10.1098/rstb.2019.0750)
- McShea D.W. (1996). Metazoan complexity and evolution: is there a trend? *Evolution* 50, 477-492. [doi](https://doi.org/10.1111/j.1558-5646.1996.tb03861.x)
- Mesoudi A., Thornton A. (2018). What is cumulative cultural evolution? *Proc. R. Soc. B* 285, 20180712. [doi](https://doi.org/10.1098/rspb.2018.0712)
- Queller D.C. (1997). Cooperators since life began. *Q. Rev. Biol.* 72, 184-188.
- Szathmáry E. (2015). Toward major evolutionary transitions theory 2.0. *PNAS* 112, 10104-10111. [doi](https://doi.org/10.1073/pnas.1421398112)
- Taiz L. et al. (2019). Plants neither possess nor require consciousness. *Trends Plant Sci.* 24, 677-687. [doi](https://doi.org/10.1016/j.tplants.2019.05.008)
- West S.A., Fisher R.M., Gardner A., Kiers E.T. (2015). Major evolutionary transitions in individuality. *PNAS* 112, 10112-10119. [doi](https://doi.org/10.1073/pnas.1421402112)

**Literature: cited from memory, to be verified**

- Maynard Smith J., Szathmáry E. (1995). *The Major Transitions in Evolution*. Oxford University Press.
