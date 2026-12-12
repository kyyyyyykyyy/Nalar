from plugins.subjects.math_sympy.solver import safe_eval_arithmetic


def sample_expression_points(expr_with_x: str, x_min: float = -5.0, x_max: float = 5.0, steps: int = 21) -> list[dict]:
    points: list[dict] = []
    if steps < 2:
        steps = 2
    step_size = (x_max - x_min) / (steps - 1)
    for i in range(steps):
        x_val = round(x_min + i * step_size, 4)
        substituted = expr_with_x.replace("x", f"({x_val})")
        try:
            y_val = round(safe_eval_arithmetic(substituted), 4)
            points.append({"x": x_val, "y": y_val})
        except Exception:
            continue
    return points