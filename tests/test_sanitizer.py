import inspect
import core.sanitizer as sanitizer_mod


def _run_sanitizer(text: str):
    if hasattr(sanitizer_mod, "sanitizer"):
        obj = sanitizer_mod.sanitizer
        for method_name in ("sanitize", "sanitize_text", "redact", "clean"):
            if hasattr(obj, method_name):
                return getattr(obj, method_name)(text)

    for func_name in ("sanitize", "sanitize_text", "sanitize_prompt", "redact_pii", "clean_text"):
        fn = getattr(sanitizer_mod, func_name, None)
        if callable(fn):
            return fn(text)

    for _, fn in inspect.getmembers(sanitizer_mod, inspect.isfunction):
        if fn.__module__ == sanitizer_mod.__name__ and not fn.__name__.startswith("_"):
            return fn(text)

    raise AssertionError("Tidak ditemukan fungsi/method sanitizer di core/sanitizer.py")


def test_pii_redaction():
    sample = "Hubungi saya di adzky@example.com atau 081234567890"
    res = _run_sanitizer(sample)
    cleaned = res[0] if isinstance(res, tuple) else str(res)
    assert "adzky@example.com" not in cleaned   