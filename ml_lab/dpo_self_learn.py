import json
from pathlib import Path
from storage.sqlite_db import sqlite_storage

OUT_DPO_PATH = Path(__file__).resolve().parent / "datasets" / "processed" / "dpo_preferences.jsonl"


def build_dpo_dataset() -> Path:
    records = sqlite_storage.export_feedback_dataset(limit=500)
    positives = [r for r in records if r.get("rating") == 1]
    negatives = [r for r in records if r.get("rating") == -1]

    OUT_DPO_PATH.parent.mkdir(parents=True, exist_ok=True)
    pairs_written = 0

    with OUT_DPO_PATH.open("w", encoding="utf-8") as f:
        for pos in positives:
            neg = next((n for n in negatives if n.get("domain") == pos.get("domain")), None)
            if not neg:
                continue
            row = {
                "domain": pos.get("domain", "general"),
                "chosen": pos.get("assistant_answer", ""),
                "rejected": neg.get("assistant_answer", ""),
            }
            f.write(json.dumps(row, ensure_ascii=False) + "\n")
            pairs_written += 1

    print(f"[DPO] Berhasil mengekspor {pairs_written} pasangan preferensi ke {OUT_DPO_PATH}")
    return OUT_DPO_PATH


if __name__ == "__main__":
    build_dpo_dataset()