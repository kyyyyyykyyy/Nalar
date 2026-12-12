from core.verifier import response_verifier


def test_python_and_latex_verifier():
    sample = "```python\nx = 10\nprint(x)\n```\nRumus: $$E = mc^2$$ dan $a^2 + b^2 = c^2$."
    py_check = response_verifier.verify_python_blocks(sample)
    assert py_check["all_valid"] is True
    assert response_verifier.verify_latex_delimiters(sample) is True