"""SK-T03 indicator aggregation with an explicit missing-data rule (Agenda 2030 style).

Rule implemented: a unit whose value is missing (None) is left out of both numerator and
denominator. Other rules exist; the rule used must be the one the statement prescribes.
"""


def weighted_share_pct(rows, count_key, weight_key="population"):
    """100 * sum(count) / sum(weight) over rows whose count is not None."""
    kept = [r for r in rows if r[count_key] is not None]
    den = sum(r[weight_key] for r in kept)
    if den == 0:
        raise ValueError("no unit with data for %s" % count_key)
    return 100.0 * sum(r[count_key] for r in kept) / den


def weighted_mean(rows, value_key, weight_key="population"):
    kept = [r for r in rows if r[value_key] is not None]
    den = sum(r[weight_key] for r in kept)
    if den == 0:
        raise ValueError("no unit with data for %s" % value_key)
    return sum(r[weight_key] * r[value_key] for r in kept) / den


def group_by(rows, key):
    out = {}
    for r in rows:
        out.setdefault(r[key], []).append(r)
    return out
