import re


def extract_paper_sections(text: str) -> dict:
    headings = re.findall(r"(?im)^(?:\d+\.?\s+)?(abstract|abstrak|pendahuluan|introduction|metodologi|methodology|hasil|results|kesimpulan|conclusion)\b.*", text)
    citations = re.findall(r"\([A-Z][A-Za-z\s,&]+,\s*\d{4}\)|\[\d+\]", text)
    return {
        "detected_sections": [h.strip() for h in headings],
        "citation_count": len(citations),
        "word_count": len(text.split()),
    }