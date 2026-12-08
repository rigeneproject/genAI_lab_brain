# `genAI_lab_brain` (Track A — Experimental Multi-Agent Scientific Discovery Testbed)

**Complete Specification `v0.3` Architecture, Executed `CYCLE-001` Pilot & Full `Study A (B5)` Commissioning Suite**  
*Rigene Project — Closed-Loop Scientific Discovery & Research-Policy Evaluation*

`genAI_lab_brain` is the **experimental engineering repository (Track A)** of the Rigene research program, cleanly decoupled from theoretical AGI/ASI capability definitions (**Track B**: [`rigeneproject/defining_agi_asi`](https://github.com/rigeneproject/defining_agi_asi)). It measures—under strict budget parity, isolated external verification, and sequential error control—**which scientific discovery operators and diagnostic control rules actually improve externally replicated results, and by how much**.

---

## What Is Included in `v0.3.0`

1. **Complete Normative Specification `v0.3` ([`docs/lab_specification_v0.3.md`](docs/lab_specification_v0.3.md)):**
   - Full §1–§8 and Appendices A–D with a **collision-free namespaced system glossary** (`env.*`, `lab.*`, `disc.*`, `ver.*`) and plain systems-engineering terminology (retiring unmeasured biological metaphors).
   - **Dual Sequential Error Control:** Anytime-valid Challenger-vs-Incumbent betting martingales ($\mathcal{E}_k^{\text{rel}}$ + $\alpha$-spending) for protocol releases, generalized $\alpha$-investing (`AlphaInvestingStream`) for candidate hypothesis replications, noise-calibrated `Thresholdout` reusable validation holdouts, and 32-item provider-drift canary checks (`Tripwire T5`).
2. **Executed Commissioning Suite — `Step 0` + `Study A` ([`reports/study_a_report.md`](reports/study_a_report.md)):**
   - **Step 0 Error Correlation:** $\hat{\rho}_{\text{err}} = 0.3688 \le 0.80$ ($\hat{n}_{\mathrm{eff}} = 1.899$).
   - **50-Episode Benchmark `B5` (all 5 confounded-cause families + 3 single-element ablations + Holm correction):** `Lab_Full_Rule` achieves **96.0%** cause-attribution accuracy vs. `D1_FixedOrder` (20.0%), `D2_Random` (26.0%), and `D3_NoRule_Parity` (62.0%, **+34.0 pp**, $p_{\text{Holm}} = 0.00125$, exceeding the preregistered $+15\text{ pp}$ bar), while ablating residual adequacy (`Abl1`: 76%), instrument hypotheses (`Abl2`: 76%), or Pearl's causal intervention tag (`Abl3`: 56%) surgically degrades the exact predicted fault families.
   - **Blinded Frontier-LLM Informational-Parity Panel (`D3_Frontier_LLM_Parity`):** Demonstrates that when a frontier reasoning LLM is given identical explicit error models and `obs/int` causal tags, it matches `10/10` attributions—proving that structured state $S_t$ carries the epistemic leverage while deterministic Lindley code delivers the same accuracy at **zero LLM token cost**.
3. **Executed Closed-Loop Discovery Cycle — `CYCLE-001` ([`reports/cycle_001_report.md`](reports/cycle_001_report.md)):**
   - Joint `B5` calibration + `B1` two-regime physical law discovery with 4 isolated subagent transcripts, `F1–F3` SI invariance filters, discrete two-part MDL $Q(h)$, and OOD replication (`RMSE = 0.01485 m/s`).

---

## Quickstart

Requires **Python 3.10+** (zero external dependencies):

```bash
# 1. Run full 11-test verification suite (AST hostile probes, v0.3 e-processes, Thresholdout, Cycle-001 & Study A)
python -m unittest discover -s tests -t . -v

# 2. Reproduce Study A (Step 0 correlation + 50-episode B5 benchmark + ablations + LLM parity scoring)
python scripts/run_study_a.py

# 3. Reproduce Cycle 001 (Phase A sensor calibration + Phase B MDL law discovery & OOD replication)
python scripts/run_cycle_001.py
```

### Desktop IDE (optional)

[`ide/`](ide/) — **Lab Studio**, a Windows desktop IDE for this lab (Electron): editor, integrated PowerShell terminal, one-click lab commands, a chat with local Ollama models, and **Dots** (persistent, proactive local agents with memory, task plans, permissions and an approval queue). Start with `ide/Avvia Lab Studio.cmd`; see [`ide/README.md`](ide/README.md). The Python lab itself still has zero dependencies.

---

## Draft: SPEACE Integration Kernel

- [`docs/SPEACE Integration Kernel and interconnection charter — draft v0.1.md`](docs/SPEACE%20Integration%20Kernel%20and%20interconnection%20charter%20—%20draft%20v0.1.md) — gate, capability lattice, belief channel and revocation for connecting `q_speace` and sibling instances to legitimately open IoT nodes and agents; extends `K1–K14` with `SIK-I0–I8` and tripwires `T7–T10`. Working draft; decisions `D0` (hybrid: one system per project, federation between projects) and `D1` (offline root key, git-replicated signed log) taken.
- [`sik/`](sik/) — zero-dependency reference kernel (gate, capabilities, belief channel, revocation, hash-chained ledger); probes for every invariant in [`tests/test_sik.py`](tests/test_sik.py): `python -m unittest tests.test_sik -v`.
- `EXP-N1` (first afferent link) — hash-locked preregistration [`prereg/prereg_exp_n1.json`](prereg/prereg_exp_n1.json), runner [`scripts/run_exp_n1.py`](scripts/run_exp_n1.py) with a SIK-gated minimal MQTT client in [`transport/`](transport/). Dry run (no network): `python scripts/run_exp_n1.py --dry-run` → `PASS`, artefacts in [`artifacts/exp_n1/dry_run/`](artifacts/exp_n1/dry_run/). **Live run 2026-12-07 on `test.mosquitto.org:8886` (TLS): `PASS`** — C1–C6 all hold; 20/20 owned readings and 7/7 adversarial injections delivered, all 7 attributed to the anonymous node, which was refused depth 1; perception buffer restored exactly after revocation; exact ledger replay (59 entries, head `2ece3782…`). Artefacts in [`artifacts/exp_n1/live_20261207T111905Z/`](artifacts/exp_n1/live_20261207T111905Z/).
- **Charter revision v0.2** (answers seven external reviews; changes in §15): enforcement boundary and runtime egress guard [`transport/egress.py`](transport/egress.py), record-then-grant fail-closed ledger, anomaly window and cell reach table, optional Ed25519 founder key (`pip install .[ed25519]`), root profile [`profiles/speace-cell-v0.2.json`](profiles/speace-cell-v0.2.json). Probes: `python -m unittest tests.test_sik_v02 -v`. The default policy hash is unchanged, so `EXP-N1` still replays.
- Ecosystem map, catalogue-only discovery, agent handle and kernel profiles (charter §14, invariants `SIK-I9–I11`): [`sik/ecosystem_map.py`](sik/ecosystem_map.py), [`sik/discovery.py`](sik/discovery.py) with the gated reader [`transport/http_catalog.py`](transport/http_catalog.py), [`sik/agent.py`](sik/agent.py), [`sik/profile.py`](sik/profile.py) and the root profile [`profiles/speace-cell-v0.1.json`](profiles/speace-cell-v0.1.json). Probes: `python -m unittest tests.test_sik_ecosystem -v`. Standalone home for the kernel: [`rigeneproject/Speace_Integration-Kernel_-SIK-`](https://github.com/rigeneproject/Speace_Integration-Kernel_-SIK-).

---

## Companion Theoretical Track

- **Track B (Operational AGI/ASI Criteria, Two-Sample Certification & Physico-Biological Bounds `v1.2`):** [`rigeneproject/defining_agi_asi`](https://github.com/rigeneproject/defining_agi_asi)
