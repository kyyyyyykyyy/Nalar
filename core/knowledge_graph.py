DOMAIN_CONCEPT_GRAPH: dict[str, dict[str, list[str]]] = {
    "code": {
        "sorting": ["binary search", "divide and conquer", "time complexity"],
        "graph": ["dijkstra", "bfs", "dfs", "dynamic programming"],
        "api": ["fastapi", "authentication", "rate limiting", "database indexing"],
    },
    "math": {
        "kalkulus": ["limit", "turunan", "integral tentu", "deret taylor"],
        "aljabar linear": ["matriks", "determinan", "eigenvalue", "dekomposisi svd"],
        "statistika": ["distribusi probabilitas", "uji hipotesis", "regresi"],
    },
    "paper": {
        "metodologi": ["rumusan masalah", "gap analisis", "tinjauan pustaka", "evaluasi metrik"],
        "deep learning": ["arsitektur model", "ablation study", "generalization"],
    },
}


class KnowledgeGraph:
    def get_related_concepts(self, domain: str, query: str) -> list[str]:
        graph = DOMAIN_CONCEPT_GRAPH.get(domain, {})
        q_lower = query.lower()
        related: list[str] = []
        for topic, neighbors in graph.items():
            if topic in q_lower or any(n in q_lower for n in neighbors):
                related.extend(neighbors)
        return list(dict.fromkeys(related))[:5]


knowledge_graph = KnowledgeGraph()