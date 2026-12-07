"""Parser and checker of the language. Text is parsed into an AST and interpreted with a
whitelist; it is never passed to eval() and never executed as code (reference sheet 1, sheet 11).

A message is checked line by line. Every claim is recomputed from the glossary and from the task
data, with units carried as dimension vectors. A line fails with one of four categories:
  dimension  units do not agree (a swapped unit, a corrupted formula, a wrong parameter)
  mismatch   the recomputed value differs from the claimed one beyond the rounding of the claim
  language   the line does not parse, breaks a rule of the language, names an unknown entry or
             parameter, misses one, or exceeds a limit
  ok
The checker is fail-closed: any exception it did not foresee rejects the line as 'language'.
"""
import ast
import math
import re

from .units import Q, DimensionError, dimensionless_fn, parse_unit, fmt_dims
from . import glossary as G

NUM = r"\d+(?:\.\d+)?(?:[eE]-?\d+)?"
LIT = re.compile(r"(%s)\[([^\]]+)\]" % NUM)
REF = re.compile(r"@([A-Za-z_]\w*(?:\.[A-Za-z_]\w*)?)")
BARE = re.compile(r"(?<![\w.\]\"])(%s)(?![\w.\[\"])" % NUM)
REL_TOL = 2e-4

# Limits, set from the largest R1 message (159 characters, 113 AST nodes, 33 lines) with margin.
MAX_LINE_CHARS = 1000
MAX_NODES = 512
MAX_LINES = 500

# Which family a claim sentence belongs to (the checker knows the family of the task).
PHRASE_FAMILY = {"C1": "F1", "C6": "F6", "C7": "F7", "C8": "F8"}


class LangError(ValueError):
    pass


def apply_entry(glossary, name, args):
    """Evaluate a glossary entry on a dict of quantities (used to build messages and oracles)."""
    tree, params, _ = glossary.compiled[name]
    for p, d in params.items():
        if args[p].d != d:
            raise DimensionError("%s: parameter %s expects %s, got %s" % (name, p, fmt_dims(d), fmt_dims(args[p].d)))
    return Interp(glossary, {}, {p: args[p] for p in params}).ev(tree)


def _prep(expr):
    expr = LIT.sub(lambda m: '__q("%s","%s")' % (m.group(1), m.group(2)), expr)
    # a bare number keeps its written decimals too: 0.9000 is not 0.9
    expr = BARE.sub(lambda m: '__q("%s","1")' % m.group(1), expr)
    expr = REF.sub(lambda m: '__r("%s")' % m.group(1), expr)
    return expr


def _decimals(numstr):
    if "e" in numstr.lower():
        return None
    return len(numstr.split(".")[1]) if "." in numstr else 0


def _is_literal(node):
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        return _is_literal(node.operand)
    return isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "__q"


class Glossary:
    """Entries compiled and dimension-checked at load time."""

    def __init__(self, entries=None, constants=None):
        self.entries = entries if entries is not None else G.ENTRIES
        self.constants = {k: Q.of(v, u) for k, (v, u, _) in (constants or G.CONSTANTS).items()}
        self.compiled = {}
        for name, e in self.entries.items():
            tree = ast.parse(_prep(e["formula"]), mode="eval")
            params = {p: parse_unit(u)[1] for p, u, _, _ in e["params"]}
            self.compiled[name] = (tree, params, parse_unit(e["out"])[1])
            probe = {p: Q(0.37, d) for p, d in params.items()}
            out = Interp(self, {}, probe).ev(tree)
            if out.d != self.compiled[name][2]:
                raise DimensionError("entry %s: formula gives %s, declared %s" % (name, fmt_dims(out.d), e["out"]))


