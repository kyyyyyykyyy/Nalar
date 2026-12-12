from plugins.subjects.base import BaseSubjectPlugin
from plugins.subjects.code_ast.flow_builder import CodeASTPlugin
from plugins.subjects.math_sympy.solver import MathSolverPlugin
from plugins.subjects.paper_rag.synthesizer import PaperRAGPlugin


class PluginRegistry:
    def __init__(self):
        self._plugins: dict[str, BaseSubjectPlugin] = {
            "code": CodeASTPlugin(),
            "math": MathSolverPlugin(),
            "paper": PaperRAGPlugin(),
        }

    def get(self, domain: str) -> BaseSubjectPlugin | None:
        return self._plugins.get(domain)

    def list_domains(self) -> list[str]:
        return list(self._plugins.keys())


plugin_registry = PluginRegistry()