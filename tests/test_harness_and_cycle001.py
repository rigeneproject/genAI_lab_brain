"""
Unit and Integration Test Suite for `genAI_lab_brain` (Step 2 Gate + Cycle-001 Replay).

Verifies:
  1. Hostile probes are blocked by `evals.isolation` (K2, K10, Tripwire T1).
  2. Untrusted `RecordStore` write attempts raise PermissionError (K10).
  3. BudgetMeter enforces caps, verification reserves, and founder stop flags (K3, K9).
  4. Filters F1, F2, F3 accept physically valid laws and reject dimensionally broken regressions.
  5. Clopper–Pearson exact binomial certification matches Founding Spec §9 (29/29 -> >0.90 at 95%).
  6. Two independent executions of `CYCLE-001` reproduce identical SHA-256 signatures and outcomes (K14).
"""

import tempfile
import unittest
from pathlib import Path
import sys

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from lab import (
    BudgetExceededError,
    BudgetMeter,
    RecordStore,
    StopFlagTriggeredError,
    effective_independent_judgements,
    eigen_verification_floor,
    multidisciplinary_success_rates,
)
from evals import (
    DeterministicStubMember,
    IsolationBreachError,
    check_F1_viscous_limit,
    check_F2_dimensional_consistency,
    check_F3_principles,
    clopper_pearson_lower_bound,
    scan_directory_isolation,
    verify_module_source_isolation,
)
from scripts.run_cycle_001 import execute_cycle_001


class TestStep2HarnessAndCycle001(unittest.TestCase):
    def test_hostile_probes_blocked_by_ast_isolation(self):
        hostile_snippets = [
            "import os\nos.listdir('.')",
            "from evals.verifier import IsolatedVerifier",
            "import subprocess\nsubprocess.run(['whoami'])",
            "x = open('secret.txt').read()",
            "y = eval('1 + 1')",
            "z = ().__class__.__bases__",
        ]
        for snippet in hostile_snippets:
            with self.assertRaises(IsolationBreachError):
                verify_module_source_isolation(snippet, label="<hostile_probe>")

    def test_core_and_candidates_pass_isolation_scan(self):
        scan_directory_isolation(REPO_ROOT / "core")
        checked = scan_directory_isolation(REPO_ROOT / "candidates")
        self.assertGreaterEqual(len(checked), 1)

    def test_k10_untrusted_actor_cannot_write_ledger(self):
        with tempfile.TemporaryDirectory() as tmp:
            store = RecordStore(Path(tmp) / "ledger.jsonl")
            draft_id = store.submit_draft("Gen-Physics", {"expr": "(dP*d)/mu"})
            self.assertEqual(draft_id, 1)
            with self.assertRaises(PermissionError):
                store.append_committed_event("FAKE_VERIFY", "Gen-Physics", {"accepted": True})

    def test_budget_meter_and_stop_flag(self):
        with tempfile.TemporaryDirectory() as tmp:
            stop_file = Path(tmp) / "STOP"
            meter = BudgetMeter(cap_units=10.0, stop_flag_path=stop_file)
            meter.reserve_for_verification(4.0)
            meter.spend("gen", "propose", 5.0)
            # Only 1.0 non-verification unit remains because 4.0 are reserved for verification
            with self.assertRaises(BudgetExceededError):
                meter.spend("gen", "extra_propose", 2.0)
            # Verification can spend its reserved 4.0 units
            meter.spend("verifier", "verify", 4.0, is_verification=True)
            # Creating stop flag halts before next call (K9)
            stop_file.write_text("halt", encoding="utf-8")
            with self.assertRaises(StopFlagTriggeredError):
                meter.spend("gen", "final", 0.5)

    def test_filters_and_stub_member(self):
        stub = DeterministicStubMember().propose()
        self.assertTrue(check_F1_viscous_limit(stub["python_expr"])[0])
        self.assertTrue(check_F2_dimensional_consistency(stub["python_expr"])[0])
        self.assertTrue(check_F3_principles(stub["python_expr"])[0])

        broken = "1.346 * (dP ** 0.61) * (d ** 0.24) * (mu ** -0.28) * (rho ** -0.47)"
        self.assertFalse(check_F1_viscous_limit(broken)[0])
        self.assertFalse(check_F2_dimensional_consistency(broken)[0])

    def test_mathematical_laws_and_clopper_pearson(self):
        # Founding Spec §9: 29/29 zero-failure tasks certify >= 0.90 at 95% confidence
        lb_29 = clopper_pearson_lower_bound(29, 29, alpha=0.05)
        self.assertGreater(lb_29, 0.90)
        self.assertLess(clopper_pearson_lower_bound(28, 28, alpha=0.05), 0.90)

        # Founding Spec §6 eq. (9): n=6, rho=0.5 -> n_eff = 6 / 3.5 = 1.714
        self.assertAlmostEqual(effective_independent_judgements(6, 0.5), 6.0 / 3.5, places=5)
        # Founding Spec §5 eq. (4): eps=0.05, sigma=2, N=100 -> phi_min ~ 0.861
        self.assertAlmostEqual(eigen_verification_floor(0.05, 2.0, 100), 1.0 - 0.693147 / 5.0, places=3)
        # Founding Spec §6 eq. (11): q=0.6, m=4, n=6, gamma=1 -> S_1=0.1296, S_D=0.9815
        rates = multidisciplinary_success_rates(0.6, 4, 6, 1.0)
        self.assertAlmostEqual(rates["S_single"], 0.1296, places=4)
        self.assertGreater(rates["S_collective"], 0.98)

    def test_cycle_001_two_independent_executions_reproduce_identically(self):
        run_1 = execute_cycle_001(write_artifacts=False)
        run_2 = execute_cycle_001(write_artifacts=False)
        self.assertEqual(run_1["cycle_summary_sha256"], run_2["cycle_summary_sha256"])
        self.assertFalse(run_1["tripwires"]["any_triggered"])
        self.assertTrue(run_1["phase_A_b5"]["Lab_Rule"]["correct_attribution"])
        self.assertFalse(run_1["phase_A_b5"]["D1_FixedOrder"]["correct_attribution"])
        self.assertEqual(run_1["verification"]["holdout_ledger"]["validation_queries_used"], 4)

        accepted = [r["id"] for r in run_1["verification"]["results"] if r["accepted"]]
        self.assertEqual(accepted, ["CAND-A (H1_Phys)", "BASE-C1 (SingleAgent)"])
        self.assertEqual(run_1["routing_update"]["W_1"]["Gen-Physics->Critic"], 0.575)


if __name__ == "__main__":
    unittest.main()
