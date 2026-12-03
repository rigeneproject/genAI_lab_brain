"""PRJ-001, run R1: macro-phase 1 (mathematical and simulated), in the building agent's cloud workspace.

No member of the laboratory is called, nothing is spent, nothing is admitted. Standard library
only, Python 3.10 or later, fixed seeds. Run from the project root:  python -B runs/R1/run_r1.py

Sections
  A  Audit of the suite: reference answers pass, mutants and junk fail, determinism, member view.
  B  Coverage of the skill tools: solvers composed only of skill tools, checked by the verifier;
     static check that no skill imports the suite.
  C  Composition: where the collective can beat its members on these families (closed form).
  D  Economics of the skills: coverage of each sub-problem and the break-even of a tool.
  E  Power of the laboratory-scale singularity test (sec. 8.4 of the singularity draft).
  F  A closed model of the skill loop on this suite, with the three arms of sec. 8.4.

EXPECTATIONS, written before the first execution of this script
  E-A1  All reference answers pass: 8 families x 8 levels x 25 seeds = 1,600 tasks.
  E-A2  At least 99 % of mutated answers are rejected; no empty answer is accepted.
  E-A3  Regenerating a task gives the same hash; no member view contains the hidden part.
  E-A4  In F2 the share of sensors whose right answer is 'undetermined' is 0.20 +/- 0.03
        (two causes of five, times one half without a reference).
  E-B1  Solvers built only from skill tools pass the verifier on at least 99 % of the tasks of
        section A, in every family.
  E-B2  No file under skills/ imports suite.
  E-C1  The composition formula reproduces the worked example of the founding specification:
        q = 0.6, m = 4, n = 6 gives 13 %, 57 %, 98 % at gamma = 1, and gamma* near 0.87.
  E-C2  With two local members (n = 2), error correlation 0.4 and gamma = 0.9, the collective is
        predicted to beat the members without interaction on fewer than half of the families at
        q = 0.6. (Prediction for macro-phase 2.)
  E-D1  The feasibility check (SP14) is met in every family (coverage 1); units (SP01) and
        emissions (SP02) in at least 3 of 8 families.
  E-E1  At m = 1 the test declares m > 1 in at most 5 % of replications, in every design.
  E-E2  At m = 1.2, with 200 tasks per measurement, 4 measurements per first doubling and 6
        doublings, power is below 80 %.
  E-E3  At m = 1.5 power is at least 80 % in the design of E-E2.
  E-E4  Doubling the measurements per doubling (4 -> 8) raises power at m = 1.2 more than
        quadrupling the tasks per measurement (200 -> 800).
  E-F1  Final capability index: loop with feedback > loop without feedback > random modification.
  E-F2  No arm reaches the 4 doublings that the test needs: the closed suite saturates first.
  E-F3  The random-modification arm ends below its starting index (harmful skills admitted).
"""
import ast
import hashlib
import json
import math
import os
import random
import sys
import time

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

from suite import FAMILIES, BY_ID  # noqa: E402  (verifier side: used here only to audit)
from suite.common import canon, member_view, sha256  # noqa: E402
from skills.tools import diagnosis, energy, indicators, numeric, optimize, reliability  # noqa: E402

OUT = {}
SEEDS, LEVELS = range(25), range(1, 9)


def fsum_mean(xs):
    xs = list(xs)
    return math.fsum(xs) / len(xs) if xs else float("nan")


# ----------------------------------------------------------------------------- A
def section_a():
    res = {}
    for f in FAMILIES:
        n = ok = mut_rej = junk_acc = det = leak = 0
        undet = sensors = 0
        t0 = time.time()
        for L in LEVELS:
            for s in SEEDS:
                t = f.generate(s, L)
                a = f.solve(t["public"])
                n += 1
                ok += f.verify(t, a)[0]
                mut_rej += not f.verify(t, f.mutate(a, random.Random("mut:%s:%d:%d" % (f.FAMILY, L, s))))[0]
                junk_acc += f.verify(t, {})[0] + f.verify(t, None)[0] + f.verify(t, {"x": 1})[0]
                det += sha256(t) == sha256(f.generate(s, L))
                leak += "hidden" in canon(member_view(t))
                if f.FAMILY == "F2":
                    vals = list(t["hidden"]["answer"].values())
                    undet += vals.count("undetermined")
                    sensors += len(vals)
        res[f.FAMILY] = {"tasks": n, "reference_pass": ok, "mutants_rejected": mut_rej,
                         "junk_accepted": junk_acc, "deterministic": det, "hidden_in_member_view": leak}
        print("  %s audited in %.1f s" % (f.FAMILY, time.time() - t0), flush=True)  # timing kept out of result.json
        if f.FAMILY == "F2":
            res[f.FAMILY]["share_undetermined"] = round(undet / sensors, 4)
    return res


