# Task & Hypothesis Register (`Specification v0.3` — Track A)

Tracks the falsifiable research-policy hypotheses of `genAI_lab_brain` (decoupled from Track B `defining_agi_asi v1.2`).

| ID | Hypothesis | Falsification Criterion | Current Status | Evidence / Signed Run |
| :--- | :--- | :--- | :--- | :--- |
| **Step 0** | **Bounded Failure Correlation ($\hat{\rho}_{\text{err}} \le 0.80$)** | Candidate seat correlation $\hat{\rho}_{\text{err}} > 0.80$ ($\hat{n}_{\mathrm{eff}} < 1.25$) | **PASSED** | `STUDY-A-B5-001` (`N=50`): $\hat{\rho}_{\text{err}} = 0.3688$, $\hat{n}_{\mathrm{eff}} = 1.899$ |
| **H7 (Study A)** | **Apparatus & Choice of Move (`TA1–TA4` on `B5`)** | Choice rule fails to beat non-Lindley heuristics by $\ge +15\text{ pp}$ or ablations show zero effect | **SUPPORTED vs. heuristics & ablations; TIED vs. info-matched frontier LLM at 0 token cost** | `STUDY-A-B5-001` (`N=50`): `Lab_Full_Rule` = **96.0%** vs `D3_NoRule` 62.0% (**+34.0 pp**, $p_{\text{Holm}} = 0.00125$), `Abl1` 76%, `Abl2` 76%, `Abl3` 56%; `D3_Frontier_LLM_Parity` = **10/10** on blinded parity panel |
| **H6 (Study B)** | **Closed-Loop Discovery Operators (`HG1–HG7`, `F1–F3`, MDL)** | Full operator set fails to beat `C4` primary baseline by $\ge +20\%$ on `B1` $2^{5-1}$ factorial study | **Pilot verified (`CYCLE-001`)** | `CYCLE-001`: `CAND-A` (`HG5+HG6`) recovered exact law (`OOD RMSE = 0.01485`), `F1+F2+MDL` blocked overfitted `C2-POWERLAW` (`OOD RMSE = 0.03529`); full 16-config factorial pending |
| **H2** | **Blind Cross-Role Criticism & Disciplinary Lenses** | Removing blind critic or lens does not degrade verified efficiency or holdout usage | **Pilot supported** | `CYCLE-001`: `Blind Critic` pruned 2 MDL-dominated algebraic duplicates, saving **33%** of validation holdout queries ($4/6$ vs $6/6$) |
| **H1** | **Multi-Competence Collective Superadditivity ($\Sigma > 0$)** | Collective fails to beat `C1` (best single member at equal budget) on multi-competence tasks ($m \ge 3$) | **Single-domain parity confirmed; $m \ge 3$ open** | `CYCLE-001` ($m=1$ domain): $\Sigma = 0.00$ binary vs `C1` (`-14.0 bits` MDL compression gain) |
| **H3** | **Paired Routing Update ($W_t$)** | Paired routing $\omega'_{ij}$ does not beat permuted routing matrix | **Infrastructure ready** | `lab/state.py` + `Specification v0.3 §3`; awaits multi-epoch run |
| **H4** | **Bounded Operating Vector Regulation ($E_t$)** | Projected regulation $\Pi_{\mathcal{E}}$ does not beat random box settings | **Infrastructure ready** | `lab/state.py` |
| **H5** | **Envelope-Bounded Release Chain ($\mathcal{E}_k^{\text{rel}}$)** | Zero releases promoted via anytime-valid e-process or `Tripwire T1` breach | **Harness & e-process verified** | `lab/sequential.py` + `evals/isolation.py` (`11/11` tests green) |
