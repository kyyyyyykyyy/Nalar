import ast
import operator as op
from plugins.subjects.base import BaseSubjectPlugin

SAFE_OPERATORS = {
    ast.Add: op.add,
    ast.Sub: op.sub,
    ast.Mult: op.mul,
    ast.Div: op.truediv,
    ast.Pow: op.pow,
    ast.USub: op.neg,
}


def safe_eval_arithmetic(expr: str) -> float:
    """Mengevaluasi ekspresi aritmetika dasar secara aman tanpa eval()."""
    def _eval(node: ast.AST) -> float:
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.BinOp) and type(node.op) in SAFE_OPERATORS:
            return SAFE_OPERATORS[type(node.op)](_eval(node.left), _eval(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in SAFE_OPERATORS:
            return SAFE_OPERATORS[type(node.op)](_eval(node.operand))
        raise ValueError("Ekspresi aritmetika tidak didukung.")

    parsed = ast.parse(expr.strip(), mode="eval").body
    return _eval(parsed)


class MathSolverPlugin(BaseSubjectPlugin):
    domain = "math"

    def analyze(self, content: str) -> dict:
        try:
            val = safe_eval_arithmetic(content)
            return {"evaluatable": True, "result": val}
        except Exception:
            return {"evaluatable": False, "result": None}