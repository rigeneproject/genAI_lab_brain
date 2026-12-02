"""
Three-timescale mathematical dynamics and analytical laws of the laboratory
(Founding Specification §5–§6 & Lab-Brain Draft 0.3 §3).
"""

import math
from typing import Dict


def boltzmann_weights(estimated_losses: Dict[str, float], theta: float) -> Dict[str, float]:
    """Fast-cycle selector weights proportional to exp(-e_hat / theta)."""
    if theta <= 0:
        raise ValueError("Selection temperature theta must be > 0.")
    min_loss = min(estimated_losses.values())
    raw = {k: math.exp(-(v - min_loss) / theta) for k, v in estimated_losses.items()}
    total = sum(raw.values())
    return {k: round(val / total, 6) for k, val in raw.items()}


def update_routing_matrix(
    w_old: Dict[str, float],
    reused_edges: Dict[str, int],
    verified_yield_Y: float,
    baseline_yield_Ybar: float,
    delta_decay: float = 0.10,
    eta_lr: float = 0.25,
    pinned_edges: tuple[str, ...] = ("Critic->Director",),
) -> Dict[str, float]:
    """
    Medium-cycle routing update (Draft 0.3 §3):
      omega'_{ij} = clip_{[0,1]}((1 - delta) * omega_{ij} + eta * r_{ij} * (Y - Y_bar))
    """
    w_new: Dict[str, float] = {}
    gain = verified_yield_Y - baseline_yield_Ybar
    for edge, w_val in w_old.items():
        if edge in pinned_edges:
            w_new[edge] = w_val
            continue
        r_ij = reused_edges.get(edge, 0)
        updated = (1.0 - delta_decay) * w_val + eta_lr * r_ij * gain
        w_new[edge] = round(min(1.0, max(0.0, updated)), 4)
    return w_new


def project_epigenome(
    current: Dict[str, float],
    updates: Dict[str, float],
    bounds: Dict[str, tuple[float, float]],
) -> Dict[str, float]:
    """Projection Pi_E onto declared box bounds (Founding Spec eq. 2 / Draft 0.3 §3)."""
    projected: Dict[str, float] = {}
    for k, val in current.items():
        lo, hi = bounds[k]
        new_val = val + updates.get(k, 0.0)
        projected[k] = round(min(hi, max(lo, new_val)), 6)
    return projected


def compute_cycle_utility(
    solved_weight_Y: float,
    wrong_delivered_weight_e: float,
    cost_spent_c: float,
    beta_err: float = 1.0,
    beta_c: float = 0.005,
) -> float:
    """Net utility U_t = Y_t - beta_err * e_t - beta_c * c_t (Founding Spec eq. 6)."""
    return round(solved_weight_Y - beta_err * wrong_delivered_weight_e - beta_c * cost_spent_c, 6)


def effective_independent_judgements(n_models: int, error_correlation_rho: float) -> float:
    """Law of Heterogeneity (Founding Spec eq. 9): n_eff = n / (1 + (n - 1)*rho) <= 1/rho."""
    if not (0.0 <= error_correlation_rho <= 1.0):
        raise ValueError("Correlation rho must lie in [0, 1].")
    return n_models / (1.0 + (n_models - 1) * error_correlation_rho)


def eigen_verification_floor(
    error_rate_per_part_eps: float,
    correct_variant_advantage_sigma: float,
    num_interdependent_parts_N: int,
) -> float:
    """Eigen replicator error threshold floor (Founding Spec eq. 4): phi_min = 1 - ln(sigma)/(eps*N)."""
    if error_rate_per_part_eps <= 0 or num_interdependent_parts_N <= 0 or correct_variant_advantage_sigma <= 1.0:
        raise ValueError("Require eps > 0, N > 0, and sigma > 1.")
    return max(0.0, 1.0 - math.log(correct_variant_advantage_sigma) / (error_rate_per_part_eps * num_interdependent_parts_N))


def multidisciplinary_success_rates(
    competence_prob_q: float,
    num_competences_m: int,
    num_members_n: int,
    integration_efficiency_gamma: float = 1.0,
) -> Dict[str, float]:
    """Composition Law (Founding Spec eq. 11): S_1, S_C (no interaction), S_D (collective)."""
    s_1 = competence_prob_q ** num_competences_m
    s_c = 1.0 - (1.0 - s_1) ** num_members_n
    s_d = (integration_efficiency_gamma * (1.0 - (1.0 - competence_prob_q) ** num_members_n)) ** num_competences_m
    return {"S_single": round(s_1, 6), "S_ensemble_no_interaction": round(s_c, 6), "S_collective": round(s_d, 6)}
