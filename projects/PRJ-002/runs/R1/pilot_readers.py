"""PRJ-002, R1 pilot: can language-model readers use the formats? An observation, not evidence.

Twelve messages (three per family, level 2, seeds 2,000,000 to 2,000,002), each built from a real
PRJ-001 task. In six of them, chosen at random, one reported value is wrong by +8 % (the same value
in every format). One reader per format (T, F, S2) receives the task data and the messages, and
for each message answers two questions without running code:
  q1  a value read from the message (a number)
  q2  'consistent', or the label of the first line whose value does not follow from its inputs
The key is written outside the project, so that a reader exploring the repository cannot find it.

    python -B runs/R1/pilot_readers.py build <key_dir>
    python -B runs/R1/pilot_readers.py score <key_dir> <answers_T.json> <answers_F.json> <answers_S2.json>

EXPECTATIONS, written before any reader was run
  E-P1  q1 accuracy is at least 10 of 12 in every format.
  E-P2  q2: readers of T detect at most 4 of the 6 errors; the code checker detects 6 of 6 in S2.
  E-P3  The S2 packet, glossary included, has fewer tokens than the T packet.
"""
import copy
import json
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)

import tiktoken  # noqa: E402
from mvl import formats as Fm, codec  # noqa: E402

ENC = tiktoken.get_encoding("o200k_base")
SEEDS = range(2_000_000, 2_000_003)
FAMS = ["F1", "F6", "F7", "F8"]
FORMATS = ["T", "F", "S2"]

Q1 = {
    "F1": ("E", "What annual emissions does the message report, in kg CO2 per year?"),
    "F6": ("t1", "What radius does the message report for target t1, in nm?"),
    "F7": ("pick", "What payback time does the message report for the recommended deployment, in years?"),
    "F8": ("U", "What utility does the message report?"),
}


def q1_value(fam, items):
    if fam == "F6":
        return next(a["v"] for i in items if i.get("label") in ("t1", "E_t1") for a in i["args"] if a["p"] == "R")
    if fam == "F1":
        return next(i["out"] for i in items if i.get("label") == "E")
    if fam == "F8":
        return next(i["out"] for i in items if i.get("kind") == "util")
    pick = next(i["ids"][0] for i in items if i.get("kind") == "pick")
    return next(i["out"] for i in items if i.get("label") == "T_" + pick)


def build(key_dir):
    rng = random.Random("PRJ-002/R1/pilot")
    msgs = []
    for fam in FAMS:
        for s in SEEDS:
            t = Fm.make_task(fam, s, 2)
            msgs.append({"fam": fam, "task": t, "items": Fm.content(t)})
    rng.shuffle(msgs)
    corrupt_idx = set(rng.sample(range(len(msgs)), 6))
    key = []
    for n, m in enumerate(msgs):
        entry = {"id": "M%02d" % (n + 1), "family": m["fam"], "corrupted": None}
        if n in corrupt_idx:
            facts = [i for i in m["items"] if i["kind"] in ("fact", "util")]
            f = rng.choice(facts)
            old = f["out"]
            f["out"] = round(old * 1.08, f.get("d", 2))
            entry["corrupted"] = {"label": f["label"], "from": old, "to": f["out"]}
        entry["q1_answer"] = q1_value(m["fam"], m["items"])
        entry["code_check_S2"] = [x[0].split(":")[0] for x in
                                  codec.check_message(Fm.render(m["items"], "S2"), Fm.GLOSSARY, Fm.refs_for(m["task"]))]
        key.append(entry)
        m["id"] = entry["id"]
    os.makedirs(key_dir, exist_ok=True)
    with open(os.path.join(key_dir, "pilot_key.json"), "w", encoding="utf-8") as fh:
        json.dump(key, fh, indent=1)
    sizes = {}
    for fmt in FORMATS:
        parts = ["# Reader packet, format %s" % fmt, "",
                 "You are a reviewer in a laboratory of language models. Below are 12 messages written by other "
                 "members after solving tasks. Each comes with the public data of its task. For each message answer:",
                 "- q1: the question asked under the message (a number);",
                 "- q2: 'consistent' if every reported value follows from its inputs and formulas, otherwise the "
                 "label of the first line (for example t2, Q, E, e_D1, n_D1, T_D1, G_D1, P_s1, C_s1, U) whose "
                 "value does not follow. At most one line per message is wrong.",
                 "Do the checks by reading and by mental arithmetic only: do not run code or use any tool other "
                 "than reading this file.", ""]
        if fmt == "S2":
            parts += ["## Glossary of the message language", "", "```", Fm.glossary_for("S2"), "```", ""]
        for m in msgs:
            pub = m["task"]["public"]
            parts += ["## Message %s (family %s)" % (m["id"], m["fam"]), "", "Task data:", "```json",
                      json.dumps(pub, separators=(",", ":")), "```", "Message:", "```",
                      Fm.render(m["items"], fmt), "```", "q1: " + Q1[m["fam"]][1], ""]
        parts += ["## Answer format", "Reply with JSON only: "
                  '[{"id": "M01", "q1": number, "q2": "consistent" or label}, ...]']
        text = "\n".join(parts)
        path = os.path.join(HERE, "pilot", "packet_%s.md" % fmt)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        sizes[fmt] = len(ENC.encode(text))
    with open(os.path.join(HERE, "pilot", "packet_tokens_o200k.json"), "w") as fh:
        json.dump(sizes, fh, indent=1)
    print(json.dumps(sizes))


