"""F7. Ecological footprint of an IoT deployment: carbon payback and lifetime net savings."""
from suite.common import rng, task, close

FAMILY = "F7"
TITLE = "Carbon payback of IoT energy-management deployments"
DOMAINS = ["IoT", "ecological footprint", "climate change", "digitalisation"]
COMPETENCES = ["life-cycle assessment", "IoT engineering", "energy accounting"]
SUBPROBLEMS = ["SP01-units", "SP02-emissions", "SP04-subset-search", "SP13-lifecycle-payback", "SP14-feasibility-check"]

STATEMENT = (
    "Each deployment option has N sensor nodes and one gateway, with embodied emissions (kg CO2e per node and "
    "for the gateway), a continuous electric power draw (W per node and for the gateway) and a lifetime L "
    "(years). It saves a fraction s of the building's annual energy use Q (kWh) whose emission factor is ef_q "
    "(kg per kWh); its own electricity has factor ef_el. Annual net saving = s*Q*ef_q - (N*p_node + p_gw) * 8.76 "
    "* ef_el (kg/yr). Payback = embodied total / annual net saving (years; infinite if the saving is not "
    "positive). Lifetime net = annual net saving * L - embodied total. Choose the option with the largest "
    "lifetime net among those with payback at most T_max. Answer as JSON: "
    '{"option": id, "payback_years": number (2 decimals), "lifetime_net_kg": number (0 decimals)}.')


def _eval(pub, o):
    emb = o["N"] * o["emb_node"] + o["emb_gw"]
    net = o["s"] * pub["Q"] * pub["ef_q"] - (o["N"] * o["p_node"] + o["p_gw"]) * 8.76 * pub["ef_el"]
    pay = emb / net if net > 0 else float("inf")
    return pay, net * o["L"] - emb


def generate(seed, level):
    r = rng(FAMILY, seed, level)
    while True:
        opts = [{"id": "D%d" % (i + 1), "N": r.randint(10, 400), "emb_node": round(r.uniform(0.5, 6.0), 2),
                 "emb_gw": round(r.uniform(20, 120), 1), "p_node": round(r.uniform(0.05, 1.5), 3),
                 "p_gw": round(r.uniform(3, 15), 1), "L": r.randint(4, 12), "s": round(r.uniform(0.03, 0.2), 3)}
                for i in range(1 + level)]
        pub = {"Q": r.randint(50000, 900000), "ef_q": round(r.uniform(0.15, 0.25), 3),
               "ef_el": round(r.uniform(0.05, 0.45), 3), "T_max": r.randint(1, 4), "options": opts}
        if any(_eval(pub, o)[0] <= pub["T_max"] for o in opts):
            return task(FAMILY, seed, level, STATEMENT, pub, {"answer": solve(pub)})


def solve(pub):
    feas = [(o, *_eval(pub, o)) for o in pub["options"]]
    o, pay, net = max((x for x in feas if x[1] <= pub["T_max"]), key=lambda x: x[2])
    return {"option": o["id"], "payback_years": round(pay, 2), "lifetime_net_kg": round(net)}


def verify(t, ans):
    pub, want = t["public"], t["hidden"]["answer"]
    try:
        o = next(x for x in pub["options"] if x["id"] == ans["option"])
        pay, net = _eval(pub, o)
        ok_num = close(ans["payback_years"], pay, 0.006) and close(ans["lifetime_net_kg"], net, 0.6)
    except (KeyError, TypeError, StopIteration):
        return False, "malformed answer"
    if pay > pub["T_max"]:
        return False, "payback above T_max"
    if net < want["lifetime_net_kg"] - 0.6:
        return False, "not the best option"
    return ok_num, ("ok" if ok_num else "reported values do not match the option")


def mutate(ans, r):
    a = dict(ans)
    a["lifetime_net_kg"] = ans["lifetime_net_kg"] + r.choice([-50, 50, 500])
    return a
