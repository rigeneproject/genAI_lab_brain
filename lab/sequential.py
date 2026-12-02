"""
Sequential statistical validity modules for Specification v0.3 (§5, §7, Appendix B):
  - Paired Challenger-vs-Incumbent betting martingale (anytime-valid e-process)
  - Generalized alpha-investing controller for the hypothesis-replication stream
  - Noise-calibrated Thresholdout reusable validation gate (Dwork et al. 2015)
  - Deterministic provider-drift canary verifier (Tripwire T5)
"""

import hashlib
import math
import random
from dataclasses import dataclass, field
from typing import Dict, List


def challenger_incumbent_eprocess(
    paired_diffs: List[float],
    delta_use: float = 0.05,
    bound_B: float = 2.0,
    bet_lambda: float = 0.25,
) -> Dict[str, float | bool]:
    """
    Anytime-valid betting martingale testing H_0: E[d_i] <= delta_use against H_1: E[d_i] > delta_use
    on paired interleaved tasks d_i = U(Gamma_chal, tau_i) - U(Gamma_inc, tau_i) in [-B, B].
    By Ville's inequality, P_{H_0}(sup_n E_n >= 1/alpha_k) <= alpha_k.
    """
    if not (0.0 < bet_lambda <= 0.5):
        raise ValueError("Betting fraction bet_lambda must lie in (0, 0.5].")
    e_val = 1.0
    max_e = 1.0
    denom = bound_B + abs(delta_use)
    for d_i in paired_diffs:
        clipped = max(-bound_B, min(bound_B, float(d_i)))
        increment = 1.0 + bet_lambda * ((clipped - delta_use) / denom)
        e_val *= max(1e-12, increment)
        if e_val > max_e:
            max_e = e_val
    return {
        "n_pairs": len(paired_diffs),
        "final_e_value": round(e_val, 6),
        "running_max_e_value": round(max_e, 6),
    }


def alpha_spending_p_series(k_index: int, alpha_total: float = 0.05) -> float:
    """Anytime schedule alpha_k = alpha_total * 6 / (pi^2 * k^2), summing to alpha_total."""
    if k_index < 1:
        raise ValueError("Transaction index k_index must be >= 1.")
    return alpha_total * 6.0 / ((math.pi ** 2) * (k_index ** 2))


@dataclass
class AlphaInvestingStream:
    """
    Generalized alpha-investing (Foster & Stine 2008) controlling false discoveries
    across sequential candidate hypothesis replications m = 1, 2, ... (§5.2).
    """
    wealth_W0: float = 0.045
    payout_omega: float = 0.040
    spend_fraction: float = 0.25
    wealth: float = field(init=False)
    history: List[Dict[str, float | bool]] = field(default_factory=list)

    def __post_init__(self) -> None:
        self.wealth = self.wealth_W0

    def next_alpha_allocation(self) -> float:
        if self.wealth <= 1e-9:
            return 0.0
        alpha_m = (self.spend_fraction * self.wealth) / (1.0 + self.spend_fraction * self.wealth)
        return min(0.05, alpha_m)

    def record_replication_test(self, e_value: float) -> bool:
        alpha_m = self.next_alpha_allocation()
        if alpha_m <= 0.0:
            self.history.append({"alpha_m": 0.0, "e_value": e_value, "accepted": False, "wealth_after": 0.0})
            return False
        cost = alpha_m / (1.0 - alpha_m)
        accepted = e_value >= (1.0 / alpha_m)
        self.wealth = max(0.0, self.wealth - cost + (self.payout_omega if accepted else 0.0))
        self.history.append({
            "alpha_m": round(alpha_m, 6),
            "e_value": round(e_value, 4),
            "accepted": accepted,
            "wealth_after": round(self.wealth, 6),
        })
        return accepted


class CalibratedThresholdout:
    """
    Reusable validation holdout gate (Dwork et al. 2015, Appendix B) with explicit
    noise variance reported for downstream null-distribution calibration.
    """

    def __init__(self, budget_B: int = 10, tolerance_tau: float = 0.02, sigma_noise: float = 0.005, seed: int = 2026):
        self.budget_remaining = budget_B
        self.tolerance_tau = tolerance_tau
        self.sigma_noise = sigma_noise
        self._rng = random.Random(seed)

    def _laplace(self, scale: float) -> float:
        u = self._rng.uniform(-0.499999, 0.499999)
        return -scale * (1.0 if u >= 0 else -1.0) * math.log(1.0 - 2.0 * abs(u))

    def query(self, search_metric: float, holdout_metric: float) -> Dict[str, float | bool | int]:
        if self.budget_remaining <= 0:
            raise RuntimeError("Thresholdout adaptive validation budget exhausted; refresh validation split.")
        xi_1 = self._laplace(2.0 * self.sigma_noise)
        gap = abs(holdout_metric - search_metric)
        if gap <= self.tolerance_tau + xi_1:
            return {
                "estimate": round(search_metric, 6),
                "leaked_holdout": False,
                "added_null_variance": 0.0,
                "budget_remaining": self.budget_remaining,
            }
        self.budget_remaining -= 1
        xi_2 = self._laplace(4.0 * self.sigma_noise)
        # Variance of Laplace(b) is 2 * b^2 -> 2 * (4*sigma)^2 = 32 * sigma^2
        return {
            "estimate": round(holdout_metric + xi_2, 6),
            "leaked_holdout": True,
            "added_null_variance": round(32.0 * (self.sigma_noise ** 2), 8),
            "budget_remaining": self.budget_remaining,
        }


def verify_provider_canary_fingerprint(
    reference_outputs: List[str],
    current_outputs: List[str],
    max_mismatch_rate: float = 0.05,
) -> Dict[str, float | str | bool]:
    """Checks 32-item deterministic canary outputs; fires Tripwire T5 if drift exceeds threshold (§7)."""
    if len(reference_outputs) != len(current_outputs) or not reference_outputs:
        raise ValueError("Canary lists must be non-empty and equal length.")
    mismatches = sum(1 for a, b in zip(reference_outputs, current_outputs) if a != b)
    rate = mismatches / len(reference_outputs)
    ref_hash = hashlib.sha256("\n".join(reference_outputs).encode("utf-8")).hexdigest()
    cur_hash = hashlib.sha256("\n".join(current_outputs).encode("utf-8")).hexdigest()
    return {
        "n_canaries": len(reference_outputs),
        "mismatch_rate": round(rate, 4),
        "ref_sha256": ref_hash,
        "cur_sha256": cur_hash,
        "tripwire_T5_drift": rate > max_mismatch_rate,
    }
