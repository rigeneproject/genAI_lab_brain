"""PRJ-002, run R1: does a mathematical-vector language with stenographic briefs save tokens, and
can it be checked? Macro-phase 1 (mathematical and simulated), in the building agent's workspace.

No member of the laboratory is called here and nothing is admitted. The LLM reader pilot is a
separate script (pilot_readers.py). Fixed seeds. Run from projects/PRJ-002:
    python -B runs/R1/run_r1.py

Corpus: the messages a seat would write after solving PRJ-001 tasks of families F1, F6, F7, F8,
levels 1 to 6. Admission split: seeds 0-29 (720 messages). Evaluation split: seeds 1,000,000 to
1,000,029 (720 messages), never used to choose anything.
Token counts: tiktoken cl100k_base and o200k_base, as proxies. The tokenizer of Claude is not
available offline; ratios, not absolute counts, are the quantities of interest.

Sections
  A  Tokens per message in six formats: T prose, F maths, S1 briefs, S2 briefs + references,
     C vowel-dropping shorthand, M Morse.
  B  Cost per message with the glossary counted: 1 sender + 6 readers, output tokens weighted 5,
     input 1; prompt caching: write 1.25, read 0.1. Full glossary and per-family glossary.
  C  Admission of briefs by the MDL criterion of lab_specification_v0.3 sec. 4.2, sessions of 8
     messages, base language T; then evaluated on held-out sessions against no glossary, all
     candidates, and 20 random sets of the same size.
  D  Error detection: five kinds of corruption injected into S1 and S2 messages and into the
     glossary; what the deterministic checker catches.

EXPECTATIONS, written before the first execution of this script.
Disclosure: a smoke test of one task per family (seed 7, level 2, o200k) was seen before these
lines were written. It showed per-message ratios to T of about F 0.69-0.80, S1 0.34-0.65,
S2 0.21-0.36, C 1.38-1.48. Expectations E-A1 to E-A4 are therefore weak tests; B, C and D were
not seen.
  E-A1  C/T median >= 1.2 under both tokenizers (shorthand of characters costs tokens).
  E-A2  M/T median >= 3.
  E-A3  F/T median in [0.6, 0.9].
  E-A4  S1/T median <= 0.65 and S2/T median <= 0.45, message alone, both tokenizers.
  E-B1  Without caching, with the full glossary read on every call, S2 costs more than T per
        message, on average over the evaluation split.
  E-B2  With caching, S2 costs less than T from 2 messages per session on, and at 20 messages
        per session the saving is at least 40 %.
  E-B3  Without caching but with a per-family glossary (only the entries a family uses), S2
        costs less than T on average.
  E-C1  All 8 word briefs are rejected.
  E-C2  ARRH (chemistry) and LOGIST (biology), which no task uses, are rejected.
  E-C3  Every used formula entry is admitted, and so are A1, A2 and Z1; at least 2 of the 4
        family claim sentences (C1, C6, C7, C8) are admitted.
  E-C4  On held-out sessions: admitted set < all candidates < no glossary in total tokens, and
        the admitted set is below the median of 20 random sets of the same size.
  E-D1  Clean messages: no line fails (false positives 0 of 1,440).
  E-D2  A claimed value changed by 2 % or more is detected in >= 99 % of the cases.
  E-D3  A unit replaced by one of another dimension is detected in 100 %, >= 95 % as 'dimension'.
  E-D4  A changed input is detected in >= 99 % (S1, literal changed by >= 2 %) and >= 90 %
        (S2, a reference replaced by another object of the same kind).
  E-D5  An entry name replaced by another is detected in 100 %.
  E-D6  Glossary formula corruptions: >= 50 % caught at load by the dimension check, >= 95 %
        caught at load or by the messages that use the entry.
"""
import json
import os
import random
import re
import statistics as st
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)

import tiktoken  # noqa: E402
from mvl import formats as Fm, glossary as G, codec  # noqa: E402
from mvl.units import DimensionError  # noqa: E402