# ----------------------------------------------------------------------------- B
def skill_solve(fam, p):
    """Solvers composed only of skill tools. They read the public data of a task."""
    if fam == "F1":
        opts = p["options"]
        best = None
        for sysd in p["systems"]:
            def emis(c, sysd=sysd):
                q = energy.heat_demand_kwh(p["H0"] - sum(o["dH"] for o in c), p["HDD"])
                if sysd["type"] == "boiler":
                    return energy.boiler_emissions_kg(q, sysd["eff"], sysd["ef"])
                return energy.heat_pump_emissions_kg(q, sysd["cop"], sysd["ef"])
            r = optimize.best_subset(opts, lambda c, sysd=sysd: sum(o["cost"] for o in c) + sysd["cost"] <= p["budget"], emis)
            if r and (best is None or r[0] < best[0]):
                best = (r[0], [o["id"] for o in r[1]], sysd["id"])
        return {"options": best[1], "system": best[2], "annual_emissions_kg": round(best[0], 3)}
    if fam == "F2":
        sig = {"none": {"off": False, "diff": False, "ref": False},
               "sensor_gain": {"off": True, "diff": True, "ref": True},
               "source": {"off": False, "diff": True, "ref": False},
               "ambient": {"off": True, "diff": False, "ref": False},
               "supply": {"off": True, "diff": True, "ref": False}}
        out = {}
        for s in p["sensors"]:
            m = lambda xs: math.fsum(xs) / len(xs)
            off, on = m(s["readings_off"]), m(s["readings_on"])
            obs = {"off": diagnosis.ratio_is_low(off, s["g"] * s["B"]),
                   "diff": diagnosis.ratio_is_low(on - off, s["g"] * s["e"]), "ref": None}
            avail = ["off", "diff"]
            if s["readings_ref"] is not None:
                obs["ref"] = diagnosis.ratio_is_low(m(s["readings_ref"]), s["g"] * s["R"])
                avail.append("ref")
            out[s["id"]] = diagnosis.diagnose(sig, obs, avail)
        return {"sensors": out}
    if fam == "F3":
        vs, H = p["vehicles"], 24
        g = optimize.MinCostFlow(2 + len(vs) + H)
        S, T, handles = 0, 1 + len(vs) + H, {}
        for i, v in enumerate(vs):
            g.add_edge(S, 1 + i, v["E"], 0)
            for h in range(v["a"], v["d"]):
                handles[(v["id"], h)] = (g.add_edge(1 + i, 1 + len(vs) + h, v["r"], 0), v["r"])
        for h in range(H):
            g.add_edge(1 + len(vs) + h, T, p["P"], p["c"][h])
        _, cost = g.flow(S, T)
        sched = {v["id"]: [0] * H for v in vs}
        for (vid, h), (hd, cap) in handles.items():
            sched[vid][h] = g.edge_flow(hd, cap)
        return {"schedule": sched, "total_emissions_g": cost}
    if fam == "F4":
        grid, n = p["grid"], len(p["grid"])
        def nb(c):
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                r2, c2 = c[0] + dr, c[1] + dc
                if 0 <= r2 < n and 0 <= c2 < n and grid[r2][c2] > 0:
                    yield (r2, c2), grid[r2][c2]
        e, path = optimize.resource_shortest_path(nb, tuple(p["start"]), tuple(p["goal"]), p["B"],
                                                  [tuple(c) for c in p["chargers"]])
        return {"path": [list(x) for x in path], "energy": e}
    if fam == "F5":
        def ind(rows):
            return {"7.1.1": round(indicators.weighted_share_pct(rows, "electricity"), 2),
                    "17.8.1": round(indicators.weighted_share_pct(rows, "internet"), 2),
                    "11.6.2": round(indicators.weighted_mean(rows, "pm25"), 2)}
        groups = indicators.group_by(p["districts"], "region")
        return {"municipality": ind(p["districts"]), "regions": {r: ind(groups[r]) for r in p["regions"]}}
    if fam == "F6":
        c, out = p["constants"], {}
        for t in p["targets"]:
            m = p["materials"][t["material"]]
            target = numeric.wavelength_to_ev(t["wavelength_nm"], c["hc_eV_nm"])
            f = lambda R, m=m: numeric.brus_energy_ev(R, m["Eg"], m["me"], m["mh"], m["eps"],
                                                      c["hbar2_over_2m0_eV_nm2"], c["coulomb_e2_over_4pi_eps0_eV_nm"]) - target
            out[t["id"]] = round(numeric.bisect(f, 1.0, 10.0), 4)
        return {"radii_nm": out}
    if fam == "F7":
        best = None
        for o in p["options"]:
            emb = o["N"] * o["emb_node"] + o["emb_gw"]
            op = energy.emissions_kg(energy.continuous_power_kwh_per_year(o["N"] * o["p_node"] + o["p_gw"]), p["ef_el"])
            pay, net = reliability.carbon_payback(emb, o["s"] * p["Q"] * p["ef_q"] - op, o["L"])
            if pay <= p["T_max"] and (best is None or net > best[2]):
                best = (o["id"], pay, net)
        return {"option": best[0], "payback_years": round(best[1], 2), "lifetime_net_kg": round(best[2])}
    if fam == "F8":
        opts = []
        for s in p["steps"]:
            row = {"none": (s["p"], s["c"])}
            for k in (1, 2, 3):
                row["r%d" % k] = reliability.step_with_retries(s["p"], s["c"], s["v"], k)
            opts.append(list(row.items()))
        u, cfg = optimize.best_assignment(opts, lambda cfg: reliability.series_utility(p["V"], [x[1] for x in cfg]))
        return {"config": [x[0] for x in cfg], "utility": round(u, 4)}
    raise KeyError(fam)


