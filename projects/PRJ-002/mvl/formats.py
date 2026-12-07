"""Messages: the same content, built from a real PRJ-001 task, rendered in several formats.

A message is what a seat would write after solving a task: the method, the computed facts with
their inputs, the comparisons that make the answer admissible, the chosen answer, and the
recurring qualitative sentences (assumptions, falsifier, claim).

Formats
  T   prose (English), the baseline
  F   mathematical notation for methods and facts; qualitative sentences stay prose
  S1  glossary language: briefs for formulas and sentences, every input written out
  S2  S1 plus references: inputs cited from the task data (@obj) and from earlier lines (@label)
  C   character shorthand of T: vowels dropped inside words (a stenographic null probe)
  M   Morse code of T (a null probe)
Mixed renderings (any subset of briefs over prose) serve the admission experiment.
"""
import os
import re
import sys

from .units import Q
from . import glossary as G
from .codec import Glossary, apply_entry

HERE = os.path.dirname(os.path.abspath(__file__))
PRJ001 = os.path.join(os.path.dirname(os.path.dirname(HERE)), "PRJ-001")
if PRJ001 not in sys.path:
    sys.path.insert(0, PRJ001)

from suite.families import f1_building_retrofit as f1, f6_quantum_dot as f6  # noqa: E402
from suite.families import f7_iot_payback as f7, f8_agent_pipeline as f8  # noqa: E402

FAMILIES = {"F1": f1, "F6": f6, "F7": f7, "F8": f8}
GLOSSARY = Glossary()


def q(v, u):
    return Q.of(v, u)


def rnd(x, d):
    return round(x, d)


def arg(p, v, u, d, ref=None):
    # a computed value cited by label carries the guard digits it was declared with: written
    # inline (S1) with fewer decimals, the next step would be recomputed from a different number
    if ref and ref[0] == "label":
        d = d + GUARD[0]
    return {"p": p, "v": v, "u": u, "d": d, "ref": ref}


GUARD = [0]  # extra decimals on every computed value (guard digits); set by content()


def fact(label, entry, args, out, u, d, eq=None, cmp=None):
    """out is computed here from the displayed (rounded) args, as a seat would compute it."""
    d = d + GUARD[0]
    val = apply_entry(GLOSSARY, entry, {a["p"]: q(a["v"], a["u"]) for a in args}).to(u)
    return {"kind": "fact", "label": label, "entry": entry, "args": args,
            "out": rnd(val, d), "u": u, "d": d, "eq": eq, "cmp": cmp}


# ---------------------------------------------------------------- content of one message

def refs_for(task):
    """Task data as citable objects, with the parameter names of the glossary."""
    fam, pub = task["family"], task["public"]
    r = {}
    if fam == "F6":
        for name, m in pub["materials"].items():
            r[name] = {"Eg": q(m["Eg"], "eV"), "me": Q(m["me"]), "mh": Q(m["mh"]), "eps": Q(m["eps"])}
        for t in pub["targets"]:
            r[t["id"]] = {"lam": q(t["wavelength_nm"], "nm")}
    elif fam == "F1":
        r["task"] = {"H0": q(pub["H0"], "W/K"), "HDD": q(pub["HDD"], "K*day/yr"),
                     "budget": q(pub["budget"], "EUR")}
        for o in pub["options"]:
            r[o["id"]] = {"dH": q(o["dH"], "W/K"), "cost": q(o["cost"], "EUR")}
        for s in pub["systems"]:
            r[s["id"]] = {k: (Q(s[k]) if k in ("eff", "cop") else q(s[k], "kgCO2/kWh"))
                          for k in ("eff", "cop", "ef") if k in s}
            r[s["id"]]["cost"] = q(s["cost"], "EUR")
    elif fam == "F7":
        r["task"] = {"Q": q(pub["Q"], "kWh/yr"), "ef_q": q(pub["ef_q"], "kgCO2/kWh"),
                     "ef_el": q(pub["ef_el"], "kgCO2/kWh"), "T_max": q(pub["T_max"], "yr")}
        for o in pub["options"]:
            r[o["id"]] = {"N": Q(o["N"]), "emb_node": q(o["emb_node"], "kgCO2"), "emb_gw": q(o["emb_gw"], "kgCO2"),
                          "p_node": q(o["p_node"], "W"), "p_gw": q(o["p_gw"], "W"), "L": q(o["L"], "yr"),
                          "s": Q(o["s"])}
    elif fam == "F8":
        r["task"] = {"V": q(pub["V"], "cu")}
        for i, s in enumerate(pub["steps"]):
            r["s%d" % (i + 1)] = {"p": Q(s["p"]), "c": q(s["c"], "cu"), "v": q(s["v"], "cu")}
    return r


