"""Quantities whose unit is a vector of exponents over six base dimensions.

A unit is (scale to SI, dimension vector). Adding two quantities requires equal dimension
vectors; multiplying adds the vectors; a power multiplies them. A dimension mismatch is the
'parity check' of the language: a corrupted formula or a swapped unit usually breaks it.
Standard library only.
"""
import math
import re

DIMS = ("L", "M", "T", "K", "CO2", "MONEY")  # length, mass, time, temperature, kg CO2e, money
ZERO = (0,) * len(DIMS)


def _d(**kw):
    return tuple(kw.get(n, 0) for n in DIMS)


_J = _d(L=2, M=1, T=-2)
BASE_UNITS = {
    "1": (1.0, ZERO),
    "m": (1.0, _d(L=1)), "nm": (1e-9, _d(L=1)),
    "kg": (1.0, _d(M=1)),
    "s": (1.0, _d(T=1)), "h": (3600.0, _d(T=1)), "day": (86400.0, _d(T=1)),
    "yr": (8760 * 3600.0, _d(T=1)),
    "K": (1.0, _d(K=1)),
    "J": (1.0, _J), "eV": (1.602176634e-19, _J), "kWh": (3.6e6, _J), "Wh": (3600.0, _J),
    "W": (1.0, _d(L=2, M=1, T=-3)),
    "kgCO2": (1.0, _d(CO2=1)),
    "EUR": (1.0, _d(MONEY=1)), "cu": (1.0, _d(MONEY=1)),  # cu: the abstract cost unit of F8
}


class DimensionError(ValueError):
    pass


def parse_unit(text):
    """'kgCO2/kWh', 'K*day/yr', 'eV*nm^2', '1' -> (scale, dims)."""
    text = text.strip()
    if text in ("", "1"):
        return 1.0, ZERO
    scale, dims = 1.0, list(ZERO)
    for sign, name, power in re.findall(r"([*/]?)\s*([A-Za-z0-9]+)(?:\^(-?\d+))?", text):
        if name not in BASE_UNITS:
            raise DimensionError("unknown unit '%s'" % name)
        p = int(power) if power else 1
        if sign == "/":
            p = -p
        s, d = BASE_UNITS[name]
        scale *= s ** p
        dims = [a + p * b for a, b in zip(dims, d)]
    return scale, tuple(dims)


class Q:
    """A value in SI with its dimension vector."""
    __slots__ = ("v", "d")

    def __init__(self, v, d=ZERO):
        self.v, self.d = float(v), tuple(d)

    @staticmethod
    def of(value, unit):
        s, d = parse_unit(unit)
        return Q(value * s, d)

    def to(self, unit):
        s, d = parse_unit(unit)
        if d != self.d:
            raise DimensionError("cannot express %s in %s" % (fmt_dims(self.d), unit))
        return self.v / s

    def _same(self, o, op):
        o = o if isinstance(o, Q) else Q(o)
        if o.d != self.d:
            raise DimensionError("%s of %s and %s" % (op, fmt_dims(self.d), fmt_dims(o.d)))
        return o

    def __add__(self, o):
        o = self._same(o, "sum")
        return Q(self.v + o.v, self.d)

    def __sub__(self, o):
        o = self._same(o, "difference")
        return Q(self.v - o.v, self.d)

    def __mul__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.v * o.v, tuple(a + b for a, b in zip(self.d, o.d)))

    def __truediv__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        return Q(self.v / o.v, tuple(a - b for a, b in zip(self.d, o.d)))

    def __pow__(self, o):
        o = o if isinstance(o, Q) else Q(o)
        if o.d != ZERO:
            raise DimensionError("exponent with a dimension")
        if self.d != ZERO and o.v != int(o.v):
            raise DimensionError("non-integer power of a dimensioned quantity")
        return Q(self.v ** o.v, tuple(a * int(o.v) for a in self.d) if self.d != ZERO else ZERO)

    def __neg__(self):
        return Q(-self.v, self.d)

    def __pos__(self):
        return self

    def __repr__(self):
        return "Q(%g, %s)" % (self.v, fmt_dims(self.d))


def fmt_dims(d):
    parts = ["%s^%d" % (n, p) if p != 1 else n for n, p in zip(DIMS, d) if p]
    return "*".join(parts) or "1"


def dimensionless_fn(name):
    f = {"sqrt": math.sqrt, "log": math.log, "exp": math.exp}[name]

    def g(x):
        x = x if isinstance(x, Q) else Q(x)
        if name == "sqrt":
            if any(p % 2 for p in x.d):
                raise DimensionError("sqrt of odd dimension")
            return Q(f(x.v), tuple(p // 2 for p in x.d))
        if x.d != ZERO:
            raise DimensionError("%s of a dimensioned quantity" % name)
        return Q(f(x.v))
    return g
