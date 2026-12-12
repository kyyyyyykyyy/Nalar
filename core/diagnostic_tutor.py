from core.mistake_memory import mistake_memory


class DiagnosticTutor:
    def diagnose_topic_gap(self, topic: str, wrong_questions: list[dict]) -> str:
        if not wrong_questions:
            return f"Pemahaman pada topik '{topic}' sudah sangat baik tanpa kesalahan."
        missed = ", ".join(q.get("question", "")[:80] for q in wrong_questions[:3])
        hint = mistake_memory.build_guardrail_hint()
        summary = f"Area yang perlu diperkuat pada '{topic}': {missed}."
        return f"{summary} {hint}".strip()


diagnostic_tutor = DiagnosticTutor()