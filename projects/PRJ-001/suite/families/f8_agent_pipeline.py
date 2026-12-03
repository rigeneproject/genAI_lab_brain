"""F8. Agentic AI: configure retries and checks of a multi-step agent pipeline for the best utility."""
from itertools import product
from suite.common import rng, task, close

FAMILY = "F8"
TITLE = "Retries and checks of an agent pipeline for the best utility"
DOMAINS = ["agentic generative AI", "reliability engineering", "digitalisation"]
COMPETENCES = ["reliability engineering", "decision theory", "agent design"]
SUBPROBLEMS = ["SP04-subset-search", "SP12-reliability-composition", "SP14-feasibility-check"]
CHOICES = ["none", "r1", "r2", "r3"]

STATEMENT = (
    "A pipeline runs its steps in order; it succeeds only if every step succeeds. Step i succeeds on one attempt "
    "with probability p, an attempt costs c and a check costs v. Per step choose 'none' (one attempt, no check: "
    "success p, cost c) or 'rK' with K in 1..3 (attempt, then a perfect check; on failure retry, at most K "
    "attempts: success 1-(1-p)^K, expected cost (c+v) * sum_{j<K} (1-p)^j). Utility = V * product(step "
    "successes) - sum(expected costs). Choose one option per step to maximise utility. Answer as JSON: "
    '{"config": [option per step], "utility": number}.')


def _step(s, ch):
    p, c, v = s["p"], s["c"], s["v"]
    if ch == "none":
        return p, c
    k = int(ch[1])
    return 1 - (1 - p) ** k, (c + v) * sum((1 - p) ** j for j in range(k))


def utility(pub, cfg):
    succ, cost = 1.0, 0.0
    for s, ch in zip(pub["steps"], cfg):
        a, b = _step(s, ch)
        succ *= a
        cost += b
    return pub["V"] * succ - cost


def generate(seed, level):
    r = rng(FAMILY, seed, level)
    steps = [{"p": round(r.uniform(0.5, 0.97), 3), "c": round(r.uniform(1, 5), 2), "v": round(r.uniform(0.2, 1.5), 2)}
             for _ in range(1 + level)]
    pub = {"V": r.choice([50, 100, 200]), "steps": steps}
    best = solve(pub)
    return task(FAMILY, seed, level, STATEMENT, pub, {"optimum": best["utility"]})


def solve(pub):
    table = [[_step(s, ch) for ch in CHOICES] for s in pub["steps"]]
    best, best_u = None, None
    for idx in product(range(len(CHOICES)), repeat=len(table)):
        succ, cost = 1.0, 0.0
        for row, j in zip(table, idx):
            succ *= row[j][0]
            cost += row[j][1]
        u = pub["V"] * succ - cost
        if best_u is None or u > best_u + 1e-12:
            best, best_u = idx, u
    cfg = [CHOICES[j] for j in best]
    return {"config": cfg, "utility": round(utility(pub, cfg), 4)}


def verify(t, ans):
    pub = t["public"]
    try:
        cfg, rep = ans["config"], ans["utility"]
        if len(cfg) != len(pub["steps"]) or any(c not in CHOICES for c in cfg):
            return False, "bad configuration"
        u = utility(pub, cfg)
    except (KeyError, TypeError):
        return False, "malformed answer"
    if u < t["hidden"]["optimum"] - 1e-3:
        return False, "not optimal"
    if not close(rep, u, 0.01):
        return False, "reported utility does not match the configuration"
    return True, "ok"


def mutate(ans, r):
    return {"config": ans["config"], "utility": ans["utility"] + r.choice([-0.5, 0.5, 5])}
