"""SK-T04 root finding and the Brus model of quantum confinement.

bisect needs a bracket on which f changes sign once; check monotonicity first (is_monotone).
"""
import math


def bisect(f, lo, hi, tol=1e-10, max_iter=300):
    flo = f(lo)
    if flo * f(hi) > 0:
        raise ValueError("no sign change on the bracket")
    for _ in range(max_iter):
        mid = (lo + hi) / 2
        fm = f(mid)
        if (fm > 0) == (flo > 0):
            lo, flo = mid, fm
        else:
            hi = mid
        if hi - lo < tol:
            break
    return (lo + hi) / 2


def is_monotone(f, lo, hi, n=1000):
    xs = [lo + (hi - lo) * i / n for i in range(n + 1)]
    ys = [f(x) for x in xs]
    d = [b - a for a, b in zip(ys, ys[1:])]
    return all(x < 0 for x in d) or all(x > 0 for x in d)


def brus_energy_ev(radius_nm, eg_ev, me, mh, eps_r, hbar2_over_2m0=0.0380998, coulomb=1.439965):
    """E(R) = Eg + hbar^2 pi^2 / (2 m0 R^2) (1/me + 1/mh) - 1.786 e^2 / (4 pi eps0 eps_r R); eV, nm."""
    return (eg_ev + hbar2_over_2m0 * math.pi ** 2 / radius_nm ** 2 * (1 / me + 1 / mh)
            - 1.786 * coulomb / (eps_r * radius_nm))


def wavelength_to_ev(lambda_nm, hc=1239.84198):
    return hc / lambda_nm
