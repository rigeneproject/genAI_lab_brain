"""SK-T05 reliability and expected cost of agent steps with retries and checks; carbon payback.

Both are compositions of simple expected values: they share the habit of computing per part
and combining, which is why they sit in one module.
"""


def step_with_retries(p, attempt_cost, check_cost, max_attempts):
    """Attempt, check perfectly, retry on failure up to max_attempts. Returns (success, expected cost)."""
    success = 1 - (1 - p) ** max_attempts
    cost = (attempt_cost + check_cost) * sum((1 - p) ** j for j in range(max_attempts))
    return success, cost


def series_utility(value, parts):
    """parts: list of (success, cost). Utility = value * product(success) - sum(cost)."""
    s, c = 1.0, 0.0
    for a, b in parts:
        s *= a
        c += b
    return value * s - c


def carbon_payback(embodied_kg, annual_net_saving_kg, lifetime_years):
    """Returns (payback years or inf, lifetime net kg)."""
    pay = embodied_kg / annual_net_saving_kg if annual_net_saving_kg > 0 else float("inf")
    return pay, annual_net_saving_kg * lifetime_years - embodied_kg