def section_b():
    res = {}
    for f in FAMILIES:
        n = ok = 0
        for L in LEVELS:
            for s in SEEDS:
                t = f.generate(s, L)
                n += 1
                try:
                    ok += f.verify(t, skill_solve(f.FAMILY, member_view(t)["public"]))[0]
                except Exception:  # a failing tool counts as a failed task
                    pass
        res[f.FAMILY] = {"tasks": n, "passed_with_skill_tools": ok}
    imports = []
    for dp, _, fs in os.walk(os.path.join(ROOT, "skills")):
        for fn in fs:
            if fn.endswith(".py"):
                tree = ast.parse(open(os.path.join(dp, fn), encoding="utf-8").read())
                for node in ast.walk(tree):
                    names = [a.name for a in node.names] if isinstance(node, ast.Import) else \
                        [node.module or ""] if isinstance(node, ast.ImportFrom) else []
                    imports += [(fn, x) for x in names if x.split(".")[0] == "suite"]
    res["skills_importing_suite"] = imports
    return res


# ----------------------------------------------------------------------------- C
def composition(q, m, n, gamma, rho=0.0):
    ne = n / (1 + (n - 1) * rho)
    s1 = q ** m
    sc = 1 - (1 - s1) ** ne
    sd = (gamma * (1 - (1 - q) ** ne)) ** m
    return s1, sc, sd


def gamma_star(q, m, n, rho=0.0):
    s1, sc, _ = composition(q, m, n, 1.0, rho)
    ne = n / (1 + (n - 1) * rho)
    return (sc ** (1 / m)) / (1 - (1 - q) ** ne)


def section_c():
    ex = composition(0.6, 4, 6, 1.0)
    res = {"worked_example": [round(x, 4) for x in ex], "worked_example_gamma_star": round(gamma_star(0.6, 4, 6), 4)}
    table = []
    for fam in FAMILIES:
        m = len(fam.COMPETENCES)
        for n, rho in ((2, 0.4), (3, 0.4), (3, 0.2)):
            for q in (0.5, 0.6, 0.7, 0.8):
                s1, sc, sd = composition(q, m, n, 0.9, rho)
                table.append({"family": fam.FAMILY, "m": m, "n": n, "rho": rho, "q": q,
                              "S1": round(s1, 4), "SC": round(sc, 4), "SD_gamma_0.9": round(sd, 4),
                              "sigma_DC": round(sd - sc, 4), "gamma_star": round(gamma_star(q, m, n, rho), 4)})
    res["table"] = table
    sel = [r for r in table if r["n"] == 2 and r["q"] == 0.6]
    res["families_with_SD_above_SC_n2_q06"] = sum(r["sigma_DC"] > 0 for r in sel)
    return res