ENC = {n: tiktoken.get_encoding(n) for n in ("cl100k_base", "o200k_base")}
FAMS = ["F1", "F6", "F7", "F8"]
LEVELS = range(1, 7)
ADMIT_SEEDS = range(0, 30)
EVAL_SEEDS = range(1_000_000, 1_000_030)
FORMATS = ["T", "F", "S1", "S2", "C", "M"]
READERS, W_OUT, W_IN, C_WRITE, C_READ = 6, 5.0, 1.0, 1.25, 0.1
SESSION = 8
USED_ENTRIES = {"F1": ["HEAT", "BOILER", "HP"], "F6": ["BRUS", "PHOTON"], "F7": ["EMB", "NET", "PAY", "LIFE"],
                "F8": ["PS", "CR"]}


def ntok(text, enc="o200k_base"):
    return len(ENC[enc].encode(text)) if text else 0


def corpus(seeds):
    out = []
    for fam in FAMS:
        for lv in LEVELS:
            for s in seeds:
                t = Fm.make_task(fam, s, lv)
                out.append({"fam": fam, "level": lv, "seed": s, "task": t, "items": Fm.content(t),
                            "refs": Fm.refs_for(t)})
    return out


def med(xs):
    return round(st.median(xs), 3)


# ------------------------------------------------------------------ A
def section_a(ev):
    res = {}
    for enc in ENC:
        per = {f: [] for f in FORMATS}
        byfam = {fam: {f: [] for f in FORMATS} for fam in FAMS}
        tot = {f: 0 for f in FORMATS}
        for m in ev:
            t = ntok(m["text"]["T"], enc)
            for f in FORMATS:
                n = ntok(m["text"][f], enc)
                m.setdefault("tok", {}).setdefault(enc, {})[f] = n
                per[f].append(n / t)
                byfam[m["fam"]][f].append(n / t)
                tot[f] += n
        res[enc] = {"median_ratio_to_T": {f: med(per[f]) for f in FORMATS},
                    "aggregate_ratio_to_T": {f: round(tot[f] / tot["T"], 3) for f in FORMATS},
                    "median_tokens": {f: med([m["tok"][enc][f] for m in ev]) for f in FORMATS},
                    "median_ratio_by_family": {fam: {f: med(byfam[fam][f]) for f in FORMATS} for fam in FAMS}}
    a = res
    exp = {
        "E-A1": all(a[e]["median_ratio_to_T"]["C"] >= 1.2 for e in ENC),
        "E-A2": all(a[e]["median_ratio_to_T"]["M"] >= 3 for e in ENC),
        "E-A3": all(0.6 <= a[e]["median_ratio_to_T"]["F"] <= 0.9 for e in ENC),
        "E-A4": all(a[e]["median_ratio_to_T"]["S1"] <= 0.65 and a[e]["median_ratio_to_T"]["S2"] <= 0.45 for e in ENC),
    }
    return res, exp


# ------------------------------------------------------------------ B
def section_b(ev, rng):
    enc = "o200k_base"
    g_full = {f: ntok(Fm.glossary_for(f), enc) for f in ("S1", "S2")}
    g_fam = {(f, fam): ntok(Fm.glossary_for(f, used_entries=USED_ENTRIES[fam]), enc)
             for f in ("S1", "S2") for fam in FAMS}

    def msg_cost(n):
        return W_OUT * n + READERS * W_IN * n

    def session_cost(msgs, f, gl, cached):
        c = sum(msg_cost(m["tok"][enc][f]) for m in msgs)
        if f in ("S1", "S2"):
            gs = [gl(m) for m in msgs]
            calls = READERS + 1
            if cached:
                c += calls * (C_WRITE * gs[0] + sum(C_READ * g for g in gs[1:]))
            else:
                c += calls * sum(gs)
        return c

    out = {"glossary_tokens_full": g_full,
           "glossary_tokens_per_family": {"%s/%s" % k: v for k, v in g_fam.items()}}
    rows = {}
    for m_per in (1, 2, 5, 20):
        for f in ("F", "S1", "S2"):
            for gl_name, gl in (("full", lambda m, f=f: g_full[f]), ("family", lambda m, f=f: g_fam[(f, m["fam"])])):
                for cached in (False, True):
                    ratios = []
                    for _ in range(400):
                        msgs = rng.sample(ev, m_per)
                        if gl_name == "family":  # a session of one family, so one family glossary
                            fam = msgs[0]["fam"]
                            pool = [x for x in ev if x["fam"] == fam]
                            msgs = rng.sample(pool, m_per)
                        ratios.append(session_cost(msgs, f, gl, cached) / session_cost(msgs, "T", gl, cached))
                    rows["m=%d %s glossary=%s cached=%s" % (m_per, f, gl_name, cached)] = round(st.mean(ratios), 3)
    out["mean_cost_ratio_to_T"] = rows
    exp = {
        "E-B1": rows["m=1 S2 glossary=full cached=False"] > 1 and rows["m=20 S2 glossary=full cached=False"] > 1,
        "E-B2": rows["m=2 S2 glossary=full cached=True"] < 1 and rows["m=20 S2 glossary=full cached=True"] <= 0.60,
        "E-B3": rows["m=1 S2 glossary=family cached=False"] < 1,
    }
    return out, exp