class Interp:
    def __init__(self, glossary, refs, env=None):
        self.g, self.refs, self.env = glossary, refs, env or {}
        self.data_fields = None  # set by the checker in strict mode

    def ev(self, n):
        if isinstance(n, ast.Expression):
            return self.ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            return Q(n.value)
        if isinstance(n, ast.Name):
            if n.id in self.env:
                return self.env[n.id]
            if n.id in self.g.constants:
                return self.g.constants[n.id]
            if n.id == "pi":
                return Q(math.pi)
            raise LangError("unknown name '%s'" % n.id)
        if isinstance(n, ast.BinOp):
            a, b = self.ev(n.left), self.ev(n.right)
            ops = {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b,
                   ast.Div: lambda: a / b, ast.Pow: lambda: a ** b}
            if type(n.op) not in ops:
                raise LangError("operator not allowed")
            for x in (a, b):
                if not isinstance(x, Q):
                    raise LangError("arithmetic on an object reference")
            return ops[type(n.op)]()
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            v = self.ev(n.operand)
            if not isinstance(v, Q):
                raise LangError("sign of an object reference")
            return -v if isinstance(n.op, ast.USub) else v
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name):
            f = n.func.id
            if f == "__q":
                v = float(n.args[0].value)
                if not math.isfinite(v):
                    raise LangError("number out of range: %s..." % n.args[0].value[:12])
                return Q.of(v, n.args[1].value)
            if f == "__r":
                return self.ref(n.args[0].value)
            if f in ("sqrt", "log", "exp"):
                if len(n.args) != 1 or n.keywords:
                    raise LangError("%s takes one argument" % f)
                return dimensionless_fn(f)(self.ev(n.args[0]))
            if f in self.g.compiled:
                return self.apply(f, n)
            raise LangError("unknown entry '%s'" % f)
        raise LangError("construct not allowed: %s" % type(n).__name__)

    def ref(self, path):
        obj, _, field = path.partition(".")
        if obj not in self.refs:
            raise LangError("unknown reference @%s" % obj)
        if isinstance(self.refs[obj], Q):
            if field:
                raise LangError("@%s is a value, not an object" % obj)
            return self.refs[obj]
        if not field:
            return dict(self.refs[obj])
        if field not in self.refs[obj]:
            raise LangError("unknown field @%s" % path)
        return self.refs[obj][field]

    def apply(self, name, call):
        tree, params, _ = self.g.compiled[name]
        args, source = {}, {}
        for a in call.args:
            v = self.ev(a)
            if not isinstance(v, dict):
                raise LangError("positional argument of %s is not an object reference" % name)
            src = a.args[0].value if isinstance(a, ast.Call) and a.args else "?"
            for k, x in v.items():
                if k in params:
                    if k in args:  # two objects give the same parameter: refuse, never pick one silently
                        raise LangError("%s: both @%s and @%s give parameter %s" % (name, source[k], src, k))
                    args[k], source[k] = x, src
        for kw in call.keywords:
            if kw.arg is None or kw.arg not in params:
                raise LangError("%s has no parameter '%s'" % (name, kw.arg))
            if self.data_fields is not None and kw.arg in self.data_fields and _is_literal(kw.value):
                raise LangError("%s: parameter %s is in the task data and must be cited (@obj or @obj.field), "
                                "not written" % (name, kw.arg))
            args[kw.arg] = self.ev(kw.value)
        missing = [p for p in params if p not in args]
        if missing:
            raise LangError("%s misses %s" % (name, ",".join(missing)))
        for p, d in params.items():
            if not isinstance(args[p], Q):
                raise LangError("%s: parameter %s is an object, not a value" % (name, p))
            if args[p].d != d:
                raise DimensionError("%s: parameter %s expects %s, got %s" % (name, p, fmt_dims(d), fmt_dims(args[p].d)))
        sub = Interp(self.g, self.refs, args)
        sub.data_fields = self.data_fields
        return sub.ev(tree)


def _lit_tol(node):
    """Absolute tolerance (SI) implied by the rounding of a literal, or None."""
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.USub, ast.UAdd)):
        return _lit_tol(node.operand)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "__q":
        d = _decimals(node.args[0].value)
        if d is None:
            return None
        return (0.5 + 1e-9) * 10 ** (-d) * parse_unit(node.args[1].value)[0]
    if isinstance(node, ast.Constant):
        d = _decimals(repr(node.value))
        return (0.5 + 1e-9) * 10 ** (-d) if d is not None else None
    return None


def claimed_value(stmt):
    """The first literal right of ' = ': the reported value later lines may cite as @label.
    A line without ' = ' (only == or <=) gives its label no value."""
    parts = stmt.split(" = ")
    if len(parts) < 2:
        return None
    rhs = parts[1].strip()
    sign = -1.0 if rhs.startswith("-") else 1.0
    rhs = rhs.lstrip("-").lstrip()
    m = LIT.match(rhs)
    if m:
        return Q.of(sign * float(m.group(1)), m.group(2))
    m = re.match(NUM, rhs)
    return Q(sign * float(m.group(0))) if m else None


def _describe(q):
    return "%g %s" % (q.v, fmt_dims(q.d))


def check_statement(stmt, glossary, refs, data_fields=None):
    """One statement -> (category, detail). Fail-closed: an unforeseen exception is 'language'."""
    try:
        return _check_statement(stmt, glossary, refs, data_fields)
    except RecursionError:
        return "language", "expression too deeply nested"
    except MemoryError:
        return "language", "expression too large"
    except Exception as e:  # noqa: BLE001 - fail-closed by design
        return "language", "rejected (%s): %s" % (type(e).__name__, str(e)[:120])


