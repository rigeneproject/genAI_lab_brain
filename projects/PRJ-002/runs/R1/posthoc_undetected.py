"""PRJ-002, R1, post-hoc (written after the outcomes of run_r1.py were seen): why are some changed
inputs and claimed values not detected?

Exhaustive and deterministic. For every S1 message of the evaluation split, every written input
(arg=number) and every claimed value is changed by +2 %, and the checker is run. For each change we
record whether it was detected and how much the change moves the output of its line, relative to
the tolerance of the claim (the rounding of the reported value, or 2e-4 relative).
No expectation is tested here: this is a description of the misses.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))

from mvl import formats as Fm, codec  # noqa: E402

FAMS, LEVELS, SEEDS = ["F1", "F6", "F7", "F8"], range(1, 7), range(1_000_000, 1_000_030)


def bump(s, f=1.02):
    d = len(s.split(".")[1]) if "." in s else 0
    return ("%.*f" % (d, float(s) * f)) if d else "%d" % round(float(s) * f)


def main():
    out = {"input": {}, "value": {}}
    for fam in FAMS:
        stats = {"input": {"changed": 0, "detected": 0, "missed_by_param": {}},
                 "value": {"changed": 0, "detected": 0, "missed": []}}
        for lv in LEVELS:
            for s in SEEDS:
                t = Fm.make_task(fam, s, lv)
                txt, refs = Fm.render(Fm.content(t), "S1"), Fm.refs_for(t)
                lines = txt.split("\n")
                for i, l in enumerate(lines):
                    if not re.match(r"[A-Za-z]\w*: ", l) or l.startswith("pick:"):
                        continue
                    for m in re.finditer(r"\b([a-zA-Z_]\w*)=(\d+(?:\.\d+)?)", l):
                        new = bump(m.group(2))
                        if new == m.group(2):
                            continue
                        lines2 = lines[:i] + [l[:m.start(2)] + new + l[m.end(2):]] + lines[i + 1:]
                        hit = bool(codec.check_message("\n".join(lines2), Fm.GLOSSARY, refs))
                        st = stats["input"]
                        st["changed"] += 1
                        st["detected"] += hit
                        if not hit:
                            k = "%s in %s" % (m.group(1), l.split("(")[0].split(": ")[1])
                            st["missed_by_param"][k] = st["missed_by_param"].get(k, 0) + 1
                    m = re.search(r" = (\d+(?:\.\d+)?)", l)
                    if m:
                        new = bump(m.group(1))
                        if new != m.group(1):
                            lines2 = lines[:i] + [l[:m.start(1)] + new + l[m.end(1):]] + lines[i + 1:]
                            hit = bool(codec.check_message("\n".join(lines2), Fm.GLOSSARY, refs))
                            st = stats["value"]
                            st["changed"] += 1
                            st["detected"] += hit
                            if not hit and len(st["missed"]) < 5:
                                st["missed"].append({"line": l[:160], "from": m.group(1), "to": new})
        out["input"][fam] = stats["input"]
        out["value"][fam] = stats["value"]
    with open(os.path.join(HERE, "result_posthoc_undetected.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
