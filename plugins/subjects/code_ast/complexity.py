import ast


def estimate_loop_depth(source_code: str) -> dict:
    tree = ast.parse(source_code)

    def _max_depth(node: ast.AST, current: int = 0) -> int:
        is_loop = isinstance(node, (ast.For, ast.AsyncFor, ast.While))
        next_depth = current + 1 if is_loop else current
        child_depths = [_max_depth(child, next_depth) for child in ast.iter_child_nodes(node)]
        return max([next_depth] + child_depths)

    depth = _max_depth(tree)
    big_o = "O(1)" if depth == 0 else ("O(n)" if depth == 1 else f"O(n^{depth})")
    return {"max_loop_depth": depth, "estimated_time_complexity": big_o}