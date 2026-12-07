"""PRJ-002, run R2: the interventions of waves 1-4 on the R1 corpus, and a study of the tolerance.

Waves: 1 fail-closed checker with limits, no label/object collision, no silent fusion of objects;
2 admission gate of glossary entries by an independent oracle and metamorphic properties;
3 strict citation (S2 only for inputs present in the task data); 4 claim sentences of the right
family and the decision handed to the suite's verifier. Messages carry one guard digit on
computed values. No member is called; nothing is admitted. From projects/PRJ-002:
    python -B runs/R2/run_r2.py

Corpus: the R1 evaluation split (F1, F6, F7, F8; levels 1-6; seeds 1,000,000-1,000,029; 720 tasks).

EXPECTATIONS, written before the first execution of this script.
Disclosure: before writing them I saw, for S2 with guard digits 0-3 in strict mode with the family,
0 lines flagged in every case, the suite accepting 664 / 720 / 720 / 720 messages, and S2/T medians
0.345 / 0.352 / 0.354 / 0.361 (o200k). E-R2-1 and E-R2-7 are therefore not tests.
  E-R2-1  Clean S2 with one guard digit, strict citation, family check: 0 of 720 flagged; the suite's
          verifier accepts 720 of 720.
  E-R2-2  The same tasks in S1 under strict citation: at least 99 % of messages are flagged
          'language' (S1 writes task data as numbers).
  E-R2-3  Corruptions of S2 (strict, guard 1): claimed value, unit and entry name 100 % detected;
          a swapped object reference at least 97 % (R1: 510 of 523).
  E-R2-4  The pick replaced by another valid choice that is not co-optimal: the checker alone flags
          none; checker plus suite verifier reject at least 99 %.
  E-R2-5  Oracle gate: 13 of 13 clean entries admissible; every one of the 31 R1 glossary mutations
          is rejected at load or by the gate, and the gate alone rejects all 19 that pass the load.
  E-R2-6  Hostile inputs (the 16 of tests/test_mvl.py): no exception escapes; all rejected.
  E-R2-7  Tokens: median S2/T with one guard digit <= 0.36.
  Tolerance study, measurement only (nothing adopted). S1 without strict citation, so that inputs
  are numbers that can be moved; every written input moved by +2 % on 240 tasks; false alarms on
  all 720 clean messages. Variants:
    a  relative floor 2e-4, label bound to the declared value   (the current checker)
    b  no floor, declared binding
    c  no floor, label bound to the recomputed value            (proposal of a reviewer)
    d  no floor, declared binding, messages with one guard digit
  E-R2-8  b, c and d detect more input changes than a, by at least 8 points.
  E-R2-9  b has false alarms (R1 post-hoc: 9 of 240 without the floor).
  E-R2-10 c has false alarms too, at least as many as b: the messages compute later steps from the
          declared, rounded values (assumption A2), so binding labels to recomputed values breaks
          them. (The reviewer predicted about zero.)
  E-R2-11 d has false alarms, all in F6: the radius is an answer rounded to 4 decimals, so the
          equation BRUS(R) == PHOTON(lam) is exact only to about 1e-5 eV, beyond a guarded claim.
"""
import json
import os
import random
import re
import statistics as st
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "runs", "R1"))
sys.path.insert(0, os.path.join(ROOT, "tests"))

import tiktoken  # noqa: E402
from mvl import formats as Fm, glossary as G, codec, oracle, decision  # noqa: E402
from mvl.units import DimensionError, Q  # noqa: E402
import run_r1 as R1  # noqa: E402
from test_mvl import HOSTILE  # noqa: E402

ENC = tiktoken.get_encoding("o200k_base")
FAMS, LEVELS, SEEDS = ["F1", "F6", "F7", "F8"], range(1, 7), range(1_000_000, 1_000_030)
GUARD = 1


def corpus():
    out = []
    for fam in FAMS:
        for lv in LEVELS:
            for s in SEEDS:
                t = Fm.make_task(fam, s, lv)
                out.append({"fam": fam, "task": t, "refs": Fm.refs_for(t), "items": Fm.content(t, GUARD),
                            "items0": Fm.content(t)})
    return out


def check(m, text, strict=True):
    return codec.check_message(text, Fm.GLOSSARY, m["refs"], family=m["fam"], strict_refs=strict)


def sec_clean(ev):
    flagged = sum(bool(check(m, Fm.render(m["items"], "S2"))) for m in ev)
    suite = sum(decision.check_decision(m["task"], Fm.render(m["items"], "S2"))[0] for m in ev)
    s1 = [check(m, Fm.render(m["items"], "S1")) for m in ev]
    s1_flagged = sum(bool(x) for x in s1)
    s1_lang = sum(bool(x) and all(c == "language" for _, c, _ in x) for x in s1)
    return {"S2_flagged": flagged, "S2_suite_accepts": suite, "S1_strict_flagged": s1_flagged,
            "S1_strict_flagged_only_language": s1_lang, "messages": len(ev)}


