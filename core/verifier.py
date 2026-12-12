import ast
import re


class ResponseVerifier:
    def verify_python_blocks(self, markdown_text: str) -> dict:
        blocks = re.findall(r"```python\s*(.*?)```", markdown_text, flags=re.DOTALL)
        results = []
        for idx, code in enumerate(blocks, start=1):
            try:
                ast.parse(code)
                results.append({"block": idx, "valid": True, "error": None})
            except SyntaxError as exc:
                results.append({"block": idx, "valid": False, "error": str(exc)})
        return {
            "total_python_blocks": len(blocks),
            "all_valid": all(r["valid"] for r in results),
            "details": results,
        }

    def verify_latex_delimiters(self, text: str) -> bool:
        block_count = text.count("$$")
        if block_count % 2 != 0:
            return False
        cleaned = text.replace("$$", "")
        inline_count = cleaned.count("$")
        return inline_count % 2 == 0


response_verifier = ResponseVerifier()