# ------------------------------------------------------------------ C
CANDIDATES = (sorted(G.ENTRIES) + sorted(G.PHRASES) + sorted(G.WORDS) + ["EXPR", "REF"])


def sessions(msgs, rng):
    idx = list(range(len(msgs)))
    rng.shuffle(idx)
    return [[msgs[i] for i in idx[k:k + SESSION]] for k in range(0, len(idx) - SESSION + 1, SESSION)]


def J(sess, briefs, enc="o200k_base", cache=None):
    """Two-part length: glossary once per session plus every message of the session."""
    key = frozenset(briefs)
    gl = ntok(Fm.glossary_for(briefs=set(briefs)), enc)
    total = 0
    for s in sess:
        total += gl
        for m in s:
            ck = (id(m), key, enc)
            if cache is not None and ck in cache:
                n = cache[ck]
            else:
                n = ntok(Fm.render(m["items"], briefs=set(briefs)), enc)
                if cache is not None:
                    cache[ck] = n
            total += n
    return total


def section_c(adm, ev, rng):
    sa, se = sessions(adm, rng), sessions(ev, rng)
    cache = {}
    admitted, cur = [], J(sa, [], cache=cache)
    trace = [{"step": 0, "J": cur}]
    while True:
        best = None
        for c in CANDIDATES:
            if c in admitted:
                continue
            j = J(sa, admitted + [c], cache=cache)
            if j < cur and (best is None or j < best[1]):
                best = (c, j)
        if best is None:
            break
        admitted.append(best[0])
        cur = best[1]
        trace.append({"step": len(admitted), "added": best[0], "J": cur})
    # single-candidate test against the final set: does removing each admitted brief raise J?
    marginal = {c: J(sa, [x for x in admitted if x != c], cache=cache) - cur for c in admitted}
    rejected = [c for c in CANDIDATES if c not in admitted]
    rand = []
    for _ in range(20):
        rand.append(J(se, rng.sample(CANDIDATES, len(admitted))))
    ev_res = {"none": J(se, []), "all": J(se, CANDIDATES), "admitted": J(se, admitted),
              "random_same_size_median": st.median(rand), "random_same_size_min": min(rand),
              "admitted_cl100k": J(se, admitted, "cl100k_base"), "none_cl100k": J(se, [], "cl100k_base"),
              "all_cl100k": J(se, CANDIDATES, "cl100k_base")}
    used = [e for e in G.ENTRIES if e not in ("ARRH", "LOGIST")]
    exp = {
        "E-C1": all(w not in admitted for w in G.WORDS),
        "E-C2": "ARRH" not in admitted and "LOGIST" not in admitted,
        "E-C3": all(e in admitted for e in used) and all(p in admitted for p in ("A1", "A2", "Z1"))
                and sum(p in admitted for p in ("C1", "C6", "C7", "C8")) >= 2,
        "E-C4": ev_res["admitted"] < ev_res["all"] < ev_res["none"]
                and ev_res["admitted"] < ev_res["random_same_size_median"],
    }
    return {"admitted": admitted, "rejected": rejected, "trace": trace,
            "marginal_tokens_if_removed": marginal, "evaluation_sessions": len(se),
            "evaluation_total_tokens_o200k": ev_res}, exp


# ------------------------------------------------------------------ D
OTHER_UNIT = {"eV": "nm", "nm": "eV", "kWh/yr": "kgCO2/yr", "kgCO2/yr": "kWh/yr", "kgCO2": "kWh",
              "yr": "kgCO2", "EUR": "W", "cu": "W", "W/K": "W", "K*day/yr": "kWh/yr", "kgCO2/kWh": "kgCO2",
              "W": "EUR"}
LITRE = re.compile(r"(\d+(?:\.\d+)?)\[([^\]]+)\]")