def sec_corrupt(ev, rng):
    res = {}
    for kind in ("value", "unit", "input", "entry"):
        n = det = 0
        by = {}
        for m in ev:
            txt, info = R1.corrupt(Fm.render(m["items"], "S2"), kind, rng, m["refs"], m["fam"])
            if txt is None:
                continue
            n += 1
            hit = bool(check(m, txt))
            det += hit
            k = (info or {}).get("how", "all")
            b = by.setdefault(k, [0, 0])
            b[0] += 1
            b[1] += hit
        res[kind] = {"n": n, "detected": det, "by_variant": by}
    return res


def _alt_pick(m, rng):
    """Another valid pick that the suite does not accept as optimal, or None."""
    t, pub = m["task"], m["task"]["public"]
    text = Fm.render(m["items"], "S2")
    line = next((l for l in text.splitlines() if l.startswith("pick:")), None)
    if line is None:
        return None
    ids = line[5:].split()
    cands = []
    if m["fam"] == "F7":
        cands = [[o["id"]] for o in pub["options"] if o["id"] != ids[0]]
    elif m["fam"] == "F1":
        sysids = [s["id"] for s in pub["systems"]]
        opts = [i for i in ids if i not in sysids]
        other_sys = [s for s in sysids if s not in ids]
        cands = [opts + other_sys]
        for o in pub["options"]:
            alt = sorted(set(opts) ^ {o["id"]})
            cands.append(alt + [i for i in ids if i in sysids])
    elif m["fam"] == "F8":
        for j in range(len(ids)):
            for ch in ("none", "r1", "r2", "r3"):
                if ch != ids[j]:
                    cands.append(ids[:j] + [ch] + ids[j + 1:])
    rng.shuffle(cands)
    for c in cands:
        alt = text.replace(line, "pick: " + " ".join(c))
        if not decision.check_decision(t, alt)[0]:
            return alt
    return None


def sec_decision(ev, rng):
    n = checker = both = 0
    for m in ev:
        alt = _alt_pick(m, rng)
        if alt is None:
            continue
        n += 1
        c = bool(check(m, alt))
        checker += c
        both += c or not decision.check_decision(m["task"], alt)[0]
    return {"n": n, "checker_alone": checker, "checker_plus_suite": both}


def sec_oracle():
    clean = oracle.validate_all(Fm.GLOSSARY)
    rows = []
    for name, e in G.ENTRIES.items():
        if name in ("ARRH", "LOGIST"):
            continue
        for mut, formula in R1.glossary_mutations(e["formula"]):
            ents = dict(G.ENTRIES)
            ents[name] = dict(e, formula=formula)
            row = {"entry": name, "mutation": mut}
            try:
                g = codec.Glossary(ents)
            except Exception as ex:  # noqa: BLE001
                row["rejected"] = "at load (%s)" % type(ex).__name__
                rows.append(row)
                continue
            fails = oracle.validate(g, name)
            row["rejected"] = "by the gate" if fails else "ADMITTED"
            row["gate_reason"] = fails[:1]
            rows.append(row)
    return {"clean_admissible": sum(not v for v in clean.values()), "clean_entries": len(clean),
            "clean_failures": {k: v for k, v in clean.items() if v},
            "mutations": len(rows), "at_load": sum(r["rejected"].startswith("at load") for r in rows),
            "by_gate": sum(r["rejected"] == "by the gate" for r in rows),
            "admitted": sum(r["rejected"] == "ADMITTED" for r in rows), "rows": rows}


def sec_hostile():
    crashes = rejected = 0
    for h in HOSTILE:
        try:
            out = codec.check_message(h, Fm.GLOSSARY, {"t1": {"lam": Q.of(500.0, "nm")}})
            rejected += bool(out)
        except Exception:  # noqa: BLE001
            crashes += 1
    return {"inputs": len(HOSTILE), "crashes": crashes, "rejected": rejected}


def sec_tokens(ev):
    r1 = [len(ENC.encode(Fm.render(m["items0"], "S2"))) / len(ENC.encode(Fm.render(m["items0"], "T"))) for m in ev]
    r2 = [len(ENC.encode(Fm.render(m["items"], "S2"))) / len(ENC.encode(Fm.render(m["items0"], "T"))) for m in ev]
    return {"S2_over_T_median_guard0": round(st.median(r1), 3), "S2_over_T_median_guard1": round(st.median(r2), 3)}