def score(key_dir, files):
    key = {k["id"]: k for k in json.load(open(os.path.join(key_dir, "pilot_key.json")))}
    out = {}
    for fmt, path in zip(FORMATS, files):
        ans = {a["id"]: a for a in json.load(open(path, encoding="utf-8"))}
        q1 = q2_tp = q2_fp = q2_label = 0
        rows = []
        for i, k in key.items():
            a = ans.get(i, {})
            try:
                ok1 = abs(float(a.get("q1")) - k["q1_answer"]) <= 1e-6 + 1e-4 * abs(k["q1_answer"])
            except (TypeError, ValueError):
                ok1 = False
            said = str(a.get("q2", "")).strip()
            flagged = said.lower() != "consistent"
            if k["corrupted"]:
                q2_tp += flagged
                q2_label += flagged and said == k["corrupted"]["label"]
            else:
                q2_fp += flagged
            q1 += ok1
            rows.append({"id": i, "q1_ok": ok1, "q2": said, "truth": k["corrupted"]["label"] if k["corrupted"] else "consistent"})
        out[fmt] = {"q1_correct": q1, "errors_flagged": q2_tp, "errors_flagged_right_line": q2_label,
                    "false_alarms": q2_fp, "rows": rows}
    code = sum(1 for k in key.values() if k["corrupted"] and k["code_check_S2"])
    code_fp = sum(1 for k in key.values() if not k["corrupted"] and k["code_check_S2"])
    code_line = sum(1 for k in key.values() if k["corrupted"] and k["code_check_S2"][:1] == [k["corrupted"]["label"]])
    out["code_checker_S2"] = {"errors_flagged": code, "errors_flagged_right_line": code_line, "false_alarms": code_fp}
    sizes = json.load(open(os.path.join(HERE, "pilot", "packet_tokens_o200k.json")))
    out["packet_tokens_o200k"] = sizes
    out["expectations_met"] = {
        "E-P1": all(out[f]["q1_correct"] >= 10 for f in FORMATS),
        "E-P2": out["T"]["errors_flagged_right_line"] <= 4 and code == 6,
        "E-P3": sizes["S2"] < sizes["T"],
    }
    with open(os.path.join(HERE, "pilot", "pilot_result.json"), "w", encoding="utf-8") as fh:
        json.dump(out, fh, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k in FORMATS or k != "rows"}, indent=1, default=str)[:3000])


if __name__ == "__main__":
    if sys.argv[1] == "build":
        build(sys.argv[2])
    else:
        score(sys.argv[2], sys.argv[3:6])
