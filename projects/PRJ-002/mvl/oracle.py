"""Admission gate of a glossary entry: an independent implementation and metamorphic properties.

The dimension check at load sees only the unit vector of a formula: in R1, 19 of 31 mutations
kept it (a sign, a constant, a swapped operand). Here every entry must also agree with a function
written by hand, in plain floats and in the declared units, on a grid of random inputs; and it
must satisfy properties stated from physics or economics (invariants, limits, monotonicity), which
see a wrong sign even when the oracle shares the author's mistake.

`validate(glossary, name)` returns the list of failures (empty = admissible). An entry without an
oracle is not admissible: that is the rule, not a missing test.
"""
import math
import random

from .units import Q
from . import glossary as G
from .codec import apply_entry

# Independent implementations, inputs and output in the declared units of the entry.
ORACLE = {
    "PHOTON": lambda lam: 1239.84198 / lam,
    "BRUS": lambda R, Eg, me, mh, eps: Eg + 0.0380998 * math.pi ** 2 / R ** 2 * (1 / me + 1 / mh)
    - 1.786 * 1.439965 / (eps * R),
    "HEAT": lambda H0, dHs, HDD: (H0 - dHs) * HDD * 24 / 1000.0,  # W/K * K*day/yr * h/day -> kWh/yr
    "BOILER": lambda Q, eff, ef: Q / eff * ef,
    "HP": lambda Q, cop, ef: Q / cop * ef,
    "EMB": lambda N, emb_node, emb_gw: N * emb_node + emb_gw,
    "NET": lambda s, Q, ef_q, N, p_node, p_gw, ef_el: s * Q * ef_q - (N * p_node + p_gw) * 8.76 * ef_el,
    "PAY": lambda emb, net: emb / net,
    "LIFE": lambda net, L, emb: net * L - emb,
    "PS": lambda p, K: 1 - (1 - p) ** K,
    # the suite's form, a finite sum: independent of the closed form in the glossary
    "CR": lambda p, c, v, K: (c + v) * sum((1 - p) ** j for j in range(int(round(K)))),
    "ARRH": lambda A, Ea, T: A * math.exp(-Ea / (1.380649e-23 * T)),
    "LOGIST": lambda r, Kc, N0, t: Kc / (1 + (Kc / N0 - 1) * math.exp(-r * t)),
}

# Plausible input ranges, in the declared units; integers where the parameter is a count.
RANGES = {
    "PHOTON": {"lam": (200, 2000)},
    "BRUS": {"R": (1, 10), "Eg": (0.5, 3), "me": (0.05, 0.3), "mh": (0.2, 1), "eps": (5, 15)},
    "HEAT": {"H0": (150, 400), "dHs": (0, 100), "HDD": (1500, 3500)},
    "BOILER": {"Q": (1e3, 1e5), "eff": (0.7, 0.98), "ef": (0.1, 0.4)},
    "HP": {"Q": (1e3, 1e5), "cop": (2, 5), "ef": (0.05, 0.5)},
    "EMB": {"N": (10, 400, int), "emb_node": (0.5, 6), "emb_gw": (20, 120)},
    "NET": {"s": (0.03, 0.2), "Q": (5e4, 9e5), "ef_q": (0.15, 0.25), "N": (10, 400, int),
            "p_node": (0.05, 1.5), "p_gw": (3, 15), "ef_el": (0.05, 0.45)},
    "PAY": {"emb": (100, 3000), "net": (100, 50000)},
    "LIFE": {"net": (-1000, 50000), "L": (4, 12, int), "emb": (100, 3000)},
    "PS": {"p": (0.5, 0.97), "K": (1, 3, int)},
    "CR": {"p": (0.5, 0.97), "c": (1, 5), "v": (0.2, 1.5), "K": (1, 3, int)},
    "ARRH": {"A": (1e10, 1e13), "Ea": (5e-20, 1.5e-19), "T": (250, 400)},
    "LOGIST": {"r": (0.05, 1), "Kc": (100, 1000), "N0": (1, 50), "t": (0, 30)},
}


def _units(name):
    return {p: u for p, u, _, _ in G.ENTRIES[name]["params"]}


def evaluate(glossary, name, **kw):
    """The glossary entry, called with floats in declared units; result in the declared unit."""
    u = _units(name)
    return apply_entry(glossary, name, {p: Q.of(v, u[p]) for p, v in kw.items()}).to(G.ENTRIES[name]["out"])


def _draw(name, rng):
    out = {}
    for p, spec in RANGES[name].items():
        lo, hi = spec[0], spec[1]
        out[p] = rng.randint(lo, hi) if len(spec) > 2 else rng.uniform(lo, hi)
    return out


def _close(a, b, rel=1e-9):
    return abs(a - b) <= rel * max(1.0, abs(a), abs(b))


