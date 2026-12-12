import ast
from plugins.subjects.base import BaseSubjectPlugin
from plugins.subjects.code_ast.parser import parse_python_structure
from plugins.subjects.code_ast.complexity import estimate_loop_depth


def build_control_flow_steps(source_code: str) -> list[str]:
    tree = ast.parse(source_code)
    steps: list[str] = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            steps.append(f"Define function `{node.name}`")
        elif isinstance(node, ast.ClassDef):
            steps.append(f"Define class `{node.name}`")
        elif isinstance(node, ast.If):
            steps.append("Conditional branch (`if`)")
        elif isinstance(node, (ast.For, ast.While)):
            steps.append("Iteration block (`loop`)")
    return steps


class CodeASTPlugin(BaseSubjectPlugin):
    domain = "code"

    def analyze(self, content: str) -> dict:
        return {
            "structure": parse_python_structure(content),
            "complexity": estimate_loop_depth(content),
            "flow": build_control_flow_steps(content),
        }