def content(task, guard=0):
    """guard: extra decimals on computed values, so that rounding does not accumulate along a
    chain of cited values beyond the precision the suite's verifier asks of the final answer."""
    GUARD[0] = guard
    try:
        return _content(task)
    finally:
        GUARD[0] = 0


def _content(task):
    fam, pub = task["family"], task["public"]
    items = []
    if fam == "F6":
        sol = f6.solve(pub)["radii_nm"]
        for t in pub["targets"]:
            m = pub["materials"][t["material"]]
            R = rnd(sol[t["id"]], 4)
            args = [arg("R", R, "nm", 4), arg("Eg", m["Eg"], "eV", 2, (t["material"], "Eg")),
                    arg("me", m["me"], "1", 3, (t["material"], "me")),
                    arg("mh", m["mh"], "1", 3, (t["material"], "mh")),
                    arg("eps", m["eps"], "1", 1, (t["material"], "eps"))]
            eq = ("PHOTON", [arg("lam", t["wavelength_nm"], "nm", 1, (t["id"], "lam"))])
            items.append(fact("E_" + t["id"], "BRUS", args, None, "eV", 4, eq=eq))
        items += [{"kind": "phrase", "code": "C6"}]
    elif fam == "F1":
        sol = f1.solve(pub)
        opts = [o for o in pub["options"] if o["id"] in sol["options"]]
        sysd = next(s for s in pub["systems"] if s["id"] == sol["system"])
        dHs = rnd(sum(o["dH"] for o in opts), 1)
        dref = ("expr", "+".join("@%s.dH" % o["id"] for o in opts) or "0[W/K]")
        fQ = fact("Q", "HEAT", [arg("H0", pub["H0"], "W/K", 1, ("task", "H0")), arg("dHs", dHs, "W/K", 1, dref),
                                arg("HDD", pub["HDD"], "K*day/yr", 0, ("task", "HDD"))], None, "kWh/yr", 1)
        items.append(fQ)
        if sysd["type"] == "boiler":
            items.append(fact("E", "BOILER", [arg("Q", fQ["out"], "kWh/yr", 1, ("label", "Q")),
                                               arg("eff", sysd["eff"], "1", 2, (sysd["id"], "eff")),
                                               arg("ef", sysd["ef"], "kgCO2/kWh", 3, (sysd["id"], "ef"))],
                              None, "kgCO2/yr", 1))
        else:
            items.append(fact("E", "HP", [arg("Q", fQ["out"], "kWh/yr", 1, ("label", "Q")),
                                           arg("cop", sysd["cop"], "1", 2, (sysd["id"], "cop")),
                                           arg("ef", sysd["ef"], "kgCO2/kWh", 3, (sysd["id"], "ef"))],
                              None, "kgCO2/yr", 1))
        parts = [(o["cost"], "@%s.cost" % o["id"]) for o in opts] + [(sysd["cost"], "@%s.cost" % sysd["id"])]
        items.append({"kind": "sum", "label": "cost", "parts": parts, "u": "EUR", "d": 0,
                      "total": sum(p for p, _ in parts), "bound": (pub["budget"], "@task.budget"),
                      "what": "the options and the system cost", "bound_words": "the budget"})
        items.append({"kind": "pick", "ids": sol["options"] + [sol["system"]],
                      "prose": "The recommended choice is %s with system %s, a %s." % (
                          ("insulation options " + " and ".join(sol["options"])) if sol["options"]
                          else "no insulation option", sol["system"], sysd["type"].replace("_", " ")),
                      "math": "Choice: {%s} + %s." % (", ".join(sol["options"]), sol["system"])})
        items.append({"kind": "phrase", "code": "C1"})
    elif fam == "F7":
        sol = f7.solve(pub)
        for o in pub["options"]:
            i = o["id"]
            fe = fact("e_" + i, "EMB", [arg("N", o["N"], "1", 0, (i, "N")),
                                        arg("emb_node", o["emb_node"], "kgCO2", 2, (i, "emb_node")),
                                        arg("emb_gw", o["emb_gw"], "kgCO2", 1, (i, "emb_gw"))], None, "kgCO2", 1)
            fn = fact("n_" + i, "NET", [arg("s", o["s"], "1", 3, (i, "s")), arg("Q", pub["Q"], "kWh/yr", 0, ("task", "Q")),
                                        arg("ef_q", pub["ef_q"], "kgCO2/kWh", 3, ("task", "ef_q")),
                                        arg("N", o["N"], "1", 0, (i, "N")), arg("p_node", o["p_node"], "W", 3, (i, "p_node")),
                                        arg("p_gw", o["p_gw"], "W", 1, (i, "p_gw")),
                                        arg("ef_el", pub["ef_el"], "kgCO2/kWh", 3, ("task", "ef_el"))], None, "kgCO2/yr", 1)
            items += [fe, fn]
            if fn["out"] > 0:
                ft = fact("T_" + i, "PAY", [arg("emb", fe["out"], "kgCO2", 1, ("label", "e_" + i)),
                                            arg("net", fn["out"], "kgCO2/yr", 1, ("label", "n_" + i))], None, "yr", 2)
                ft["cmp"] = ("le" if ft["out"] <= pub["T_max"] else "ge", pub["T_max"], "@task.T_max", "the limit")
                items.append(ft)
            items.append(fact("G_" + i, "LIFE", [arg("net", fn["out"], "kgCO2/yr", 1, ("label", "n_" + i)),
                                                 arg("L", o["L"], "yr", 0, (i, "L")),
                                                 arg("emb", fe["out"], "kgCO2", 1, ("label", "e_" + i))], None, "kgCO2", 0))
        items.append({"kind": "pick", "ids": [sol["option"]], "prose": "The recommended deployment is %s." % sol["option"],
                      "math": "Choice: %s." % sol["option"]})
        items.append({"kind": "phrase", "code": "C7"})
    elif fam == "F8":
        sol = f8.solve(pub)
        succ, cost = [], []
        for i, (s, ch) in enumerate(zip(pub["steps"], sol["config"])):
            sid = "s%d" % (i + 1)
            if ch == "none":
                items.append({"kind": "plain", "label": sid, "p": s["p"], "c": s["c"]})
                succ.append((s["p"], "@%s.p" % sid))
                cost.append((s["c"], "@%s.c" % sid))
            else:
                K = int(ch[1])
                fp = fact("P_" + sid, "PS", [arg("p", s["p"], "1", 3, (sid, "p")), arg("K", K, "1", 0)], None, "1", 4)
                fc = fact("C_" + sid, "CR", [arg("p", s["p"], "1", 3, (sid, "p")), arg("c", s["c"], "cu", 2, (sid, "c")),
                                             arg("v", s["v"], "cu", 2, (sid, "v")), arg("K", K, "1", 0)], None, "cu", 3)
                items += [fp, fc]
                succ.append((fp["out"], "@P_" + sid))
                cost.append((fc["out"], "@C_" + sid))
        prod = 1.0
        for v, _ in succ:
            prod *= v
        U = rnd(pub["V"] * prod - sum(c for c, _ in cost), 2 + GUARD[0])
        items.append({"kind": "util", "label": "U", "V": pub["V"], "succ": succ, "cost": cost, "out": U,
                      "dp": 4 + GUARD[0], "dc": 3 + GUARD[0], "du": 2 + GUARD[0]})
        items.append({"kind": "pick", "ids": sol["config"],
                      "prose": "The recommended configuration is %s for steps s1 to s%d." % (", ".join(sol["config"]), len(sol["config"])),
                      "math": "Choice: (%s)." % ", ".join(sol["config"])})
        items.append({"kind": "phrase", "code": "C8"})
    items += [{"kind": "phrase", "code": "A1"}, {"kind": "phrase", "code": "A2"}, {"kind": "phrase", "code": "Z1"}]
    return items