# Metamorphic properties: f is the glossary entry as a function of keyword floats.
def _props(name):
    P = {
        "PHOTON": [("photon energy times wavelength is hc",
                    lambda f, x: _close(f(**x) * x["lam"], 1239.84198, 1e-9)),
                   ("decreasing in wavelength", lambda f, x: f(lam=x["lam"] * 1.1) < f(**x))],
        "BRUS": [("tends to the band gap for a large dot", lambda f, x: abs(f(**dict(x, R=1e5)) - x["Eg"]) < 1e-4),
                 ("confinement raises the energy as the dot shrinks (R from 3 to 1.5 nm)",
                  lambda f, x: f(**dict(x, R=1.5)) > f(**dict(x, R=3.0))),
                 ("a larger permittivity weakens the Coulomb term, so the energy rises",
                  lambda f, x: f(**dict(x, eps=x["eps"] * 2)) > f(**x))],
        "HEAT": [("decreasing in insulation", lambda f, x: f(**dict(x, dHs=x["dHs"] + 10)) < f(**x)),
                 ("proportional to degree-days", lambda f, x: _close(f(**dict(x, HDD=2 * x["HDD"])), 2 * f(**x), 1e-9))],
        "BOILER": [("decreasing in efficiency", lambda f, x: f(**dict(x, eff=x["eff"] * 0.9)) > f(**x)),
                   ("linear in the emission factor", lambda f, x: _close(f(**dict(x, ef=2 * x["ef"])), 2 * f(**x)))],
        "HP": [("decreasing in COP", lambda f, x: f(**dict(x, cop=x["cop"] * 1.1)) < f(**x)),
               ("linear in the heat demand", lambda f, x: _close(f(**dict(x, Q=2 * x["Q"])), 2 * f(**x)))],
        "EMB": [("one more node adds one node's emissions",
                 lambda f, x: _close(f(**dict(x, N=x["N"] + 1)) - f(**x), x["emb_node"], 1e-9))],
        "NET": [("decreasing in the number of nodes", lambda f, x: f(**dict(x, N=x["N"] + 10)) < f(**x)),
                ("decreasing in gateway power", lambda f, x: f(**dict(x, p_gw=x["p_gw"] + 1)) < f(**x)),
                ("decreasing in the electricity factor", lambda f, x: f(**dict(x, ef_el=x["ef_el"] * 1.5)) < f(**x)),
                ("increasing in the saved fraction", lambda f, x: f(**dict(x, s=x["s"] * 1.5)) > f(**x))],
        "PAY": [("payback times net saving is the embodied emissions",
                 lambda f, x: _close(f(**x) * x["net"], x["emb"], 1e-9))],
        "LIFE": [("one more year adds one annual saving",
                  lambda f, x: _close(f(**dict(x, L=x["L"] + 1)) - f(**x), x["net"], 1e-9)),
                 ("decreasing in embodied emissions", lambda f, x: f(**dict(x, emb=x["emb"] + 1)) < f(**x))],
        "PS": [("one attempt succeeds with p", lambda f, x: _close(f(**dict(x, K=1)), x["p"])),
               ("increasing in attempts", lambda f, x: x["K"] >= 3 or f(**dict(x, K=x["K"] + 1)) > f(**x)),
               ("increasing in p", lambda f, x: f(**dict(x, p=min(0.999, x["p"] + 0.01))) > f(**x))],
        "CR": [("one attempt costs attempt plus check", lambda f, x: _close(f(**dict(x, K=1)), x["c"] + x["v"])),
               ("increasing in attempts", lambda f, x: x["K"] >= 3 or f(**dict(x, K=x["K"] + 1)) > f(**x))],
        "ARRH": [("increasing in temperature", lambda f, x: f(**dict(x, T=x["T"] + 10)) > f(**x)),
                 ("tends to A at very high temperature", lambda f, x: abs(f(**dict(x, T=1e12)) / x["A"] - 1) < 1e-6)],
        "LOGIST": [("starts at the initial population", lambda f, x: _close(f(**dict(x, t=0)), x["N0"], 1e-9)),
                   ("tends to the carrying capacity", lambda f, x: abs(f(**dict(x, t=1e4)) - x["Kc"]) < 1e-6 * x["Kc"])],
    }
    return P.get(name, [])


def validate(glossary, name, points=200, seed="PRJ-002/oracle"):
    """Failures of the entry against its oracle and its properties; [] means admissible."""
    if name not in ORACLE or name not in RANGES:
        return ["no independent oracle: not admissible"]
    rng = random.Random("%s/%s" % (seed, name))

    def f(**kw):
        return evaluate(glossary, name, **kw)
    fails = []
    for _ in range(points):
        x = _draw(name, rng)
        try:
            got, want = f(**x), ORACLE[name](**x)
        except Exception as e:  # noqa: BLE001
            fails.append("evaluation failed at %s: %s" % (x, e))
            break
        if not _close(got, want, 1e-9):
            fails.append("differs from the oracle at %s: %g vs %g" % ({k: round(v, 4) for k, v in x.items()}, got, want))
            break
    for label, prop in _props(name):
        rng2 = random.Random("%s/%s/%s" % (seed, name, label))
        for _ in range(50):
            x = _draw(name, rng2)
            try:
                ok = prop(f, x)
            except Exception as e:  # noqa: BLE001
                ok = False
                label = "%s (error %s)" % (label, type(e).__name__)
            if not ok:
                fails.append("property violated: %s" % label)
                break
    return fails


def validate_all(glossary):
    return {name: validate(glossary, name) for name in glossary.entries}
