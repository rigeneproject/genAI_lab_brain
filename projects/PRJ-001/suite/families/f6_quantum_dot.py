"""F6. Nanotechnology: quantum-dot radius for a target emission wavelength (Brus model)."""
import math
from suite.common import rng, task, close

FAMILY = "F6"
TITLE = "Quantum-dot radius for a target emission wavelength"
DOMAINS = ["nanotechnology", "materials", "photonics"]
COMPETENCES = ["quantum physics", "materials chemistry", "numerical methods"]
SUBPROBLEMS = ["SP01-units", "SP08-root-finding", "SP09-quantum-confinement", "SP14-feasibility-check"]

# Constants given to the member in the task, so that the answer does not depend on which
# values a member remembers. Material values are the task's data, not claims of this project.
CONST = {"hbar2_over_2m0_eV_nm2": 0.0380998, "coulomb_e2_over_4pi_eps0_eV_nm": 1.439965,
         "hc_eV_nm": 1239.84198}
MATERIALS = {"CdSe": {"Eg": 1.74, "me": 0.13, "mh": 0.45, "eps": 10.6},
             "CdS": {"Eg": 2.42, "me": 0.19, "mh": 0.8, "eps": 8.9},
             "InP": {"Eg": 1.34, "me": 0.077, "mh": 0.64, "eps": 12.5},
             "ZnSe": {"Eg": 2.70, "me": 0.17, "mh": 0.6, "eps": 9.1}}

STATEMENT = (
    "Use the Brus model E(R) = Eg + (hbar^2 pi^2 / (2 m0 R^2)) * (1/me + 1/mh) - 1.786 e^2 / (4 pi eps0 eps R), "
    "with E in eV and the radius R in nm, and the constants and material data given (me and mh in units of the "
    "electron mass m0). Emission energy and wavelength are related by E = hc / lambda. For each target, give "
    "the radius in [1, 10] nm at which E(R) equals the target emission energy, to 0.01 nm. Answer as JSON: "
    '{"radii_nm": {target id: number}}.')


def energy(R, m):
    conf = CONST["hbar2_over_2m0_eV_nm2"] * math.pi ** 2 / R ** 2 * (1 / m["me"] + 1 / m["mh"])
    coul = 1.786 * CONST["coulomb_e2_over_4pi_eps0_eV_nm"] / (m["eps"] * R)
    return m["Eg"] + conf - coul


def radius(target_eV, m):
    lo, hi = 1.0, 10.0  # E(R) decreases on [1, 10] nm for every material listed
    for _ in range(200):
        mid = (lo + hi) / 2
        if energy(mid, m) > target_eV:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


def generate(seed, level):
    r = rng(FAMILY, seed, level)
    targets = []
    for i in range(level):
        name = r.choice(sorted(MATERIALS))
        R = r.uniform(1.5, 8.0)
        lam = round(CONST["hc_eV_nm"] / energy(R, MATERIALS[name]), 1)
        targets.append({"id": "t%d" % (i + 1), "material": name, "wavelength_nm": lam})
    pub = {"constants": CONST, "materials": MATERIALS, "targets": targets}
    return task(FAMILY, seed, level, STATEMENT, pub, {"answer": solve(pub)["radii_nm"]})


def solve(pub):
    return {"radii_nm": {t["id"]: round(radius(pub["constants"]["hc_eV_nm"] / t["wavelength_nm"],
                                                pub["materials"][t["material"]]), 4)
                         for t in pub["targets"]}}


def verify(t, ans):
    want = t["hidden"]["answer"]
    try:
        got = ans["radii_nm"]
        if set(got) != set(want):
            return False, "wrong set of targets"
        bad = [k for k in want if not close(got[k], want[k], 0.01)]
    except (KeyError, TypeError):
        return False, "malformed answer"
    return (not bad), ("ok" if not bad else "wrong radius for %s" % ",".join(sorted(bad)))


def mutate(ans, r):
    g = dict(ans["radii_nm"])
    k = r.choice(sorted(g))
    g[k] = g[k] + r.choice([-0.05, 0.05, 0.3])
    return {"radii_nm": g}
