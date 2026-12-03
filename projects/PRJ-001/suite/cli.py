"""Command line of the verifier side, for macro-phase 2 on the local machine.

  python -m suite.cli export --seeds 1000000-1000024 --levels 1-8 --tasks tasks.jsonl --key key.jsonl
      Writes the member view of each task to tasks.jsonl and the full task (with its hidden part)
      to key.jsonl. key.jsonl stays with the verifier and is never served to a seat (K2).
  python -m suite.cli verify --key key.jsonl --answers answers.jsonl --out verdicts.jsonl
      answers.jsonl: one JSON object per line, {"task_id": ..., "answer": ...}.

Seeds below 1,000,000 are the calibration range (worked examples, development). Held-out tasks
use seeds from 1,000,000 on, and each held-out task is used once.
"""
import argparse
import json
import sys

from suite import BY_ID, FAMILIES
from suite.common import member_view

HELD_OUT_FROM = 1_000_000


def rng_arg(s):
    a, _, b = s.partition("-")
    return range(int(a), int(b or a) + 1)


def main(argv=None):
    p = argparse.ArgumentParser(prog="suite.cli")
    sub = p.add_subparsers(dest="cmd", required=True)
    e = sub.add_parser("export")
    e.add_argument("--families", default=",".join(f.FAMILY for f in FAMILIES))
    e.add_argument("--levels", type=rng_arg, default=rng_arg("1-8"))
    e.add_argument("--seeds", type=rng_arg, required=True)
    e.add_argument("--tasks", required=True)
    e.add_argument("--key", required=True)
    v = sub.add_parser("verify")
    v.add_argument("--key", required=True)
    v.add_argument("--answers", required=True)
    v.add_argument("--out", required=True)
    a = p.parse_args(argv)
    if a.cmd == "export":
        n = 0
        with open(a.tasks, "w", encoding="utf-8") as ft, open(a.key, "w", encoding="utf-8") as fk:
            for fam in a.families.split(","):
                for L in a.levels:
                    for s in a.seeds:
                        t = BY_ID[fam].generate(s, L)
                        ft.write(json.dumps(member_view(t), sort_keys=True, ensure_ascii=False) + "\n")
                        fk.write(json.dumps(t, sort_keys=True, ensure_ascii=False) + "\n")
                        n += 1
        held = all(s >= HELD_OUT_FROM for s in a.seeds)
        print("%d tasks written (%s seeds)" % (n, "held-out" if held else "calibration"), file=sys.stderr)
    else:
        key = {}
        with open(a.key, encoding="utf-8") as fk:
            for line in fk:
                t = json.loads(line)
                key[t["task_id"]] = t
        seen, passed = set(), 0
        with open(a.answers, encoding="utf-8") as fa, open(a.out, "w", encoding="utf-8") as fo:
            for line in fa:
                rec = json.loads(line)
                tid = rec.get("task_id")
                if tid not in key or tid in seen:
                    ok, why = False, "unknown or repeated task"
                else:
                    seen.add(tid)
                    ok, why = BY_ID[key[tid]["family"]].verify(key[tid], rec.get("answer"))
                passed += ok
                fo.write(json.dumps({"task_id": tid, "passed": ok, "reason": why}) + "\n")
        print("%d of %d tasks passed; %d tasks without an answer" % (passed, len(key), len(key) - len(seen)), file=sys.stderr)


if __name__ == "__main__":
    main()
