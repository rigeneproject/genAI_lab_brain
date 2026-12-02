"""
Deterministic pre-validation filters F1, F2, F3 (Closed-Loop Discovery Spec §4).
"""

from .mdl import eval_safe_formula


def check_F1_viscous_limit(expr: str) -> tuple[bool, str]:
    """F1 (Limiting case): As rho -> 0 (viscous Stokes limit), v / ((dP*d)/mu) -> 1."""
    try:
        dP, d, mu, rho = 0.01, 0.0001, 2.0, 1e-6
        v_pred = eval_safe_formula(expr, dP, d, mu, rho)
        v_visc = (dP * d) / mu
        rel_err = abs(v_pred - v_visc) / v_visc
        if rel_err < 0.02:
            return True, f"Passed F1 (viscous limit rel_err={rel_err:.5f})"
        return False, f"Failed F1: in viscous limit v/v_visc = {v_pred/v_visc:.4f} != 1"
    except Exception as exc:
        return False, f"Failed F1 with exception: {exc}"


def check_F2_dimensional_consistency(expr: str) -> tuple[bool, str]:
    """
    F2 (Dimensional consistency): Exact SI [kg, m, s] fundamental-unit rescaling invariance.
    Under kg -> alpha*kg, m -> beta*m, s -> gamma*s, velocity v [m/s] MUST scale as (beta / gamma).
    """
    try:
        base = (45.0, 0.0025, 0.18, 980.0)
        v0 = eval_safe_formula(expr, *base)
        for alpha, beta, gamma in [(2.3, 1.7, 0.6), (0.4, 3.1, 2.2)]:
            dP_s = base[0] * alpha * (beta ** -1) * (gamma ** -2)
            d_s = base[1] * beta
            mu_s = base[2] * alpha * (beta ** -1) * (gamma ** -1)
            rho_s = base[3] * alpha * (beta ** -3)
            v_s = eval_safe_formula(expr, dP_s, d_s, mu_s, rho_s)
            expected = v0 * (beta / gamma)
            if abs(v_s - expected) / max(1e-12, abs(expected)) > 1e-6:
                return False, f"Failed F2: unit rescaling broke dimensional invariance ({v_s:.5f} vs {expected:.5f})"
        return True, "Passed F2 (exact SI [kg, m, s] invariance)"
    except Exception as exc:
        return False, f"Failed F2 with exception: {exc}"


def check_F3_principles(expr: str) -> tuple[bool, str]:
    """
    F3 (Executable thought experiment): evaluates constructed scenarios without data:
      1. Zero driving pressure equilibrium: dP -> 0+ implies v -> 0.
      2. Strict positivity & pressure monotonicity: 0 < v(dP_1) < v(dP_2) for 0 < dP_1 < dP_2.
    """
    try:
        v_zero = eval_safe_formula(expr, 1e-12, 0.002, 0.1, 1000.0)
        if abs(v_zero) > 1e-6:
            return False, f"Failed F3: nonzero flow ({v_zero}) at zero pressure drop"
        for dP in [0.1, 10.0, 1e4, 1e6]:
            v1 = eval_safe_formula(expr, dP, 0.002, 0.1, 1000.0)
            v2 = eval_safe_formula(expr, dP * 1.5, 0.002, 0.1, 1000.0)
            if v1 <= 0 or v2 <= v1:
                return False, f"Failed F3: violated positivity or pressure monotonicity at dP={dP}"
        return True, "Passed F3 (positivity, zero-pressure equilibrium, pressure monotonicity)"
    except Exception as exc:
        return False, f"Failed F3 with exception: {exc}"
