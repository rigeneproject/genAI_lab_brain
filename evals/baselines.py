"""Mandatory classical and deterministic stub baselines (K4, Step 2 Harness)."""

import math
from typing import Any, Dict, List


class DeterministicStubMember:
    """Step 2 Harness stub member: returns a deterministic hypothesis without calling any LLM."""

    def __init__(self, seat_id: str = "stub-seat-0"):
        self.seat_id = seat_id

    def propose(self) -> Dict[str, Any]:
        return {
            "id": "STUB-H0",
            "proposer": self.seat_id,
            "operator": "Stub_Identity",
            "python_expr": "(dP * d) / mu",
            "num_free_params": 0,
            "prediction": "Reference viscous flow v = (dP * d) / mu",
            "refutation": "Systematic deviation at high inertia",
        }


def fit_classical_power_law_C2(search_data: List[Dict[str, float]]) -> Dict[str, Any]:
    """
    Baseline C2: Classical 5-parameter log-linear regression
      log(v) = beta_0 + beta_1*log(dP) + beta_2*log(d) + beta_3*log(mu) + beta_4*log(rho)
    solved exactly via Gaussian elimination on normal equations (zero LLM usage).
    """
    X: List[List[float]] = []
    y: List[float] = []
    for r in search_data:
        X.append([1.0, math.log(r["dP"]), math.log(r["d"]), math.log(r["mu"]), math.log(r["rho"])])
        y.append(math.log(r["v_obs"]))
    p = 5
    XtX = [[sum(X[i][j] * X[i][k] for i in range(len(X))) for k in range(p)] for j in range(p)]
    Xty = [sum(X[i][j] * y[i] for i in range(len(X))) for j in range(p)]
    aug = [XtX[j] + [Xty[j]] for j in range(p)]
    for i in range(p):
        piv = max(range(i, p), key=lambda r_idx: abs(aug[r_idx][i]))
        aug[i], aug[piv] = aug[piv], aug[i]
        div = aug[i][i]
        aug[i] = [val / div for val in aug[i]]
        for r_idx in range(p):
            if r_idx != i:
                factor = aug[r_idx][i]
                aug[r_idx] = [aug[r_idx][c] - factor * aug[i][c] for c in range(p + 1)]
    beta = [aug[i][p] for i in range(p)]
    c0 = math.exp(beta[0])
    expr = f"{c0:.5f} * (dP ** {beta[1]:.4f}) * (d ** {beta[2]:.4f}) * (mu ** {beta[3]:.4f}) * (rho ** {beta[4]:.4f})"
    return {
        "id": "C2-POWERLAW",
        "proposer": "C2_Classical_PowerLaw",
        "operator": "LogLinear_Regression",
        "python_expr": expr,
        "num_free_params": 5,
        "prediction": "Single global power-law scaling across all variables",
        "refutation": "Systematic curvature across viscous-inertial transition and violation of SI dimensional scaling",
    }