def _check_statement(stmt, glossary, refs, data_fields):
    if len(stmt) > MAX_LINE_CHARS:
        return "language", "statement longer than %d characters" % MAX_LINE_CHARS
    if "__" in stmt:
        return "language", "names starting with __ are reserved"
    src = _prep(stmt.replace(" = ", " == "))
    try:
        tree = ast.parse(src, mode="eval")
    except SyntaxError as e:
        hint = " (a claim needs spaces around '=': 'x = 1'; 'x=1' is an argument)" if "=" in stmt else ""
        return "language", "does not parse: %s%s" % (e.msg, hint)
    nodes = sum(1 for _ in ast.walk(tree))
    if nodes > MAX_NODES:
        return "language", "expression of %d nodes exceeds %d" % (nodes, MAX_NODES)
    body = tree.body
    if not isinstance(body, ast.Compare):
        return "language", "a statement must claim a value, an equality or an order"
    nodes = [body.left] + list(body.comparators)
    try:
        it = Interp(glossary, refs)
        it.data_fields = data_fields
        vals = [it.ev(x) for x in nodes]
        for op, (na, a), (nb, b) in zip(body.ops, zip(nodes, vals), zip(nodes[1:], vals[1:])):
            if not (isinstance(a, Q) and isinstance(b, Q)):
                return "language", "comparison of an object reference"
            if a.d != b.d:
                raise DimensionError("left side is %s, right side is %s" % (fmt_dims(a.d), fmt_dims(b.d)))
            if not (math.isfinite(a.v) and math.isfinite(b.v)):
                return "mismatch", "non-finite value"
            tol = max([t for t in (_lit_tol(na), _lit_tol(nb)) if t is not None] +
                      [REL_TOL * max(abs(a.v), abs(b.v))])
            if isinstance(op, ast.Eq):
                if abs(a.v - b.v) > tol:
                    return "mismatch", "recomputed %s, claimed %s, tolerance %g" % (_describe(a), _describe(b), tol)
            elif isinstance(op, ast.LtE):
                if a.v > b.v + tol:
                    return "mismatch", "%s is not <= %s" % (_describe(a), _describe(b))
            elif isinstance(op, ast.GtE):
                if a.v < b.v - tol:
                    return "mismatch", "%s is not >= %s" % (_describe(a), _describe(b))
            else:
                return "language", "only =, ==, <= and >= are allowed"
    except DimensionError as e:
        return "dimension", str(e)
    except LangError as e:
        return "language", str(e)
    except (ZeroDivisionError, OverflowError) as e:
        return "mismatch", "arithmetic failure: %s" % e
    return "ok", ""


def check_message(text, glossary, refs, phrases=None, family=None, strict_refs=False):
    """Check every line; returns a list of (line, category, detail) for lines that are not ok.

    A labelled claim makes its reported value citable as @label by the lines after it. A label may
    not repeat and may not shadow an object of the task data. With `family`, a claim sentence of
    another family is refused. With `strict_refs`, a parameter that exists in the task data must be
    cited, not written as a number (format S2 only)."""
    phrases = G.PHRASES if phrases is None else phrases
    objects = {k for k, v in refs.items() if isinstance(v, dict)}
    data_fields = {f for k in objects for f in refs[k]} if strict_refs else None
    refs = dict(refs)
    out, labels = [], set()
    lines = text.splitlines()
    if len(lines) > MAX_LINES:
        return [("<message>", "language", "message of %d lines exceeds %d" % (len(lines), MAX_LINES))]
    for line in lines:
        s = line.strip()
        if not s or s.startswith('"'):
            continue
        if s.startswith("pick:"):
            ids = s[5:].split()
            bad = [i for i in ids if not re.fullmatch(r"[A-Za-z]\w*", i)]
            if not ids or bad:
                out.append((s, "language", "pick needs one or more identifiers"))
            continue
        if s[0] in "!?":
            codes = s.replace("!", " ").replace("?", " ").split()
            bad = [c for c in codes if c not in phrases]
            if bad:
                out.append((s, "language", "unknown phrase %s" % ",".join(bad)))
            elif family is not None:
                other = [c for c in codes if PHRASE_FAMILY.get(c, family) != family]
                if other:
                    out.append((s, "language", "phrase %s belongs to family %s, not %s"
                                % (other[0], PHRASE_FAMILY[other[0]], family)))
            continue
        label, sep, rest = s.partition(": ")
        labelled = bool(sep and re.fullmatch(r"[A-Za-z]\w*", label))
        if labelled:
            if label in objects:
                out.append((s, "language", "label '%s' collides with task object @%s" % (label, label)))
                continue
            if label in labels:
                out.append((s, "language", "label '%s' is defined twice" % label))
                continue
            labels.add(label)
        for st in (rest if labelled else s).split("; "):
            cat, detail = check_statement(st, glossary, refs, data_fields)
            if cat != "ok":
                out.append((s, cat, detail))
            if labelled:
                try:
                    v = claimed_value(st)
                except Exception:  # noqa: BLE001
                    v = None
                if v is not None:
                    refs[label] = v
    return out
