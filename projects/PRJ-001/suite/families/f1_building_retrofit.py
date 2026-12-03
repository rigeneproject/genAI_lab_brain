"""F1. Building retrofit under a budget: least annual CO2 of space heating."""
from itertools import combinations
from suite.common import rng, task, close

FAMILY = "F1"
TITLE = "Building retrofit for least heating emissions under a budget"
DOMAINS = ["smart city", "climate change", "energy efficiency"]
COMPETENCES = ["building physics", "emissions accounting", "combinatorial optimisation"]
SUBPROBLEMS = ["SP01-units", "SP02-emissions", "SP03-degree-days", "SP04-subset-search", "SP14-feasibility-check"]

STATEMENT = (
    "A building has a heat loss coefficient H0 (W/K) and a site with HDD heating degree-days (K*day/yr). "
    "Annual useful heat demand is Q = H * HDD * 24 / 1000 kWh, where H = H0 minus the sum of dH of the "
    "insulation options chosen. Exactly one heating system is chosen: a boiler (fuel use Q/eff, emissions "
    "factor ef in kg CO2 per kWh of fuel) or a heat pump (electricity Q/cop, factor ef per kWh electricity). "
    "The total cost of chosen options and system must not exceed the budget. Choose the options and the "
    "system that minimise annual CO2 emissions. Answer as JSON: "
    '{"options": [option ids], "system": system id, "annual_emissions_kg": number}.')


def _emissions(pub, opts, sysid):
    H = pub["H0"] - sum(o["dH"] for o in pub["options"] if o["id"] in opts)
    Q = H * pub["HDD"] * 24 / 1000
    s = next(s for s in pub["systems"] if s["id"] == sysid)
    return Q / s["eff"] * s["ef"] if s["type"] == "boiler" else Q / s["cop"] * s["ef"]


def _cost(pub, opts, sysid):
    return (sum(o["cost"] for o in pub["options"] if o["id"] in opts)
            + next(s for s in pub["systems"] if s["id"] == sysid)["cost"])


def generate(seed, level):
    r = rng(FAMILY, seed, level)
    k = min(2 + level, 14)
    H0 = round(r.uniform(150, 400), 1)
    raw = [r.uniform(0.03, 0.25) for _ in range(k)]
    scale = min(1.0, 0.7 / sum(raw))
    options = [{"id": "O%d" % (i + 1), "dH": round(x * scale * H0, 1), "cost": r.randint(2, 30) * 500}
               for i, x in enumerate(raw)]
    systems = [
        {"id": "S0", "type": "boiler", "eff": round(r.uniform(0.75, 0.95), 2), "ef": 0.202, "cost": 0},
        {"id": "S1", "type": "heat_pump", "cop": round(r.uniform(2.5, 4.2), 2),
         "ef": round(r.uniform(0.05, 0.45), 3), "cost": r.randint(6, 16) * 1000},
    ]
    budget = int(round(0.45 * (sum(o["cost"] for o in options) + systems[1]["cost"]), -2))
    pub = {"H0": H0, "HDD": r.randint(1500, 3500), "options": options, "systems": systems, "budget": budget}
    best = solve(pub)
    return task(FAMILY, seed, level, STATEMENT, pub, {"optimum_kg": best["annual_emissions_kg"]})


def solve(pub):
    ids = [o["id"] for o in pub["options"]]
    best = None
    for sysid in [s["id"] for s in pub["systems"]]:
        for n in range(len(ids) + 1):
            for c in combinations(ids, n):
                if _cost(pub, c, sysid) <= pub["budget"]:
                    e = _emissions(pub, c, sysid)
                    if best is None or e < best[0] - 1e-12:
                        best = (e, sorted(c), sysid)
    return {"options": best[1], "system": best[2], "annual_emissions_kg": round(best[0], 3)}


def verify(t, ans):
    pub = t["public"]
    try:
        opts, sysid, rep = ans["options"], ans["system"], ans["annual_emissions_kg"]
        ids = {o["id"] for o in pub["options"]}
        if len(set(opts)) != len(opts) or not set(opts) <= ids:
            return False, "unknown or repeated option"
        if sysid not in {s["id"] for s in pub["systems"]}:
            return False, "unknown system"
        if _cost(pub, opts, sysid) > pub["budget"]:
            return False, "over budget"
        e = _emissions(pub, opts, sysid)
    except (KeyError, TypeError, StopIteration):
        return False, "malformed answer"
    if e > t["hidden"]["optimum_kg"] + 1e-3:
        return False, "not optimal"
    if not close(rep, e, 0.5):
        return False, "reported emissions do not match the choice"
    return True, "ok"


def mutate(ans, r):
    a = dict(ans)
    a["annual_emissions_kg"] = ans["annual_emissions_kg"] * r.choice([1.05, 0.95, 1.2])
    return a
