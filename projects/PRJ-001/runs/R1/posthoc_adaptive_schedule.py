"""POST HOC (R8). Written after the second execution of run_r1.py had shown that, with measurements
on a fixed schedule, a fast takeoff (m = 1.5) is almost never estimable: its later doublings are
shorter than one measurement interval. This script does not change run_r1.py; it imports its
functions and adds one design: the interval between measurements shrinks so that every estimated
doubling gets about `ppd` measurements, as sec. 8.3 of the singularity draft requires (>= 4 per
doubling). It also counts the tasks spent on measurement, which a shrinking interval multiplies.

Expectations, written before this script was first run:
  P-1  At m = 1 the adaptive design declares m > 1 in at most 5 % of replications.
  P-2  At m = 1.5 the adaptive design is estimable in at least 90 % of replications and has
       power of at least 80 %.
  P-3  At m = 1.2 the adaptive design has power at least that of the fixed design with the
       same tasks per measurement and measurements per first doubling.
"""
import json
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
import run_r1 as R  # noqa: E402


def measure(K, xprev, N, rr):
    centre = round(xprev - math.log2(5))
    counts = []
    for L in [centre + d for d in range(-3, 5)]:
        u = math.log2(5) + L
        p = 1 / (1 + math.exp(R.SLOPE * (u - math.log2(K))))
        n = N // 8
        counts.append((u, n, sum(rr.random() < p for _ in range(n))))
    return R.estimate_x(counts)


def adaptive(m, N, ppd, k, rr):
    K0 = 10.0
    c = math.log(2) / ppd if abs(m - 1) < 1e-12 else K0 ** (1 - m) * (2 ** (1 - m) - 1) / (ppd * (1 - m))
    t, dt, xs, ts = 0.0, 1.0, [], []
    xprev = math.log2(K0)
    while len(xs) < 5000:
        K = R.true_K(t, K0, c, m)
        if K == float("inf") or K > K0 * 2 ** (k + 0.5):
            break
        xprev = measure(K, xprev, N, rr)
        xs.append(xprev)
        ts.append(t)
        if len(xs) >= 4:  # growth per unit time from the last four estimates (least squares)
            tt, yy = ts[-4:], xs[-4:]
            tm, ym = sum(tt) / 4, sum(yy) / 4
            g = sum((a - tm) * (b - ym) for a, b in zip(tt, yy)) / sum((a - tm) ** 2 for a in tt)
            dt = min(1.0, max(0.002, 1.0 / (ppd * g))) if g > 0 else 1.0
        t += dt
    # Crossing times on the actual measurement times.
    sm = [R.fsum_mean(xs[max(0, i - 1):i + 2]) for i in range(len(xs))]
    x0, taus = sm[0], [0.0]
    for j in range(1, k + 1):
        tau = None
        for i in range(1, len(sm)):
            if sm[i] >= x0 + j > sm[i - 1]:
                tau = ts[i - 1] + (x0 + j - sm[i - 1]) / (sm[i] - sm[i - 1]) * (ts[i] - ts[i - 1])
                break
        if tau is None or tau <= taus[-1]:
            return None, None, len(xs) * N
        taus.append(tau)
    td = [b - a for a, b in zip(taus, taus[1:])]
    js = list(range(1, k + 1))
    ys = [math.log2(d) for d in td]
    jm, ym = R.fsum_mean(js), R.fsum_mean(ys)
    sxx = math.fsum((j - jm) ** 2 for j in js)
    b = math.fsum((j - jm) * (y - ym) for j, y in zip(js, ys)) / sxx
    se = math.sqrt(math.fsum((y - ym - b * (j - jm)) ** 2 for j, y in zip(js, ys)) / (k - 2) / sxx)
    return 1 - b, 1 - (b + R.T95[k - 2] * se), len(xs) * N


def main(reps=200):
    rows = []
    for m in (0.8, 1.0, 1.2, 1.5):
        for N, ppd in ((200, 4), (200, 8), (800, 8)):
            rr = random.Random("PH:%s:%d:%d" % (m, N, ppd))
            det = est = 0
            spent, mh = [], []
            for _ in range(reps):
                mhat, lo, tasks = adaptive(m, N, ppd, 6, rr)
                spent.append(tasks)
                if mhat is not None:
                    est += 1
                    mh.append(mhat)
                    det += lo > 1
            rows.append({"m": m, "tasks_per_measurement": N, "measurements_per_doubling_target": ppd, "doublings": 6,
                         "estimable": est, "declared_m_above_1": round(det / reps, 3),
                         "mean_m_hat": round(R.fsum_mean(mh), 3) if mh else None,
                         "mean_tasks_spent_on_measurement": round(R.fsum_mean(spent))})
            print(rows[-1], flush=True)
    with open(os.path.join(HERE, "result_posthoc_adaptive.json"), "w", encoding="utf-8") as fh:
        fh.write(json.dumps({"rows": rows, "replications": reps}, indent=1, sort_keys=True) + "\n")


if __name__ == "__main__":
    main()
