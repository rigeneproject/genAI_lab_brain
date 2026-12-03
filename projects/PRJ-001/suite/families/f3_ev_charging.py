"""F3. EV charging at a site with a power cap: least CO2 schedule (exact by min-cost flow)."""
from suite.common import rng, task, close

FAMILY = "F3"
TITLE = "Electric-vehicle charging schedule for least emissions"
DOMAINS = ["smart city", "energy systems", "climate change"]
COMPETENCES = ["power systems", "network optimisation", "emissions accounting"]
SUBPROBLEMS = ["SP01-units", "SP02-emissions", "SP05-flow-scheduling", "SP14-feasibility-check"]
H = 24

STATEMENT = (
    "A charging site has 24 hourly slots, a grid carbon intensity c[h] (g CO2 per kWh) for each slot and a "
    "site cap P (kWh per slot). Each vehicle has an arrival slot a, a departure slot d (it may charge in slots "
    "a..d-1), a maximum rate r (kWh per slot) and an energy need E (kWh). Charge amounts are integers. Find a "
    "schedule that delivers exactly E to every vehicle and minimises total emissions sum(c[h] * x[v][h]). "
    'Answer as JSON: {"schedule": {vehicle id: [24 integers]}, "total_emissions_g": number}.')


def _mincost(pub):
    vs = pub["vehicles"]
    n = 2 + len(vs) + H
    S, T = 0, n - 1
    graph = [[] for _ in range(n)]

    def add(u, v, cap, cost):
        graph[u].append([v, cap, cost, len(graph[v])])
        graph[v].append([u, 0, -cost, len(graph[u]) - 1])

    for i, v in enumerate(vs):
        add(S, 1 + i, v["E"], 0)
        for h in range(v["a"], v["d"]):
            add(1 + i, 1 + len(vs) + h, v["r"], 0)
    for h in range(H):
        add(1 + len(vs) + h, T, pub["P"], pub["c"][h])
    flow = cost = 0
    while True:
        dist = [None] * n
        prev = [None] * n
        dist[S] = 0
        inq = [False] * n
        queue = [S]
        while queue:
            u = queue.pop(0)
            inq[u] = False
            for k, (v, cap, c, _) in enumerate(graph[u]):
                if cap > 0 and (dist[v] is None or dist[u] + c < dist[v]):
                    dist[v] = dist[u] + c
                    prev[v] = (u, k)
                    if not inq[v]:
                        inq[v] = True
                        queue.append(v)
        if dist[T] is None:
            break
        f, v = None, T
        while v != S:
            u, k = prev[v]
            f = graph[u][k][1] if f is None else min(f, graph[u][k][1])
            v = u
        v = T
        while v != S:
            u, k = prev[v]
            graph[u][k][1] -= f
            rv = graph[u][k][3]
            graph[v][rv][1] += f
            v = u
        flow += f
        cost += f * dist[T]
    sched = {}
    for i, veh in enumerate(vs):
        row = [0] * H
        for v, cap, c, rv in graph[1 + i]:
            if 1 + len(vs) <= v < 1 + len(vs) + H:
                row[v - 1 - len(vs)] = veh["r"] - cap
        sched[veh["id"]] = row
    return flow, cost, sched


def generate(seed, level):
    r = rng(FAMILY, seed, level)
    while True:
        base = [r.randint(280, 420) for _ in range(H)]
        for h in range(9, 17):  # midday solar dip
            base[h] -= r.randint(120, 220)
        vehicles = []
        for i in range(1 + 2 * level):
            a = r.randint(0, 18)
            d = r.randint(a + 3, H)
            rate = r.choice([3, 7, 11])
            vehicles.append({"id": "v%d" % (i + 1), "a": a, "d": d, "r": rate,
                             "E": r.randint(3, max(3, int(0.7 * rate * (d - a))))})
        pub = {"c": base, "P": r.randint(10, 22), "vehicles": vehicles}
        flow, cost, _ = _mincost(pub)
        if flow == sum(v["E"] for v in vehicles):
            return task(FAMILY, seed, level, STATEMENT, pub, {"optimum_g": cost})


def solve(pub):
    _, cost, sched = _mincost(pub)
    return {"schedule": sched, "total_emissions_g": cost}


def verify(t, ans):
    pub = t["public"]
    try:
        sch, rep = ans["schedule"], ans["total_emissions_g"]
        if set(sch) != {v["id"] for v in pub["vehicles"]}:
            return False, "wrong set of vehicles"
        load = [0] * H
        for v in pub["vehicles"]:
            row = sch[v["id"]]
            if len(row) != H or any((not isinstance(x, int)) or x < 0 or x > v["r"] for x in row):
                return False, "bad row for %s" % v["id"]
            if any(row[h] for h in range(H) if not v["a"] <= h < v["d"]):
                return False, "charging outside the window of %s" % v["id"]
            if sum(row) != v["E"]:
                return False, "wrong energy for %s" % v["id"]
            load = [x + y for x, y in zip(load, row)]
    except (KeyError, TypeError):
        return False, "malformed answer"
    if any(x > pub["P"] for x in load):
        return False, "site cap exceeded"
    total = sum(c * x for c, x in zip(pub["c"], load))
    if total > t["hidden"]["optimum_g"]:
        return False, "not optimal"
    if not close(rep, total, 0.5):
        return False, "reported emissions do not match the schedule"
    return True, "ok"


def mutate(ans, r):
    s = {k: list(v) for k, v in ans["schedule"].items()}
    k = r.choice(sorted(s))
    row = s[k]
    i = r.choice([h for h in range(H) if row[h] > 0])
    row[i] -= 1
    row[(i + 1) % H] += 1
    return {"schedule": s, "total_emissions_g": ans["total_emissions_g"]}
