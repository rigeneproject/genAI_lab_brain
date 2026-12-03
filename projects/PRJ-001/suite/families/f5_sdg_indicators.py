"""F5. Agenda 2030 indicators from municipal district data with missing values."""
from suite.common import rng, task, close

FAMILY = "F5"
TITLE = "Agenda 2030 indicators from district data with missing values"
DOMAINS = ["Agenda 2030", "digitalisation", "public statistics"]
COMPETENCES = ["statistics", "indicator methodology", "data handling"]
SUBPROBLEMS = ["SP07-weighted-aggregation", "SP11-standard-error", "SP14-feasibility-check"]
INDICATORS = ["7.1.1", "17.8.1", "11.6.2"]

STATEMENT = (
    "Each district has a population, the population with access to electricity, the individuals using the "
    "internet and the annual mean PM2.5 concentration (ug/m3); any of the last three may be null. Use these "
    "definitions, which simplify the official ones: 7.1.1 = 100 * sum(electricity) / sum(population); "
    "17.8.1 = 100 * sum(internet users) / sum(population); 11.6.2 = sum(population * PM2.5) / sum(population). "
    "For each indicator, a district with a null value is left out of both numerator and denominator. Compute "
    "the indicators for the municipality and for each region listed. Round to 2 decimals. Answer as JSON: "
    '{"municipality": {indicator: value}, "regions": {region id: {indicator: value}}}.')


def _ind(ds):
    out = {}
    for code, key in (("7.1.1", "electricity"), ("17.8.1", "internet"), ("11.6.2", "pm25")):
        rows = [d for d in ds if d[key] is not None]
        pop = sum(d["population"] for d in rows)
        if code == "11.6.2":
            v = sum(d["population"] * d[key] for d in rows) / pop
        else:
            v = 100 * sum(d[key] for d in rows) / pop
        out[code] = round(v, 2)
    return out


def generate(seed, level):
    r = rng(FAMILY, seed, level)
    nreg = 1 if level < 3 else min(level - 1, 5)
    ds = []
    for i in range(4 + 3 * level):
        p = r.randint(2000, 90000)
        miss = lambda: r.random() < 0.1
        ds.append({"id": "d%d" % (i + 1), "region": "R%d" % (i % nreg + 1), "population": p,
                   "electricity": None if miss() else int(p * r.uniform(0.85, 1.0)),
                   "internet": None if miss() else int(p * r.uniform(0.45, 0.95)),
                   "pm25": None if miss() else round(r.uniform(6, 35), 1)})
    # every indicator must have at least one district with data, overall and in every region
    for reg in {d["region"] for d in ds}:
        first = next(d for d in ds if d["region"] == reg)
        for key in ("electricity", "internet", "pm25"):
            if all(d[key] is None for d in ds if d["region"] == reg):
                first[key] = int(first["population"] * 0.9) if key != "pm25" else 12.0
    pub = {"districts": ds, "regions": sorted({d["region"] for d in ds}) if nreg > 1 else []}
    return task(FAMILY, seed, level, STATEMENT, pub, {"answer": solve(pub)})


def solve(pub):
    ds = pub["districts"]
    return {"municipality": _ind(ds),
            "regions": {g: _ind([d for d in ds if d["region"] == g]) for g in pub["regions"]}}


def verify(t, ans):
    want = t["hidden"]["answer"]
    try:
        pairs = [(ans["municipality"][k], v) for k, v in want["municipality"].items()]
        if set(ans.get("regions", {})) != set(want["regions"]):
            return False, "wrong set of regions"
        for g, vals in want["regions"].items():
            pairs += [(ans["regions"][g][k], v) for k, v in vals.items()]
    except (KeyError, TypeError):
        return False, "malformed answer"
    bad = sum(1 for a, b in pairs if not close(a, b, 0.006))
    return (bad == 0), ("ok" if bad == 0 else "%d values wrong" % bad)


def mutate(ans, r):
    m = dict(ans["municipality"])
    k = r.choice(INDICATORS)
    m[k] = round(m[k] + r.choice([-0.05, 0.05, 0.5]), 2)
    return {"municipality": m, "regions": ans["regions"]}
