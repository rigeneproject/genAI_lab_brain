"""
Step 0 — Pairwise Error Correlation (rho_err) and Effective Ensemble Size (n_eff) Gate
(Specification v0.3 §8 & Founding Specification eq. 9, 12).

Estimates empirical failure correlation across candidate seats BEFORE investing budget
in collective multi-agent orchestration.
"""

from typing import Any, Dict, List
from lab.state import effective_independent_judgements


def compute_step0_error_correlation(
    binary_outcomes_by_seat: Dict[str, List[int]],
    max_admissible_rho: float = 0.80,
) -> Dict[str, Any]:
    """
    Given a dict mapping seat_id -> list of {0, 1} task success indicators across M shared tasks,
    computes per-seat accuracy, pairwise Pearson error correlation on failure indicators e_i = 1 - s_i,
    mean pairwise correlation rho_hat, effective independent judgements n_eff, and common-failure floor.
    """
    seats = list(binary_outcomes_by_seat.keys())
    if len(seats) < 2:
        raise ValueError("Step 0 requires at least 2 candidate seats.")
    n_tasks = len(binary_outcomes_by_seat[seats[0]])
    if n_tasks == 0 or any(len(v) != n_tasks for v in binary_outcomes_by_seat.values()):
        raise ValueError("All seats must be evaluated on the exact same non-empty task list.")

    failures = {s: [1 - int(x) for x in binary_outcomes_by_seat[s]] for s in seats}
    accuracies = {s: round(sum(binary_outcomes_by_seat[s]) / n_tasks, 4) for s in seats}

    pairwise_corrs: Dict[str, float] = {}
    corr_vals: List[float] = []
    for idx_a in range(len(seats)):
        for idx_b in range(idx_a + 1, len(seats)):
            sa, sb = seats[idx_a], seats[idx_b]
            fa, fb = failures[sa], failures[sb]
            ma = sum(fa) / n_tasks
            mb = sum(fb) / n_tasks
            va = sum((x - ma) ** 2 for x in fa) / n_tasks
            vb = sum((x - mb) ** 2 for x in fb) / n_tasks
            if va < 1e-12 or vb < 1e-12:
                r_ab = 0.0
            else:
                cov = sum((fa[t] - ma) * (fb[t] - mb) for t in range(n_tasks)) / n_tasks
                r_ab = max(0.0, min(1.0, cov / ((va * vb) ** 0.5)))
            pairwise_corrs[f"{sa}__vs__{sb}"] = round(r_ab, 4)
            corr_vals.append(r_ab)

    rho_hat = sum(corr_vals) / len(corr_vals)
    n_seats = len(seats)
    n_eff = effective_independent_judgements(n_seats, rho_hat)
    common_all_fail_rate = sum(
        1 for t in range(n_tasks) if all(failures[s][t] == 1 for s in seats)
    ) / n_tasks

    return {
        "n_seats": n_seats,
        "n_calibration_tasks": n_tasks,
        "per_seat_accuracy": accuracies,
        "pairwise_failure_correlations": pairwise_corrs,
        "mean_rho_err": round(rho_hat, 4),
        "effective_independent_judgements_n_eff": round(n_eff, 4),
        "empirical_common_failure_floor": round(common_all_fail_rate, 4),
        "gate_passed": rho_hat <= max_admissible_rho,
    }