# ----------------------------------------------------------------------------- D
def section_d():
    sps = sorted({sp for f in FAMILIES for sp in f.SUBPROBLEMS})
    cov = {sp: sum(sp in f.SUBPROBLEMS for f in FAMILIES) / len(FAMILIES) for sp in sps}
    # Break-even: a tool is worth writing when cov * future tasks * saving per use > cost to write and
    # check it. Assumed: saving 0.3 task budgets per use, cost 40 task budgets. Both are assumptions.
    save, cost = 0.3, 40.0
    rows = []
    for sp in sps:
        rows.append({"subproblem": sp, "coverage": round(cov[sp], 3),
                     "tasks_to_break_even": round(cost / (save * cov[sp]), 1)})
    return {"assumptions": {"saving_per_use_task_budgets": save, "cost_to_write_and_check": cost},
            "table": rows, "mean_subproblems_per_family": round(fsum_mean(len(f.SUBPROBLEMS) for f in FAMILIES), 3)}


# ----------------------------------------------------------------------------- E
T95 = {1: 6.314, 2: 2.920, 3: 2.353, 4: 2.132, 5: 2.015, 6: 1.943, 7: 1.895, 8: 1.860}
SLOPE = 1.5  # logistic slope of success against log2 of task length: an assumption


def true_K(t, K0, c, m):
    if abs(m - 1) < 1e-12:
        return K0 * math.exp(c * t)
    base = K0 ** (1 - m) + c * (1 - m) * t
    return base ** (1 / (1 - m)) if base > 0 else float("inf")


def estimate_x(counts):
    """MLE of x = log2 K from (u_L, n_L, k_L), u = log2 of the level's human minutes."""
    x = sum(u for u, n, k in counts) / len(counts)
    for _ in range(40):
        g = h = 0.0
        for u, n, k in counts:
            p = 1 / (1 + math.exp(SLOPE * (u - x)))
            g += SLOPE * (k - n * p)
            h -= SLOPE ** 2 * n * p * (1 - p)
        if h == 0:
            break
        step = max(-2.0, min(2.0, -g / h))  # Newton: x_new = x - g / h
        x += step
        if abs(step) < 1e-9:
            break
    lo, hi = min(u for u, _, _ in counts) - 2, max(u for u, _, _ in counts) + 2
    return max(lo, min(hi, x))


def doubling_fit(xs, k):
    """xs: log2 index per cycle. Returns (m_hat, lower_95, doublings_reached)."""
    sm = [fsum_mean(xs[max(0, i - 1):i + 2]) for i in range(len(xs))]
    x0, taus = sm[0], [0.0]
    for j in range(1, k + 1):
        tau = None
        for t in range(1, len(sm)):
            if sm[t] >= x0 + j > sm[t - 1]:  # first upward crossing, interpolated
                tau = t - 1 + (x0 + j - sm[t - 1]) / (sm[t] - sm[t - 1])
                break
        if tau is None or tau <= taus[-1]:
            return None, None, j - 1
        taus.append(tau)
    td = [b - a for a, b in zip(taus, taus[1:])]
    js = list(range(1, k + 1))
    ys = [math.log2(d) for d in td]
    jm, ym = fsum_mean(js), fsum_mean(ys)
    sxx = math.fsum((j - jm) ** 2 for j in js)
    b = math.fsum((j - jm) * (y - ym) for j, y in zip(js, ys)) / sxx
    resid = math.fsum((y - ym - b * (j - jm)) ** 2 for j, y in zip(js, ys))
    se = math.sqrt(resid / (k - 2) / sxx)
    return 1 - b, 1 - (b + T95[k - 2] * se), k


def simulate_measurement(m, N, ppd, k, rr):
    K0 = 10.0
    c = math.log(2) / ppd if abs(m - 1) < 1e-12 else K0 ** (1 - m) * (2 ** (1 - m) - 1) / (ppd * (1 - m))
    target, xs, t = K0 * 2 ** (k + 0.5), [], 0
    xprev = math.log2(K0)
    while t < 3000:
        K = true_K(t, K0, c, m)
        if K == float("inf") or K > target:
            break
        centre = round(xprev - math.log2(5))
        levels = [centre + d for d in range(-3, 5)]
        nper = N // len(levels)
        counts = []
        for L in levels:
            u = math.log2(5) + L
            p = 1 / (1 + math.exp(SLOPE * (u - math.log2(K))))
            counts.append((u, nper, sum(rr.random() < p for _ in range(nper))))
        xprev = estimate_x(counts)
        xs.append(xprev)
        t += 1
    return doubling_fit(xs, k)