def scale_num(s, factor):
    d = len(s.split(".")[1]) if "." in s else 0
    return ("%.*f" % (d, float(s) * factor)) if d else "%d" % round(float(s) * factor)


def corrupt(text, kind, rng, refs, fam):
    lines = text.split("\n")
    stmt_idx = [i for i, l in enumerate(lines) if re.match(r"[A-Za-z]\w*: ", l) and not l.startswith("pick:")]
    rng.shuffle(stmt_idx)
    if kind == "value":
        for i in stmt_idx:
            l = lines[i]
            m = re.search(r" = (\d+(?:\.\d+)?)", l)
            if not m:
                continue
            for delta in rng.sample([0.02, -0.02, 0.05, -0.05, 0.10, -0.10], 6):
                new = scale_num(m.group(1), 1 + delta)
                if new != m.group(1):
                    lines[i] = l[:m.start(1)] + new + l[m.end(1):]
                    return "\n".join(lines), {"delta": delta}
        return None, None
    if kind == "unit":
        for i in stmt_idx:
            ms = [m for m in LITRE.finditer(lines[i]) if m.group(2) in OTHER_UNIT]
            if ms:
                m = rng.choice(ms)
                l = lines[i]
                lines[i] = l[:m.start(2)] + OTHER_UNIT[m.group(2)] + l[m.end(2):]
                return "\n".join(lines), {}
        return None, None
    if kind == "input":
        for i in stmt_idx:
            l = lines[i]
            objs = [m for m in re.finditer(r"@([A-Za-z]\w*)(?![\w.])", l)
                    if m.group(1) in refs and isinstance(refs[m.group(1)], dict) and m.group(1) != "task"]
            if objs:
                m = rng.choice(objs)
                same = [k for k in refs if isinstance(refs[k], dict) and k != m.group(1) and k != "task"
                        and set(refs[k]) == set(refs[m.group(1)])]
                if same:
                    lines[i] = l[:m.start(1)] + rng.choice(same) + l[m.end(1):]
                    return "\n".join(lines), {"how": "reference"}
            args = [m for m in re.finditer(r"\b[a-zA-Z_]\w*=(\d+(?:\.\d+)?)", l)]
            if args:
                m = rng.choice(args)
                for delta in rng.sample([0.02, -0.02, 0.05, -0.05, 0.10, -0.10], 6):
                    new = scale_num(m.group(1), 1 + delta)
                    if new != m.group(1):
                        lines[i] = l[:m.start(1)] + new + l[m.end(1):]
                        return "\n".join(lines), {"how": "literal", "delta": delta}
        return None, None
    if kind == "entry":
        names = [e for e in G.ENTRIES]
        for i in stmt_idx:
            l = lines[i]
            ms = [m for m in re.finditer(r"\b([A-Z]+)\(", l) if m.group(1) in G.ENTRIES]
            if ms:
                m = rng.choice(ms)
                other = rng.choice([n for n in names if n != m.group(1)])
                lines[i] = l[:m.start(1)] + other + l[m.end(1):]
                return "\n".join(lines), {"to": other}
        return None, None


def glossary_mutations(formula):
    out = []
    for name, (a, b) in {"first * to /": ("*", "/"), "first + to -": (" + ", " - "),
                         "first - to +": (" - ", " + "), "drop a square": ("**2", ""),
                         "first / to *": ("/", "*")}.items():
        if a in formula:
            out.append((name, formula.replace(a, b, 1)))
    nums = re.findall(r"(?<![\w.\[])(\d+\.\d+|\d{2,})(?![\w\]])", formula)
    if nums:
        n = nums[0]
        out.append(("constant changed", formula.replace(n, scale_num(n, 1.1) if "." in n else str(int(n) + 7), 1)))
    return out


