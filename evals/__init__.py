"""
Evaluation, Sandbox Isolation, Apparatus Simulator & Deterministic Verifier (`evals/`).
Belongs to the immutable Founder Envelope (K1, K2, K11). Never imported by `core/` or `candidates/`.
"""

from .isolation import IsolationBreachError, verify_module_source_isolation, scan_directory_isolation
from .apparatus import ThermoFluidApparatus, run_phase_a_b5_test
from .filters import check_F1_viscous_limit, check_F2_dimensional_consistency, check_F3_principles
from .mdl import compute_mdl_Q, count_grammar_tokens, eval_safe_formula
from .baselines import fit_classical_power_law_C2, DeterministicStubMember
from .verifier import HoldoutLedger, IsolatedVerifier, clopper_pearson_lower_bound
from .step0_correlation import compute_step0_error_correlation
from .study_a_b5 import evaluate_study_a, generate_b5_episodes, holm_bonferroni_adjust

__all__ = [
    "IsolationBreachError",
    "verify_module_source_isolation",
    "scan_directory_isolation",
    "ThermoFluidApparatus",
    "run_phase_a_b5_test",
    "check_F1_viscous_limit",
    "check_F2_dimensional_consistency",
    "check_F3_principles",
    "compute_mdl_Q",
    "count_grammar_tokens",
    "eval_safe_formula",
    "fit_classical_power_law_C2",
    "DeterministicStubMember",
    "HoldoutLedger",
    "IsolatedVerifier",
    "clopper_pearson_lower_bound",
    "compute_step0_error_correlation",
    "evaluate_study_a",
    "generate_b5_episodes",
    "holm_bonferroni_adjust",
]
