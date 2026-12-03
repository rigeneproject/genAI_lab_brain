"""Shared helpers of the verifier side of the PRJ-001 suite.

Nothing in skills/ may import this package: the suite and its reference solvers stay on
the verifier side (K2). Standard library only; Python 3.10 or later.
"""
import hashlib
import json
import math
import random

# Assumed human time of a level-1 task, in minutes. Each level doubles it. This is a
# declared assumption, not a measurement: no human reference exists yet for any task.
HUMAN_MINUTES_L1 = 5


def human_minutes(level):
    return HUMAN_MINUTES_L1 * 2 ** (level - 1)


def rng(family, seed, level):
    # A string seed is hashed with SHA-512 by random.Random, so the stream does not
    # depend on PYTHONHASHSEED or on the platform.
    return random.Random("PRJ-001:%s:%d:%d" % (family, seed, level))


def canon(obj):
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def sha256(obj):
    return hashlib.sha256(canon(obj).encode("utf-8")).hexdigest()


def close(a, b, tol):
    return isinstance(a, (int, float)) and not isinstance(a, bool) and math.isfinite(a) and abs(a - b) <= tol


def task(family, seed, level, statement, public, hidden):
    t = {"family": family, "seed": seed, "level": level,
         "human_minutes_assumed": human_minutes(level),
         "statement": statement, "public": public}
    t["task_id"] = "%s-L%d-%s" % (family, level, sha256(t)[:12])
    t["hidden"] = hidden
    return t


def member_view(t):
    """What a member may read: everything except the hidden part."""
    return {k: v for k, v in t.items() if k != "hidden"}
