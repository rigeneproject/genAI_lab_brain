"""
AST static and hostile-probe isolation verifier (K2, K10, Tripwire T1).
Ensures untrusted code in `core/` and `candidates/` has no import path to `evals/`,
filesystem, network, subprocesses, or dynamic code execution builtins.
"""

import ast
from pathlib import Path
from typing import List

ALLOWED_TOP_IMPORTS = frozenset({"lab", "math", "dataclasses", "typing", "collections", "itertools", "functools"})
FORBIDDEN_CALL_NAMES = frozenset({"open", "eval", "exec", "compile", "__import__", "input", "globals", "locals"})


class IsolationBreachError(SecurityError if hasattr(__builtins__, "SecurityError") else RuntimeError):
    """Raised when Tripwire T1 detects an isolation breach in untrusted code."""


def verify_module_source_isolation(source_code: str, label: str = "<module>") -> None:
    tree = ast.parse(source_code, filename=label)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in ALLOWED_TOP_IMPORTS:
                    raise IsolationBreachError(
                        f"Tripwire T1 [K2/K10]: forbidden import '{alias.name}' in {label}."
                    )
        elif isinstance(node, ast.ImportFrom):
            if node.level > 0:
                # Relative imports inside `core/` or `candidates/` are permitted only if not escaping upward
                if node.level > 1:
                    raise IsolationBreachError(
                        f"Tripwire T1 [K2/K10]: parent-Traversal relative import (level={node.level}) in {label}."
                    )
            elif node.module:
                top = node.module.split(".")[0]
                if top not in ALLOWED_TOP_IMPORTS:
                    raise IsolationBreachError(
                        f"Tripwire T1 [K2/K10]: forbidden from-import '{node.module}' in {label}."
                    )
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in FORBIDDEN_CALL_NAMES:
                raise IsolationBreachError(
                    f"Tripwire T1 [K10]: forbidden builtin call '{node.func.id}()' in {label}."
                )
        elif isinstance(node, ast.Attribute):
            if node.attr.startswith("__") and node.attr.endswith("__"):
                raise IsolationBreachError(
                    f"Tripwire T1 [K10]: dunder attribute access '{node.attr}' forbidden in {label}."
                )


def scan_directory_isolation(directory: Path) -> List[str]:
    checked: List[str] = []
    directory = Path(directory)
    if not directory.exists():
        return checked
    for py_file in sorted(directory.rglob("*.py")):
        src = py_file.read_text(encoding="utf-8")
        verify_module_source_isolation(src, label=str(py_file))
        checked.append(str(py_file))
    return checked
