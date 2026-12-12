from storage.sqlite_db import sqlite_storage


class MistakeMemory:
    def get_recent_weaknesses(self, limit: int = 5) -> list[dict]:
        records = sqlite_storage.export_feedback_dataset(limit=100)
        return [r for r in records if r.get("rating") == -1][:limit]

    def build_guardrail_hint(self) -> str:
        weaknesses = self.get_recent_weaknesses(limit=3)
        if not weaknesses:
            return ""
        notes = [w["comment"] for w in weaknesses if w.get("comment")]
        if not notes:
            return ""
        return "Catatan perbaikan dari pengguna sebelumnya: " + "; ".join(notes)


mistake_memory = MistakeMemory()