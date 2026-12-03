"""Builder-side tooling: writes the worked examples, the skill manifest and the extraction record.

Lives in runs/ and not in skills/, because it reads the suite (verifier side) to produce the
worked examples; skills/ must never import suite. Worked examples use seed 0 at level 2, which
belongs to the reserved calibration range (seeds below 1,000,000): no held-out task is read.
"""
import ast
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, ROOT)
sys.path.insert(0, HERE)

from suite import FAMILIES  # noqa: E402
from suite.common import member_view  # noqa: E402
import run_r1  # noqa: E402

SUBMISSION = "PRJ-001"
DATE = "2026-12-03"


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def tokens(text):
    return max(1, round(len(text) / 4))  # rough: four characters per token


def examples():
    out = []
    for f in FAMILIES:
        t = f.generate(0, 2)
        view = member_view(t)
        ans = run_r1.skill_solve(f.FAMILY, view["public"])
        ok, why = f.verify(t, ans)
        rec = {"id": "EX-%s" % f.FAMILY, "kind": "example", "family": f.FAMILY, "title": f.TITLE,
               "task": view, "answer": ans, "verdict": {"passed": ok, "reason": why, "verifier": "suite " + f.FAMILY},
               "solved_with": "skill tools (runs/R1/run_r1.py: skill_solve)", "seed_range": "calibration"}
        path = os.path.join(ROOT, "skills", "examples", "EX-%s.json" % f.FAMILY)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(json.dumps(rec, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
        out.append((f, path, ok))
    return out


TOOLS = {
    "SK-T01": ("energy.py", "Energy and emissions accounting: heat demand from degree-days, continuous loads, boiler and heat-pump emissions",
               ["SP01-units", "SP02-emissions", "SP03-degree-days"], ["energy systems", "climate accounting"]),
    "SK-T02": ("optimize.py", "Exact discrete optimisation for small instances: subsets, assignments, min-cost flow, shortest path with a resource",
               ["SP04-subset-search", "SP05-flow-scheduling", "SP06-resource-shortest-path"], ["operations research", "robotics"]),
    "SK-T03": ("indicators.py", "Indicator aggregation with an explicit missing-data rule (Agenda 2030 style)",
               ["SP07-weighted-aggregation"], ["public statistics"]),
    "SK-T04": ("numeric.py", "Root finding with a monotonicity check; Brus model of quantum confinement",
               ["SP08-root-finding", "SP09-quantum-confinement"], ["numerical methods", "nanotechnology"]),
    "SK-T05": ("reliability.py", "Reliability and expected cost of agent steps with retries and checks; carbon payback",
               ["SP12-reliability-composition", "SP13-lifecycle-payback"], ["reliability engineering", "life-cycle assessment"]),
    "SK-T06": ("diagnosis.py", "Identifiability check and diagnosis among single causes; separating observables",
               ["SP10-identifiability", "SP11-standard-error"], ["instrumentation", "causal reasoning"]),
}
PROC_SOURCES = {
    "PR01": ("this submission", ["suite/"]), "PR02": ("this submission", ["suite/families/"]),
    "PR03": ("this submission; run M5 of GenAI_Lab; benchmark B5 of genAI_lab_brain", ["suite/families/f2_iot_diagnosis.py"]),
    "PR04": ("this submission", ["suite/families/"]), "PR05": ("runs M0 to M9 of GenAI_Lab", ["GenAI_Lab: artifacts/M0..M7, Organismic_AI_ILF/M9"]),
    "PR06": ("this submission, run R1 section E and its post-hoc check", ["runs/R1/result.json", "runs/R1/result_posthoc_adaptive.json"]),
    "PR07": ("pilots P0 and P1 of GenAI_Lab", ["GenAI_Lab: reports/REPORT-P0.md F1; reports/REPORT-P1.md C1, C21"]),
    "PR08": ("pilot P1 of GenAI_Lab", ["GenAI_Lab: reports/REPORT-P1.md F7"]),
    "PR09": ("pilot P1 of GenAI_Lab", ["GenAI_Lab: docs/engineering/04-security-and-budget.md item 7 (C10)"]),
    "PR10": ("this submission; reference sheet 17", ["runs/R1/run_r1.py section B"]),
}


def manifest(ex):
    skills = []
    tooldir = os.path.join(ROOT, "skills", "tools")
    for sid, (fn, desc, sps, disc) in TOOLS.items():
        p = os.path.join(tooldir, fn)
        tree = ast.parse(open(p, encoding="utf-8").read())
        shown = (ast.get_docstring(tree) or "") + "".join(
            "\n%s: %s" % (n.name, ast.get_docstring(n) or "") for n in tree.body if isinstance(n, (ast.FunctionDef, ast.ClassDef)))
        skills.append({"id": sid, "kind": "tool", "path": "skills/tools/" + fn, "hash": sha(p), "title": desc,
                       "scope": {"subproblems": sps, "disciplines": disc, "user": "seat; orchestrator; builder"},
                       "provenance": {"submission": SUBMISSION, "extracted_by": "building agent (cloud session)",
                                      "from": ["suite reference solvers, rewritten as generic functions"]},
                       "tests": ["skills/tests/test_tools.py (same author: first check only)",
                                 "runs/R1 section B: verifier passes solvers built from the tool"],
                       "conditions": {"python": ">=3.10", "dependencies": "standard library"},
                       "falsifier": "a seat with the tool solves no more tasks of its sub-problems than without it, at equal budget",
                       "uses": 0, "trust": None, "credit": None, "upkeep_tokens": tokens(shown),
                       "status": "candidate (awaiting tests by a tester that did not write it)"})
    pdir = os.path.join(ROOT, "skills", "procedures")
    for fn in sorted(os.listdir(pdir)):
        p = os.path.join(pdir, fn)
        text = open(p, encoding="utf-8").read()
        pid = fn[:4]
        src, recs = PROC_SOURCES[pid]
        skills.append({"id": "SK-" + pid, "kind": "procedure", "path": "skills/procedures/" + fn, "hash": sha(p),
                       "title": text.splitlines()[0].lstrip("# "),
                       "scope": {"user": [l for l in text.splitlines() if l.startswith("- **User:**")][0][12:]},
                       "provenance": {"submission": SUBMISSION, "extracted_by": "building agent (cloud session)",
                                      "from": [src], "records": recs},
                       "tests": [], "conditions": {}, "uses": 0, "trust": None, "credit": None,
                       "falsifier": "a trial against the text in force shows no gain at equal budget",
                       "upkeep_tokens": tokens(text), "status": "candidate (enters only after a trial)"})
    for f, p, ok in ex:
        text = open(p, encoding="utf-8").read()
        skills.append({"id": "SK-EX-%s" % f.FAMILY, "kind": "example", "path": os.path.relpath(p, ROOT), "hash": sha(p),
                       "title": "Worked example: " + f.TITLE,
                       "scope": {"subproblems": f.SUBPROBLEMS, "disciplines": f.COMPETENCES, "user": "seat"},
                       "provenance": {"submission": SUBMISSION, "extracted_by": "building agent (cloud session)",
                                      "from": ["suite %s, seed 0, level 2 (calibration range)" % f.FAMILY]},
                       "tests": ["verified by the suite verifier: %s" % ok], "conditions": {},
                       "uses": 0, "trust": None, "credit": None,
                       "falsifier": "retrieving it for tasks of its family does not raise success at equal budget",
                       "upkeep_tokens": tokens(text), "status": "candidate (verified record)"})
    m = {"schema": "PRJ-001 skill manifest v0.1 (fields of reference sheet 17)", "date": DATE,
         "rule": "No skill imports suite/ or reads hidden data. The set in force is frozen for the length of an experiment.",
         "skills": skills}
    with open(os.path.join(ROOT, "skills", "manifest.json"), "w", encoding="utf-8") as fh:
        fh.write(json.dumps(m, indent=1, ensure_ascii=False) + "\n")
    return skills


def extraction(skills):
    rec = {"id": "EXTRACTION-001", "type": "retrospective", "submission": SUBMISSION, "date": DATE,
           "macro_phase": "1 (mathematical and simulated, cloud workspace)",
           "candidates": [{"id": s["id"], "kind": s["kind"], "hash": s["hash"], "from": s["provenance"]["from"],
                           "falsifier": s["falsifier"]} for s in skills],
           "none_found_for": ["the routing table: nothing in this submission gives it something to decide"],
           "defects_found_during_extraction": [
               "SK-T02 best_subset sorted its subset and failed on non-comparable items (dicts); found by run R1 section B "
               "on its first execution (F1: 4 of 200 tasks passed); corrected and covered by a test."],
           "proposals_of_change": [
               "Measurement schedule of the laboratory-scale singularity test: adaptive, at least 8 measurements per "
               "estimated doubling (run R1 post-hoc check). Kind: protocol. Needs the founder.",
               "Keep the suite open: add task families and levels between epochs, because a closed suite saturates "
               "below the 4 doublings that the test needs (run R1 section F). Kind: envelope (task space). Needs the founder."]}
    with open(os.path.join(ROOT, "extraction", "EXTRACTION-001.json"), "w", encoding="utf-8") as fh:
        fh.write(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    ex = examples()
    sk = manifest(ex)
    extraction(sk)
    print(len(sk), "skills;", sum(ok for _, _, ok in ex), "of", len(ex), "examples verified;",
          "upkeep tokens total", sum(s["upkeep_tokens"] for s in sk))
