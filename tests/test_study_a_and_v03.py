"""Unit tests for Specification v0.3 sequential statistics, Step 0 correlation, and Study A (B5)."""

import unittest
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from lab import (
    AlphaInvestingStream,
    CalibratedThresholdout,
    alpha_spending_p_series,
    challenger_incumbent_eprocess,
    verify_provider_canary_fingerprint,
)
from evals import compute_step0_error_correlation, holm_bonferroni_adjust
from scripts.run_study_a import execute_study_a_pipeline


class TestSpecV03AndStudyA(unittest.TestCase):
    def test_anytime_eprocess_and_alpha_spending(self):
        # Under null diffs (<= delta_use), e-process shrinks; under strong positive diffs, it grows past 1/alpha_1
        null_res = challenger_incumbent_eprocess([0.0] * 30, delta_use=0.05, bound_B=1.0, bet_lambda=0.25)
        self.assertLess(null_res["final_e_value"], 1.0)

        pos_res = challenger_incumbent_eprocess([0.60] * 40, delta_use=0.15, bound_B=1.0, bet_lambda=0.35)
        alpha_1 = alpha_spending_p_series(1, 0.05)
        self.assertGreater(pos_res["final_e_value"], 1.0 / alpha_1)

        # Sum of p-series spending schedule <= 0.05
        total_spent = sum(alpha_spending_p_series(k, 0.05) for k in range(1, 500))
        self.assertLessEqual(total_spent, 0.050001)

    def test_alpha_investing_and_calibrated_thresholdout(self):
        stream = AlphaInvestingStream(wealth_W0=0.045, payout_omega=0.04)
        self.assertTrue(stream.record_replication_test(e_value=200.0))
        self.assertFalse(stream.record_replication_test(e_value=1.2))

        thr = CalibratedThresholdout(budget_B=3, tolerance_tau=0.05, sigma_noise=0.002, seed=42)
        res_close = thr.query(search_metric=0.90, holdout_metric=0.905)
        self.assertFalse(res_close["leaked_holdout"])
        self.assertEqual(res_close["added_null_variance"], 0.0)

        res_far = thr.query(search_metric=0.90, holdout_metric=0.50)
        self.assertTrue(res_far["leaked_holdout"])
        self.assertGreater(res_far["added_null_variance"], 0.0)
        self.assertEqual(res_far["budget_remaining"], 2)

    def test_canary_drift_detector_and_holm(self):
        base = [f"out_{i}" for i in range(32)]
        drifted = ["changed" if i < 4 else f"out_{i}" for i in range(32)]
        self.assertFalse(verify_provider_canary_fingerprint(base, base)["tripwire_T5_drift"])
        self.assertTrue(verify_provider_canary_fingerprint(base, drifted)["tripwire_T5_drift"])

        adj = holm_bonferroni_adjust({"a": 0.001, "b": 0.020, "c": 0.040})
        self.assertAlmostEqual(adj["a"], 0.003, places=5)
        self.assertAlmostEqual(adj["b"], 0.040, places=5)
        self.assertAlmostEqual(adj["c"], 0.040, places=5)

    def test_step0_and_study_a_reproducibility(self):
        corr = compute_step0_error_correlation({"s1": [1, 0, 1, 0], "s2": [1, 0, 1, 0]})
        self.assertAlmostEqual(corr["mean_rho_err"], 1.0, places=4)
        self.assertFalse(corr["gate_passed"])

        r1 = execute_study_a_pipeline(write_artifacts=False)
        r2 = execute_study_a_pipeline(write_artifacts=False)
        self.assertEqual(r1["bundle_sha256"], r2["bundle_sha256"])
        self.assertTrue(r1["study_a_50ep_benchmark"]["preregistered_15pp_threshold_passed"])
        self.assertEqual(r1["d3_frontier_llm_parity_panel"]["attribution_accuracy"], 1.0)


if __name__ == "__main__":
    unittest.main()
