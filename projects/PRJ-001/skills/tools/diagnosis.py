"""SK-T06 identifiability check and diagnosis among single causes.

A cause is described by its signature: for each observable, whether the cause lowers it.
Causes with the same signature over the observables available cannot be told apart; the
honest answer is then 'undetermined', or the observable that separates them is requested.
"""


def separable(signatures, available):
    """Group causes by their signature restricted to the available observables."""
    groups = {}
    for cause, sig in signatures.items():
        key = tuple(sig[o] for o in available)
        groups.setdefault(key, []).append(cause)
    return groups


def diagnose(signatures, observed, available):
    """observed: dict observable -> bool (is it lowered?). Returns a cause, 'undetermined' or 'no match'."""
    key = tuple(observed[o] for o in available)
    match = separable(signatures, available).get(key, [])
    if len(match) == 1:
        return match[0]
    return "undetermined" if match else "no match"


def separating_observables(signatures, a, b, candidates):
    """Observables, among candidates, that would separate cause a from cause b."""
    return [o for o in candidates if signatures[a][o] != signatures[b][o]]


def ratio_is_low(observed_mean, nominal, threshold=0.9):
    return observed_mean / nominal < threshold
