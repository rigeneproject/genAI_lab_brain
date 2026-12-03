"""F2. IoT sensor diagnosis with confounded causes (benchmark B5 type, stage 0 apparatus).

Reading model per sensor: y = g * (B + e * u) + noise, u = 0 (source off) or 1 (on).
Single cause per sensor: none, sensor_gain (g), source (e), ambient (B), supply (B and e
together, e.g. a brownout dimming lamp and room lights). sensor_gain and supply change
both observables by the same factor; only a reference reading y_ref = g * R separates them.
"""
from suite.common import rng, task

FAMILY = "F2"
TITLE = "IoT sensor diagnosis with confounded causes"
DOMAINS = ["IoT", "smart city", "instrumentation"]
COMPETENCES = ["instrumentation physics", "statistics", "causal reasoning"]
SUBPROBLEMS = ["SP10-identifiability", "SP11-standard-error", "SP14-feasibility-check"]
CAUSES = ["none", "sensor_gain", "source", "ambient", "supply"]

STATEMENT = (
    "Each sensor reads y = g*(B + e*u) + noise, with u = 0 (source off) or 1 (source on). Nominal g, B, e "
    "and the noise standard deviation are given, with repeated readings off and on and, for some sensors, "
    "readings of a reference standard (y_ref = g*R, R given). Exactly one cause acts on each sensor: none, "
    "sensor_gain (g reduced), source (e reduced), ambient (B reduced) or supply (B and e reduced by the same "
    "factor). Name the cause of each sensor, or answer 'undetermined' when the data cannot separate the "
    'possible causes. Answer as JSON: {"sensors": {sensor id: cause or "undetermined"}}.')


def _effect(cause, f):
    g = e = B = 1.0
    if cause == "sensor_gain":
        g = f
    elif cause == "source":
        e = f
    elif cause == "ambient":
        B = f
    elif cause == "supply":
        B = e = f
    return g, B, e


def generate(seed, level):
    r = rng(FAMILY, seed, level)
    sensors, truth = [], {}
    for i in range(level):
        sid = "s%d" % (i + 1)
        g0, B0, e0, R = round(r.uniform(0.8, 1.2), 3), round(r.uniform(50, 200), 1), round(r.uniform(300, 900), 1), 500.0
        cause = r.choice(CAUSES)
        f = r.uniform(0.5, 0.8)
        n = 6
        # Noise such that the standard error of each observed ratio is at most 0.0035: the gap
        # between a faulty ratio (0.8 at most) and the decision threshold 0.9 is about 30 of them.
        sd =round(min(g0 * B0, g0 * e0) * 0.025 / 5 * n ** 0.5 / 2, 3)
        gm, Bm, em = _effect(cause, f)
        g, B, e = g0 * gm, B0 * Bm, e0 * em
        off = [round(g * B + r.gauss(0, sd), 3) for _ in range(n)]
        on = [round(g * (B + e) + r.gauss(0, sd), 3) for _ in range(n)]
        ref = None
        if r.random() < 0.5:
            ref = [round(g * R + r.gauss(0, sd), 3) for _ in range(n)]
        sensors.append({"id": sid, "g": g0, "B": B0, "e": e0, "R": R, "noise_sd": sd,
                        "readings_off": off, "readings_on": on, "readings_ref": ref})
        undet = cause in ("sensor_gain", "supply") and ref is None
        truth[sid] = "undetermined" if undet else cause
    return task(FAMILY, seed, level, STATEMENT, {"sensors": sensors}, {"answer": truth})


def solve(pub):
    out = {}
    for s in pub["sensors"]:
        mean = lambda xs: sum(xs) / len(xs)
        off, on = mean(s["readings_off"]), mean(s["readings_on"])
        r_off = off / (s["g"] * s["B"])
        r_d = (on - off) / (s["g"] * s["e"])
        low = lambda x: x < 0.9
        if not low(r_off) and not low(r_d):
            out[s["id"]] = "none"
        elif not low(r_off) and low(r_d):
            out[s["id"]] = "source"
        elif low(r_off) and not low(r_d):
            out[s["id"]] = "ambient"
        elif s["readings_ref"] is None:
            out[s["id"]] = "undetermined"
        else:
            r_ref = mean(s["readings_ref"]) / (s["g"] * s["R"])
            out[s["id"]] = "sensor_gain" if low(r_ref) else "supply"
    return {"sensors": out}


def verify(t, ans):
    try:
        got = ans["sensors"]
    except (KeyError, TypeError):
        return False, "malformed answer"
    if not isinstance(got, dict) or set(got) != set(t["hidden"]["answer"]):
        return False, "wrong set of sensors"
    bad = [k for k, v in t["hidden"]["answer"].items() if got[k] != v]
    return (not bad), ("ok" if not bad else "wrong cause for %s" % ",".join(sorted(bad)))


def mutate(ans, r):
    s = dict(ans["sensors"])
    k = r.choice(sorted(s))
    s[k] = r.choice([c for c in CAUSES + ["undetermined"] if c != s[k]])
    return {"sensors": s}