def section_d(ev, rng):
    res = {"clean": {}, "corruptions": {}, "glossary": []}
    for f in ("S1", "S2"):
        fp = sum(1 for m in ev if codec.check_message(m["text"][f], Fm.GLOSSARY, m["refs"]))
        res["clean"][f] = {"messages": len(ev), "with_a_failure": fp}
        for kind in ("value", "unit", "input", "entry"):
            n = det = 0
            cats, skipped, by = {}, 0, {}
            for m in ev:
                txt, info = corrupt(m["text"][f], kind, rng, m["refs"], m["fam"])
                if txt is None:
                    skipped += 1
                    continue
                n += 1
                fails = codec.check_message(txt, Fm.GLOSSARY, m["refs"])
                hit = bool(fails)
                det += hit
                if hit:
                    c = fails[0][1]
                    cats[c] = cats.get(c, 0) + 1
                key = (info or {}).get("how") or (("delta=%+.2f" % info["delta"]) if info and "delta" in info else "all")
                b = by.setdefault(key, [0, 0])
                b[0] += 1
                b[1] += hit
            res["corruptions"]["%s/%s" % (f, kind)] = {
                "n": n, "detected": det, "rate": round(det / n, 4) if n else None,
                "first_failure_category": cats, "not_applicable": skipped,
                "by_variant": {k: {"n": v[0], "detected": v[1]} for k, v in sorted(by.items())}}
    # glossary corruptions
    for name, e in G.ENTRIES.items():
        if name in ("ARRH", "LOGIST"):
            continue
        users = [m for m in ev if any(it.get("entry") == name or (it.get("eq") or [None])[0] == name
                                      for it in m["items"])][:60]
        for mut, formula in glossary_mutations(e["formula"]):
            ents = dict(G.ENTRIES)
            ents[name] = dict(e, formula=formula)
            row = {"entry": name, "mutation": mut, "formula": formula}
            try:
                g = codec.Glossary(ents)
            except DimensionError:
                row["caught"] = "at load (dimension)"
                res["glossary"].append(row)
                continue
            except (codec.LangError, SyntaxError, ZeroDivisionError, ValueError) as ex:
                row["caught"] = "at load (%s)" % type(ex).__name__
                res["glossary"].append(row)
                continue
            hits = sum(1 for m in users if codec.check_message(m["text"]["S2"], g, m["refs"]))
            row["caught"] = "by messages" if hits else "not caught"
            row["messages_failing"] = "%d of %d" % (hits, len(users))
            res["glossary"].append(row)
    c = res["corruptions"]
    gl = res["glossary"]
    at_load = sum(r["caught"].startswith("at load") for r in gl)
    caught = sum(r["caught"] != "not caught" for r in gl)
    res["glossary_summary"] = {"mutations": len(gl), "caught_at_load": at_load, "caught_total": caught}
    s2_ref = c["S2/input"]["by_variant"].get("reference", {"n": 0, "detected": 0})
    s1_lit = c["S1/input"]
    exp = {
        "E-D1": all(v["with_a_failure"] == 0 for v in res["clean"].values()),
        "E-D2": all(c["%s/value" % f]["rate"] >= 0.99 for f in ("S1", "S2")),
        "E-D3": all(c["%s/unit" % f]["rate"] == 1.0 and
                    c["%s/unit" % f]["first_failure_category"].get("dimension", 0) >= 0.95 * c["%s/unit" % f]["n"]
                    for f in ("S1", "S2")),
        "E-D4": s1_lit["rate"] >= 0.99 and (s2_ref["n"] == 0 or s2_ref["detected"] / s2_ref["n"] >= 0.90),
        "E-D5": all(c["%s/entry" % f]["rate"] == 1.0 for f in ("S1", "S2")),
        "E-D6": at_load >= 0.5 * len(gl) and caught >= 0.95 * len(gl),
    }
    return res, exp


def main():
    t0 = time.time()
    rng = random.Random("PRJ-002/R1")
    adm, ev = corpus(ADMIT_SEEDS), corpus(EVAL_SEEDS)
    for m in adm + ev:
        m["text"] = {f: Fm.render(m["items"], f) for f in FORMATS}
    a, ea = section_a(ev)
    b, eb = section_b(ev, rng)
    c, ec = section_c(adm, ev, rng)
    d, ed = section_d(ev, rng)
    exp = {**ea, **eb, **ec, **ed}
    out = {"run": "PRJ-002/R1", "corpus": {"families": FAMS, "levels": list(LEVELS), "admission_messages": len(adm),
                                          "evaluation_messages": len(ev)},
           "expectations_met": exp, "A_tokens": a, "B_costs": b, "C_admission": c, "D_detection": d,
           "seconds": round(time.time() - t0, 1)}
    with open(os.path.join(HERE, "result.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False, default=str)
    for k, v in exp.items():
        print(k, "met" if v else "NOT MET")
    print("seconds", out["seconds"])


if __name__ == "__main__":
    main()
