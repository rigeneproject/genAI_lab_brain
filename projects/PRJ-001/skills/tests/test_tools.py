"""Tests of the skill tools, on values worked out by hand. They import nothing from suite/.

Written by the same session that wrote the tools: under K8 they are a first check only. A
tester that has not seen the tools must add its own before a tool is in force.
"""
import math
import unittest

from skills.tools import diagnosis, energy, indicators, numeric, optimize, reliability


class Energy(unittest.TestCase):
    def test_heat_demand(self):
        # 200 W/K * 2500 K*day * 24 h/day = 12,000,000 Wh = 12,000 kWh
        self.assertAlmostEqual(energy.heat_demand_kwh(200, 2500), 12000.0)

    def test_boiler_and_heat_pump(self):
        self.assertAlmostEqual(energy.boiler_emissions_kg(9000, 0.9, 0.2), 2000.0)
        self.assertAlmostEqual(energy.heat_pump_emissions_kg(9000, 3.0, 0.3), 900.0)

    def test_continuous_power(self):
        self.assertAlmostEqual(energy.continuous_power_kwh_per_year(10), 87.6)


class Optimize(unittest.TestCase):
    def test_best_subset_knapsack(self):
        items = [("a", 3, 4), ("b", 4, 5), ("c", 2, 3)]  # (id, cost, value); budget 5 -> a + c, value 7
        best = optimize.best_subset(items, lambda c: sum(x[1] for x in c) <= 5,
                                    lambda c: sum(x[2] for x in c), minimise=False)
        self.assertEqual(best[0], 7)
        self.assertEqual(sorted(x[0] for x in best[1]), ["a", "c"])

    def test_best_subset_accepts_dicts(self):
        # Defect found by run R1 (section B, first run): sorting a subset of dicts raised TypeError.
        items = [{"id": "x", "cost": 2}, {"id": "y", "cost": 3}]
        best = optimize.best_subset(items, lambda c: sum(i["cost"] for i in c) <= 3,
                                    lambda c: -sum(i["cost"] for i in c))
        self.assertEqual(best, (-3, [{"id": "y", "cost": 3}]))

    def test_min_cost_flow(self):
        # two slots of capacity 2 with costs 1 and 5; need 3 units -> 2*1 + 1*5 = 7
        f = optimize.MinCostFlow(4)
        f.add_edge(0, 1, 3, 0)
        f.add_edge(1, 2, 2, 1)
        f.add_edge(1, 3, 2, 5)
        f.add_edge(2, 3, 2, 0)
        # the edge 1->3 goes straight to the sink with cost 5
        self.assertEqual(f.flow(0, 3), (3, 7))

    def test_resource_shortest_path_needs_refill(self):
        # line 0-1-2-3, each step costs 2, capacity 3; node 1 refills. Without it no path exists.
        nb = lambda n: [(m, 2) for m in (n - 1, n + 1) if 0 <= m <= 3]
        self.assertEqual(optimize.resource_shortest_path(nb, 0, 3, 3, refill_nodes=[1, 2]), (6, [0, 1, 2, 3]))
        self.assertEqual(optimize.resource_shortest_path(nb, 0, 3, 3), (None, None))

    def test_search_size(self):
        self.assertEqual(optimize.search_size(n_items=10), 1024)
        self.assertEqual(optimize.search_size(choices_per_position=4, positions=3), 64)


class Indicators(unittest.TestCase):
    rows = [{"population": 100, "x": 90, "pm": 10.0},
            {"population": 300, "x": None, "pm": 20.0},
            {"population": 100, "x": 50, "pm": None}]

    def test_missing_left_out(self):
        self.assertAlmostEqual(indicators.weighted_share_pct(self.rows, "x"), 70.0)
        self.assertAlmostEqual(indicators.weighted_mean(self.rows, "pm"), (1000 + 6000) / 400)

    def test_no_data_raises(self):
        with self.assertRaises(ValueError):
            indicators.weighted_mean([{"population": 1, "pm": None}], "pm")


class Numeric(unittest.TestCase):
    def test_bisect(self):
        self.assertAlmostEqual(numeric.bisect(lambda x: x * x - 2, 0, 2), math.sqrt(2), places=8)

    def test_brus_large_radius_tends_to_gap(self):
        self.assertAlmostEqual(numeric.brus_energy_ev(1e6, 1.74, 0.13, 0.45, 10.6), 1.74, places=5)

    def test_brus_confinement_term(self):
        # R = 2 nm, me = mh = 1, no Coulomb term (eps huge): 0.0380998 * pi^2 / 4 * 2
        e = numeric.brus_energy_ev(2, 0.0, 1, 1, 1e12)
        self.assertAlmostEqual(e, 0.0380998 * math.pi ** 2 / 4 * 2, places=9)

    def test_monotone(self):
        f = lambda r: numeric.brus_energy_ev(r, 1.74, 0.13, 0.45, 10.6)
        self.assertTrue(numeric.is_monotone(f, 1, 10))


class Reliability(unittest.TestCase):
    def test_retries(self):
        s, c = reliability.step_with_retries(0.5, 2, 1, 2)
        self.assertAlmostEqual(s, 0.75)
        self.assertAlmostEqual(c, 3 * 1.5)

    def test_series_utility(self):
        self.assertAlmostEqual(reliability.series_utility(100, [(0.9, 1), (0.5, 2)]), 42.0)

    def test_payback(self):
        self.assertEqual(reliability.carbon_payback(100, 50, 5), (2.0, 150))
        self.assertEqual(reliability.carbon_payback(100, 0, 5)[0], float("inf"))


class Diagnosis(unittest.TestCase):
    sig = {"none": {"off": False, "diff": False, "ref": False},
           "gain": {"off": True, "diff": True, "ref": True},
           "source": {"off": False, "diff": True, "ref": False},
           "supply": {"off": True, "diff": True, "ref": False}}

    def test_confounded_without_reference(self):
        obs = {"off": True, "diff": True, "ref": None}
        self.assertEqual(diagnosis.diagnose(self.sig, obs, ["off", "diff"]), "undetermined")
        self.assertEqual(diagnosis.separating_observables(self.sig, "gain", "supply", ["off", "diff", "ref"]),
                         ["ref"])

    def test_resolved_with_reference(self):
        obs = {"off": True, "diff": True, "ref": False}
        self.assertEqual(diagnosis.diagnose(self.sig, obs, ["off", "diff", "ref"]), "supply")


if __name__ == "__main__":
    unittest.main()