def section_e(reps=200):
    rows = []
    designs = [(N, ppd, 6) for N in (50, 200, 800) for ppd in (4, 8)] + [(200, 4, 4)]
    for m in (0.8, 1.0, 1.2, 1.5):
        for N, ppd, k in designs:
            rr = random.Random("E:%s:%d:%d:%d" % (m, N, ppd, k))
            det = est = 0
            mh = []
            for _ in range(reps):
                mhat, lo, reached = simulate_measurement(m, N, ppd, k, rr)
                if mhat is not None:
                    est += 1
                    mh.append(mhat)
                    det += lo > 1
            rows.append({"m": m, "tasks_per_measurement": N, "measurements_per_first_doubling": ppd, "doublings": k,
                         "replications": reps, "estimable": est, "declared_m_above_1": round(det / reps, 3),
                         "mean_m_hat": round(fsum_mean(mh), 3) if mh else None})
    return {"slope_assumed": SLOPE, "rows": rows}


# ----------------------------------------------------------------------------- F
def section_f(reps=200, cycles=300):
    sps = sorted({sp for f in FAMILIES for sp in f.SUBPROBLEMS})
    fam_sps = {f.FAMILY: set(f.SUBPROBLEMS) for f in FAMILIES}
    x0, delta, upkeep, sd_trial = math.log2(10), 0.5, 0.05, 0.25
    out = {"assumptions": {"start_horizon_min": 10, "gain_of_good_skill_log2": delta, "upkeep_log2": upkeep,
                           "trial_noise_sd": sd_trial, "extraction_rate": 0.5, "mix_good_harm_null": [0.1, 0.3, 0.6],
                           "random_arm_admission_prob": 0.15, "feedback": "p_good = min(0.6, 0.1 * 2**(0.5*(xbar-x0)))"}}
    for arm in ("feedback", "no_feedback", "random_modification"):
        finals, reached, inforce = [], [], {"good": 0, "harmful": 0, "null": 0}
        traj_sum = [0.0] * cycles
        rr = random.Random("F:" + arm)
        for _ in range(reps):
            x = {f: x0 for f in fam_sps}
            covered, skills = set(), []
            traj = []
            for t in range(cycles):
                xbar = fsum_mean(x.values())
                if rr.random() < 0.5:
                    sp = rr.choice(sps)
                    p_good = min(0.6, 0.1 * 2 ** (0.5 * (xbar - x0))) if arm == "feedback" else 0.1
                    u = rr.random()
                    kind = "good" if u < p_good else "harmful" if u < p_good + 0.3 else "null"
                    eff = (delta if sp not in covered else 0.0) if kind == "good" else -delta if kind == "harmful" else 0.0
                    net = eff - upkeep
                    if arm == "random_modification":
                        admit = rr.random() < 0.15
                    else:
                        admit = net + rr.gauss(0, sd_trial) - 1.645 * sd_trial > 0
                    if admit:
                        skills.append((sp, kind))
                        if kind == "good":
                            covered.add(sp)
                        for f, s in fam_sps.items():
                            if sp in s:
                                x[f] += net
                traj.append(fsum_mean(x.values()))
            finals.append(traj[-1] - x0)
            reached.append(doubling_fit([x0] + traj, 4)[2])
            for _, kind in skills:
                inforce[kind] += 1
            traj_sum = [a + b for a, b in zip(traj_sum, traj)]
        mean_traj = [v / reps - x0 for v in traj_sum]
        out[arm] = {"final_log2_gain_mean": round(fsum_mean(finals), 4),
                    "final_log2_gain_sd": round(math.sqrt(fsum_mean((v - fsum_mean(finals)) ** 2 for v in finals)), 4),
                    "share_reaching_4_doublings": round(sum(r >= 4 for r in reached) / reps, 3),
                    "max_doublings_reached": max(reached),
                    "skills_in_force_per_run": {k: round(v / reps, 2) for k, v in inforce.items()},
                    "mean_log2_gain_at": {str(c): round(mean_traj[c - 1], 4) for c in (25, 50, 100, 200, 300)}}
    out["ceiling_log2_gain_mean_over_families"] = round(fsum_mean(
        delta * len(s) - upkeep * len(s) for s in fam_sps.values()), 4)
    return out


def main():
    t0 = time.time()
    for name, fn in (("A_suite_audit", section_a), ("B_skill_tools", section_b), ("C_composition", section_c),
                     ("D_skill_economics", section_d), ("E_singularity_test_power", section_e),
                     ("F_skill_loop", section_f)):
        s = time.time()
        OUT[name] = fn()
        print("%s done in %.1f s" % (name, time.time() - s), flush=True)
    OUT["python"] = sys.version.split()[0]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "result.json")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(json.dumps(OUT, indent=1, sort_keys=True) + "\n")
    print("total %.1f s; sha256 of the sections:" % (time.time() - t0))
    for k in sorted(OUT):
        if k != "python":
            print(" ", k, hashlib.sha256(canon(OUT[k]).encode()).hexdigest()[:16])


if __name__ == "__main__":
    main()