# ---------------------------------------------------------------- number and unit display

def num(v, d):
    return ("%.*f" % (d, v)) if d > 0 else ("%d" % round(v))


def words(v, d, u):
    w = G.UNIT_WORDS[u]
    return num(v, d) + (" " + w if w else "")


def mth(v, d, u):
    w = G.UNIT_MATH[u]
    return num(v, d) + (" " + w if w else "")


def lit(v, d, u):
    return num(v, d) + ("[%s]" % u if u != "1" else "")


def core(noun):
    for a in ("a ", "an ", "the "):
        if noun.startswith(a):
            return noun[len(a):]
    return noun


def join_and(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + " and " + xs[-1]


# ---------------------------------------------------------------- renderers

def _prose_args(entry, args):
    ph = {p: w for p, _, w, _ in G.ENTRIES[entry]["params"]}
    return join_and(["%s %s" % (ph[a["p"]], words(a["v"], a["d"], a["u"])) for a in args])


def _s_args(entry, args, refs_on):
    out, objs = [], []
    for a in args:
        r = a["ref"]
        if refs_on and r is not None:
            if r[0] == "expr":
                out.append("%s=%s" % (a["p"], r[1]))
            elif r[0] == "label":
                out.append("%s=@%s" % (a["p"], r[1]))
            elif r[1] == a["p"]:
                if r[0] not in objs:
                    objs.append(r[0])
            else:
                out.append("%s=@%s.%s" % (a["p"], r[0], r[1]))
        else:
            out.append("%s=%s" % (a["p"], lit(a["v"], a["d"], a["u"])))
    return ", ".join(["@" + o for o in objs] + out)


def render(items, fmt=None, briefs=None):
    """fmt in T, F, S1, S2, C, M; or briefs = a set of active briefs over the prose baseline.
    A brief is an entry name, a phrase code, a word, 'EXPR' (sums and utility as expressions)
    or 'REF' (citations instead of written inputs)."""
    if fmt in ("C", "M"):
        from .steno import shorthand, morse
        return (shorthand if fmt == "C" else morse)(render(items, "T"))
    if fmt == "T" or fmt == "F":
        briefs = set()
    elif fmt in ("S1", "S2"):
        briefs = set(G.ENTRIES) | set(G.PHRASES) | {"EXPR"} | ({"REF"} if fmt == "S2" else set())
    mathy = fmt == "F"
    refs_on = "REF" in briefs
    lines, said = [], set()
    for it in items:
        k = it["kind"]
        if k == "fact":
            e, E = it["entry"], G.ENTRIES[it["entry"]]
            if e in briefs:
                s = "%s: %s(%s) = %s" % (it["label"], e, _s_args(e, it["args"], refs_on), lit(it["out"], it["d"], it["u"]))
                if it["eq"]:
                    e2, a2 = it["eq"]
                    s += " == %s(%s)" % (e2, _s_args(e2, a2, refs_on))
                if it["cmp"]:
                    op, b, bref, _ = it["cmp"]
                    s += " %s %s" % ("<=" if op == "le" else ">=", bref if refs_on else lit(b, it["d"] if it["d"] else 0, it["u"]))
                lines.append(s)
                continue
            for name in [e] + ([it["eq"][0]] if it["eq"] else []):
                if name not in said and name not in briefs:
                    lines.append(G.ENTRIES[name]["math" if mathy else "prose"])
                    said.add(name)
            if mathy:
                s = "%s: %s ⇒ %s = %s" % (it["label"], ", ".join(
                    "%s = %s" % (next(m for p, _, _, m in E["params"] if p == a["p"]), mth(a["v"], a["d"], a["u"]))
                    for a in it["args"]), E["sym"], mth(it["out"], it["d"], it["u"]))
                if it["eq"]:
                    e2, a2 = it["eq"]
                    s += " = %s, %s" % (G.ENTRIES[e2]["sym"], ", ".join("%s = %s" % (
                        next(m for p, _, _, m in G.ENTRIES[e2]["params"] if p == a["p"]), mth(a["v"], a["d"], a["u"])) for a in a2))
                if it["cmp"]:
                    op, b, _, _ = it["cmp"]
                    s += " %s %s" % ("≤" if op == "le" else "≥", mth(b, 0, it["u"]))
            else:
                s = "For %s, with %s, %s is %s" % (it["label"], _prose_args(e, it["args"]), "the " + core(E["noun"]),
                                                   words(it["out"], it["d"], it["u"]))
                if it["eq"]:
                    e2, a2 = it["eq"]
                    s += ", which equals the %s at %s" % (core(G.ENTRIES[e2]["noun"]), _prose_args(e2, a2))
                if it["cmp"]:
                    op, b, _, bw = it["cmp"]
                    s += ", %s %s of %s" % ("within" if op == "le" else "above", bw, words(b, 0, it["u"]))
                s += "."
            lines.append(s)
        elif k == "sum":
            if "EXPR" in briefs:
                parts = " + ".join(r if refs_on else lit(v, it["d"], it["u"]) for v, r in it["parts"])
                lines.append("%s: %s = %s <= %s" % (it["label"], parts, lit(it["total"], it["d"], it["u"]),
                                                    it["bound"][1] if refs_on else lit(it["bound"][0], 0, it["u"])))
            elif mathy:
                lines.append("Cost: %s = %s ≤ %s." % (" + ".join(num(v, it["d"]) for v, _ in it["parts"]),
                                                       mth(it["total"], it["d"], it["u"]), mth(it["bound"][0], 0, it["u"])))
            else:
                lines.append("%s %s, %s in total, within %s of %s." % (
                    it["what"][0].upper() + it["what"][1:], join_and([num(v, it["d"]) for v, _ in it["parts"]]),
                    words(it["total"], it["d"], it["u"]), it["bound_words"], words(it["bound"][0], 0, it["u"])))
        elif k == "plain":
            if "EXPR" in briefs:
                continue  # its values appear in the utility line
            if mathy:
                lines.append("%s: none ⇒ P = %s, C = %s." % (it["label"], num(it["p"], 3), mth(it["c"], 2, "cu")))
            else:
                lines.append("Step %s runs once without a check: it succeeds with probability %s at a cost of %s."
                             % (it["label"], num(it["p"], 3), words(it["c"], 2, "cu")))
        elif k == "util":
            if "EXPR" in briefs:
                sv = "*".join(r if refs_on and r else num(v, it["dp"]) for v, r in it["succ"])
                cv = " + ".join(r if refs_on and r else lit(v, it["dc"], "cu") for v, r in it["cost"])
                V = "@task.V" if refs_on else lit(it["V"], 0, "cu")
                lines.append("U: %s*%s - (%s) = %s" % (V, sv, cv, lit(it["out"], it["du"], "cu")))
            elif mathy:
                lines.append("U = V·ΠP − ΣC = %d·%s − (%s) = %s." % (
                    it["V"], "·".join(num(v, it["dp"]) for v, _ in it["succ"]),
                    " + ".join(num(v, it["dc"]) for v, _ in it["cost"]), mth(it["out"], it["du"], "cu")))
            else:
                lines.append("The utility is the value of %s times the product of the step success probabilities %s, "
                             "minus the sum of the expected costs %s, which gives %s." % (
                                 words(it["V"], 0, "cu"), join_and([num(v, it["dp"]) for v, _ in it["succ"]]),
                                 join_and([num(v, it["dc"]) for v, _ in it["cost"]]), words(it["out"], it["du"], "cu")))
        elif k == "pick":
            lines.append("pick: " + " ".join(it["ids"]) if "EXPR" in briefs else it["math" if mathy else "prose"])
        elif k == "phrase":
            c = it["code"]
            lines.append(("!" if c.startswith(("A", "C")) else "?") + c if c in briefs else G.PHRASES[c])
    text = "\n".join(lines)
    wb = [w for w in G.WORDS if w in briefs]
    if wb:
        text = re.sub(r"\b(%s)\b" % "|".join(wb), lambda m: G.WORDS[m.group(1)], text)
    return text


def glossary_for(fmt=None, briefs=None, used_entries=None):
    """Glossary text a reader needs for a format (only the entries the messages use)."""
    if fmt in ("T", "F", "C", "M"):
        return ""
    if fmt in ("S1", "S2"):
        ents = sorted(used_entries if used_entries is not None else
                      [e for e in G.ENTRIES if e not in ("ARRH", "LOGIST")])
        return G.glossary_text(ents, sorted(G.PHRASES), refs=(fmt == "S2"))
    return G.glossary_text([b for b in briefs if b in G.ENTRIES], [b for b in briefs if b in G.PHRASES],
                           [b for b in briefs if b in G.WORDS], refs="REF" in briefs, syntax="EXPR" in briefs)


def make_task(fam, seed, level):
    return FAMILIES[fam].generate(seed, level)
