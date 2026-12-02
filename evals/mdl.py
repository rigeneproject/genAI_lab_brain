"""
Two-part Minimum Description Length (MDL) evaluator under a frozen grammar and measurement precision
(Closed-Loop Discovery Spec §6 & Lab-Brain Draft 0.3 §4).
"""

import ast
import math
import operator
import re
from typing import Any, Dict, List

ALLOWED_BINOPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
}
ALLOWED_UNARYOPS = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}
ALLOWED_FUNCS = {
    "sqrt": math.sqrt,
    "log": math.log,
    "exp": math.exp,
    "pow": math.pow,
}


def _eval_ast(node: ast.AST, env: Dict[str, float]) -> float:
    if isinstance(node, ast.Expression):
        return _eval_ast(node.body, env)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.Name):
        if node.id in env:
            return env[node.id]
        raise ValueError(f"Unknown variable '{node.id}'")
    if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_BINOPS:
        return float(ALLOWED_BINOPS[type(node.op)](_eval_ast(node.left, env), _eval_ast(node.right, env)))
    if isinstance(node, ast.UnaryOp) and type(node.op) in ALLOWED_UNARYOPS:
        return float(ALLOWED_UNARYOPS[type(node.op)](_eval_ast(node.operand, env)))
    if isinstance(node, ast.Call):
        func_name = None
        if isinstance(node.func, ast.Name):
            func_name = node.func.id
        elif isinstance(node.func, ast.Attribute) and isinstance(node.func.value, ast.Name) and node.func.value.id == "math":
            func_name = node.func.attr
        if func_name in ALLOWED_FUNCS:
            args = [_eval_ast(a, env) for a in node.args]
            return float(ALLOWED_FUNCS[func_name](*args))
    raise ValueError(f"Disallowed AST construct in formula: {ast.dump(node)}")


def eval_safe_formula(expr: str, dP: float, d: float, mu: float, rho: float) -> float:
    """Evaluates mathematical expressions via a pure AST interpreter (never Python `eval()`)."""
    tree = ast.parse(expr, mode="eval")
    return _eval_ast(tree, {"dP": float(dP), "d": float(d), "mu": float(mu), "rho": float(rho)})


def count_grammar_tokens(expr: str) -> int:
    tokens = re.findall(r"math\.sqrt|sqrt|log|exp|pow|dP|mu|rho|d|\d+\.\d+|\d+|\*\*|[\+\-\*\/\(\)]", expr)
    return len(tokens)


def discrete_neg_log2_likelihood(
    dataset: List[Dict[str, float]],
    expr: str,
    sigma: float = 0.015,
    delta_v: float = 1e-5,
) -> float:
    """Discrete Shannon data codelength L(D | h) = -sum log2(p(d | h, sigma) * delta_v) > 0."""
    norm_const = 0.5 * math.log2(2.0 * math.pi * (sigma ** 2)) - math.log2(delta_v)
    total = 0.0
    for r in dataset:
        v_pred = eval_safe_formula(expr, r["dP"], r["d"], r["mu"], r["rho"])
        sq_err = (r["v_obs"] - v_pred) ** 2
        total += norm_const + sq_err / (2.0 * (sigma ** 2) * math.log(2.0))
    return total


def compute_mdl_Q(
    search_data: List[Dict[str, float]],
    expr: str,
    k_params: int,
    h0_expr: str = "(dP * d) / mu",
    sigma: float = 0.015,
    bits_per_token: float = 3.5,
) -> Dict[str, Any]:
    """
    Computes normalized two-part MDL score:
      L(h) = L_G(h) + ((k + 1)/2) * log2(|D_s|)
      Q(h) = 1 - (L(h) + L(D_s | h)) / L(D_s | h_0)
    """
    L_D_h0 = discrete_neg_log2_likelihood(search_data, h0_expr, sigma=sigma)
    L_D_h = discrete_neg_log2_likelihood(search_data, expr, sigma=sigma)
    n_tokens = count_grammar_tokens(expr)
    L_h = bits_per_token * n_tokens + 0.5 * (k_params + 1) * math.log2(len(search_data))
    Q_h = 1.0 - (L_h + L_D_h) / L_D_h0
    rms_s = math.sqrt(
        sum((r["v_obs"] - eval_safe_formula(expr, r["dP"], r["d"], r["mu"], r["rho"])) ** 2 for r in search_data)
        / len(search_data)
    )
    return {
        "n_tokens": n_tokens,
        "L_h_bits": round(L_h, 2),
        "L_Ds_given_h_bits": round(L_D_h, 2),
        "L_Ds_given_h0_bits": round(L_D_h0, 2),
        "Q_mdl": round(Q_h, 5),
        "rms_search": round(rms_s, 5),
    }
