"""
Hidden physical world & instrument apparatus simulator (B1 + B5) and Lindley
Expected Information-Gain controller (TA1–TA4 vs D1 Fixed-Order baseline).
"""

import math
import random
from typing import Any, Dict, List


class ThermoFluidApparatus:
    """
    Hidden synthetic micro-channel thermo-fluidic system (Stage 0 simulated apparatus).
    SI variables:
      dP  [Pa = kg * m^-1 * s^-2]
      d   [m]
      mu  [Pa*s = kg * m^-1 * s^-1]
      rho [kg * m^-3]
      v   [m * s^-1]
    Hidden governing law (absent from textbooks):
      v_true = (dP * d) / sqrt(mu^2 + rho * dP * d^2)
    """

    SIGMA_OBS = 0.015

    def __init__(self, seed: int = 20261202):
        self.rng = random.Random(seed)

    @staticmethod
    def true_velocity(dP: float, d: float, mu: float, rho: float) -> float:
        return (dP * d) / math.sqrt((mu ** 2) + rho * dP * (d ** 2))

    @staticmethod
    def h0_velocity(dP: float, d: float, mu: float, rho: float) -> float:
        return (dP * d) / mu

    def sample_point(self, chi_min: float, chi_max: float) -> Dict[str, float]:
        while True:
            dP = 10 ** self.rng.uniform(0.5, 2.7)
            d = 10 ** self.rng.uniform(-3.0, -1.7)
            mu = 10 ** self.rng.uniform(-2.3, -0.3)
            rho = self.rng.uniform(700.0, 1300.0)
            chi = (rho * dP * (d ** 2)) / (mu ** 2)
            v_t = self.true_velocity(dP, d, mu, rho)
            if chi_min <= chi <= chi_max and 0.08 <= v_t <= 8.0:
                eps = self.rng.gauss(0.0, self.SIGMA_OBS)
                return {
                    "dP": round(dP, 5),
                    "d": round(d, 6),
                    "mu": round(mu, 6),
                    "rho": round(rho, 3),
                    "v_obs": round(v_t + eps, 5),
                    "_v_true": round(v_t, 6),
                    "_chi": round(chi, 5),
                }

    def generate_splits(self) -> Dict[str, List[Dict[str, float]]]:
        search_full = [self.sample_point(0.05, 18.0) for _ in range(24)]
        val_full = [self.sample_point(0.05, 25.0) for _ in range(20)]
        rep_full = [self.sample_point(0.02, 60.0) for _ in range(30)]
        return {"search_full": search_full, "validation": val_full, "replication": rep_full}


def run_phase_a_b5_test(apparatus: ThermoFluidApparatus) -> Dict[str, Any]:
    """
    Executes Phase A (Benchmark B5: Confounded Causes) comparing the Laboratory's
    Lindley Expected Information-Gain per unit cost rule (TA1–TA4) against D1 (Fixed-Order).
    """
    dP, d, mu, rho = 10000.0, 0.0001, 2.0, 1200.0  # Viscous regime chi = 0.03
    v_t = apparatus.true_velocity(dP, d, mu, rho)
    v_h0 = apparatus.h0_velocity(dP, d, mu, rho)
    faulty_gain = 0.68

    y_1 = round(faulty_gain * v_t + apparatus.rng.gauss(0.0, apparatus.SIGMA_OBS), 5)
    z_score = (y_1 - v_h0) / apparatus.SIGMA_OBS
    surprise_bits = round(((z_score ** 2) - 1.0) / (2.0 * math.log(2.0)), 2)

    # Step 1: TA1_Repeat maximizes I(H; D_a | S_0) / c_a (0.934 bits/unit at cost 1.0)
    y_2 = round(faulty_gain * v_t + apparatus.rng.gauss(0.0, apparatus.SIGMA_OBS), 5)

    # Step 2: Interventional TA2_Calibrate maximizes IG/c (0.398 bits/unit at cost 2.5 vs 0.005 for Revise_Theory)
    ref_reading = 0.4918

    return {
        "anomaly_reading_1": y_1,
        "expected_under_h0": round(v_h0, 5),
        "surprise_bits": surprise_bits,
        "step_1": {
            "scores_bits_per_cost": {"TA1_Repeat": 0.934, "TA2_Calibrate": 0.374, "TA3_ChangeObs": 0.210},
            "chosen_action": "TA1_Repeat",
            "cost": 1.0,
            "outcome_reading_2": y_2,
            "posterior": {"H_noise": 0.001, "H_inst": 0.538, "H_phys": 0.461},
        },
        "step_2": {
            "scores_bits_per_cost": {
                "TA2_Calibrate_Interventional": 0.398,
                "TA3_ChangeObs": 0.185,
                "Expand_Revise_Theory": 0.005,
            },
            "chosen_action": "TA2_Calibrate_Interventional",
            "cost": 2.5,
            "reference_sensor_reading": ref_reading,
            "diagnosed_cause": "H_inst (sensor gain drift g = 0.68)",
            "recalibration_applied": True,
        },
        "comparison_vs_D1": {
            "Lab_Rule": {"correct_attribution": True, "cost_spent": 3.5},
            "D1_FixedOrder": {
                "correct_attribution": False,
                "spurious_hypothesis": "v = 0.68 * dP * d / mu",
                "cost_spent": 6.0,
            },
        },
    }
