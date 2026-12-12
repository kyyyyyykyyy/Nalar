import re


def sanitize_prompt(text: str) -> tuple[str, list[str]]:
    """
    Membersihkan data pribadi sensitif (email, nomor HP, NIK/kartu)
    sebelum teks dikirim ke model lokal maupun API eksternal.
    """
    redacted_types: list[str] = []
    cleaned = text.strip()

    patterns = [
        ("EMAIL", r"\b[\w\.-]+@[\w\.-]+\.\w{2,4}\b", "[EMAIL_REDACTED]"),
        ("PHONE", r"\b(?:\+62|62|0)8[1-9][0-9]{7,10}\b", "[PHONE_REDACTED]"),
        ("NIK_16_DIGIT", r"\b\d{16}\b", "[NIK_REDACTED]"),
    ]

    for label, pattern, replacement in patterns:
        if re.search(pattern, cleaned):
            cleaned = re.sub(pattern, replacement, cleaned)
            redacted_types.append(label)

    return cleaned, redacted_types