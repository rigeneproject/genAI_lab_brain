"""Adapter between a message and the verifier of the PRJ-001 suite (closes P-B2 for the families).

The checker certifies that the arithmetic of a message is coherent; it does not know whether the
choice is the best one. This adapter rebuilds the task's answer from the message (the `pick:` line
and the labelled claims) and hands it to the suite's own `verify`, which holds the hidden data.
It lives on the verifier side: nothing here is served to a member.
"""
import re

from .formats import FAMILIES


def _claims(text):
    """label -> (first statement, claimed number as written)."""
    out = {}
    for line in text.splitlines():
        m = re.match(r"([A-Za-z]\w*): (.*)$", line.strip())
        if m and m.group(1) != "pick":
            num = re.search(r" = (-?\d+(?:\.\d+)?)", m.group(2))
            out[m.group(1)] = (m.group(2), float(num.group(1)) if num else None)
    return out


def _pick(text):
    for line in text.splitlines():
        if line.strip().startswith("pick:"):
            return line.strip()[5:].split()
    return None


def answer_from_message(task, text):
    fam, pub, c, pick = task["family"], task["public"], _claims(text), _pick(text)
    if fam == "F6":
        radii = {}
        for t in pub["targets"]:
            stmt = c.get("E_" + t["id"], ("", None))[0]
            m = re.search(r"\bR=(\d+(?:\.\d+)?)\[nm\]", stmt)
            if m:
                radii[t["id"]] = float(m.group(1))
        return {"radii_nm": radii}
    if pick is None:
        return None
    if fam == "F1":
        systems = {s["id"] for s in pub["systems"]}
        sysid = [p for p in pick if p in systems]
        return {"options": sorted(p for p in pick if p not in systems), "system": sysid[0] if sysid else None,
                "annual_emissions_kg": c.get("E", (None, None))[1]}
    if fam == "F7":
        o = pick[0]
        return {"option": o, "payback_years": c.get("T_" + o, (None, None))[1],
                "lifetime_net_kg": c.get("G_" + o, (None, None))[1]}
    if fam == "F8":
        return {"config": pick, "utility": c.get("U", (None, None))[1]}
    return None


def check_decision(task, text):
    """(ok, detail) from the suite's verifier."""
    ans = answer_from_message(task, text)
    if ans is None:
        return False, "no answer can be read from the message"
    try:
        return FAMILIES[task["family"]].verify(task, ans)
    except Exception as e:  # noqa: BLE001 - fail-closed
        return False, "verifier rejected the answer (%s)" % type(e).__name__