# ------------------------------------------------------------------ tolerance study
def check_variant(text, refs, floor, binding):
    """check_message with the floor and the label binding of a variant (S1, no strict, no family)."""
    old = codec.REL_TOL
    codec.REL_TOL = floor
    try:
        if binding == "declared":
            return codec.check_message(text, Fm.GLOSSARY, refs)
        out, refs = [], dict(refs)
        for line in text.splitlines():
            s = line.strip()
            if not s or s[0] in '"!?' or s.startswith("pick:"):
                continue
            label, sep, rest = s.partition(": ")
            cat, detail = codec.check_statement(rest if sep else s, Fm.GLOSSARY, refs)
            if cat != "ok":
                out.append((s, cat, detail))
            if sep and " = " in rest:
                lhs = rest.split(" = ")[0]
                try:
                    v = codec.Interp(Fm.GLOSSARY, refs).ev(codec.ast.parse(codec._prep(lhs), mode="eval"))
                    if isinstance(v, Q):
                        refs[label] = v
                except Exception:  # noqa: BLE001
                    pass
        return out
    finally:
        codec.REL_TOL = old


def bump(s, f=1.02):
    d = len(s.split(".")[1]) if "." in s else 0
    return ("%.*f" % (d, float(s) * f)) if d else "%d" % round(float(s) * f)


def sec_tolerance(ev):
    variants = {"a": (2e-4, "declared", "items0"), "b": (0.0, "declared", "items0"),
                "c": (0.0, "recomputed", "items0"), "d": (0.0, "declared", "items")}
    out = {}
    sub = [m for m in ev if m["task"]["seed"] < 1_000_010]
    for k, (floor, binding, key) in variants.items():
        fa_by = {}
        for m in ev:
            if check_variant(Fm.render(m[key], "S1"), m["refs"], floor, binding):
                fa_by[m["fam"]] = fa_by.get(m["fam"], 0) + 1
        n = det = 0
        for m in sub:
            txt = Fm.render(m[key], "S1")
            lines = txt.split("\n")
            for i, l in enumerate(lines):
                if not re.match(r"[A-Za-z]\w*: ", l) or l.startswith("pick:"):
                    continue
                for mm in re.finditer(r"\b([a-zA-Z_]\w*)=(\d+(?:\.\d+)?)", l):
                    new = bump(mm.group(2))
                    if new == mm.group(2):
                        continue
                    l2 = lines[:i] + [l[:mm.start(2)] + new + l[mm.end(2):]] + lines[i + 1:]
                    n += 1
                    det += bool(check_variant("\n".join(l2), m["refs"], floor, binding))
        out[k] = {"floor": floor, "binding": binding, "guard": 1 if key == "items" else 0,
                  "false_alarms_of_720": sum(fa_by.values()), "false_alarms_by_family": fa_by,
                  "input_changes": n, "detected": det, "rate": round(det / n, 4)}
    return out


def main():
    rng = random.Random("PRJ-002/R2")
    ev = corpus()
    res = {"clean": sec_clean(ev), "corruption": sec_corrupt(ev, rng), "decision": sec_decision(ev, rng),
           "oracle": sec_oracle(), "hostile": sec_hostile(), "tokens": sec_tokens(ev), "tolerance": sec_tolerance(ev)}
    c, k, d, o, h, t, tol = (res[x] for x in ("clean", "corruption", "decision", "oracle", "hostile", "tokens", "tolerance"))
    ref = k["input"]["by_variant"].get("reference", [0, 0])
    exp = {
        "E-R2-1": c["S2_flagged"] == 0 and c["S2_suite_accepts"] == 720,
        "E-R2-2": c["S1_strict_flagged_only_language"] >= 0.99 * c["messages"],
        "E-R2-3": all(k[x]["detected"] == k[x]["n"] for x in ("value", "unit", "entry"))
                  and ref[0] > 0 and ref[1] >= 0.97 * ref[0],
        "E-R2-4": d["checker_alone"] == 0 and d["checker_plus_suite"] >= 0.99 * d["n"],
        "E-R2-5": o["clean_admissible"] == o["clean_entries"] and o["admitted"] == 0
                  and o["by_gate"] == o["mutations"] - o["at_load"],
        "E-R2-6": h["crashes"] == 0 and h["rejected"] == h["inputs"],
        "E-R2-7": t["S2_over_T_median_guard1"] <= 0.36,
        "E-R2-8": all(tol[x]["rate"] >= tol["a"]["rate"] + 0.08 for x in "bcd"),
        "E-R2-9": tol["b"]["false_alarms_of_720"] > 0,
        "E-R2-10": tol["c"]["false_alarms_of_720"] >= tol["b"]["false_alarms_of_720"] > 0,
        "E-R2-11": tol["d"]["false_alarms_of_720"] > 0 and set(tol["d"]["false_alarms_by_family"]) == {"F6"},
    }
    res["expectations_met"] = exp
    with open(os.path.join(HERE, "result.json"), "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, default=str)
    for kk, v in exp.items():
        print(kk, "met" if v else "NOT MET")


if __name__ == "__main__":
    main()
