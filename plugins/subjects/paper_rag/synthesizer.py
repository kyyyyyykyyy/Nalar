from plugins.subjects.base import BaseSubjectPlugin
from plugins.subjects.paper_rag.extractor import extract_paper_sections


class PaperRAGPlugin(BaseSubjectPlugin):
    domain = "paper"

    def analyze(self, content: str) -> dict:
        meta = extract_paper_sections(content)
        sentences = [s.strip() for s in content.split(".") if len(s.strip()) > 30]
        return {
            "metadata": meta,
            "key_sentences": sentences[:5],
        }