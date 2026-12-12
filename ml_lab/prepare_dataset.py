import csv
import json
import random
from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT_DIR / "ml_lab" / "datasets" / "raw"
PROCESSED_DIR = ROOT_DIR / "ml_lab" / "datasets" / "processed"

LABEL_MAP = {
    "code_snippets": 0,    # Domain 0: Code & Algorithm Lab
    "math_problems": 1,    # Domain 1: Math & Formula Studio
    "academic_papers": 2,  # Domain 2: Journal & Skripsi Synthesizer
}
ID2LABEL = {0: "code", 1: "math", 2: "paper"}

TARGET_SAMPLES_PER_CLASS = 100_000
CHUNK_SIZE = 20_000
RANDOM_STATE = 42


def _iter_clean_texts(folder: Path, domain: str, limit: int):
    """Generator hemat RAM: membaca file bertahap & deduplikasi pakai 64-bit hash."""
    seen_hashes: set[int] = set()
    yielded = 0

    for file_path in sorted(folder.iterdir()):
        if yielded >= limit:
            break
        if not file_path.is_file() or file_path.name == ".gitkeep":
            continue

        suffix = file_path.suffix.lower()
        try:
            if suffix == ".csv":
                for chunk in pd.read_csv(
                    file_path, chunksize=CHUNK_SIZE, on_bad_lines="skip", low_memory=True
                ):
                    if yielded >= limit:
                        break
                    str_cols = [
                        c for c in chunk.columns
                        if chunk[c].dtype == "object"
                        and chunk[c].dropna().astype(str).str.len().mean() > 25
                    ]
                    if not str_cols:
                        continue

                    if domain == "code_snippets":
                        series = chunk[str_cols].fillna("").agg("\n".join, axis=1)
                    else:
                        best_col = max(
                            str_cols,
                            key=lambda c: chunk[c].dropna().astype(str).str.len().mean(),
                        )
                        series = chunk[best_col].dropna().astype(str)

                    for raw_text in series:
                        norm = " ".join(raw_text.split()).strip()
                        if len(norm) < 40:
                            continue
                        clipped = norm[:1200]
                        h = hash(clipped)
                        if h not in seen_hashes:
                            seen_hashes.add(h)
                            yielded += 1
                            yield clipped
                            if yielded >= limit:
                                break

            elif suffix in {".json", ".jsonl"}:
                with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
                    first_char = f.read(1)
                    f.seek(0)
                    if first_char == "[":
                        records = json.load(f)
                        iterator = iter(records)
                    else:
                        iterator = (json.loads(line) for line in f if line.strip())

                    for item in iterator:
                        if yielded >= limit:
                            break
                        if not isinstance(item, dict):
                            continue
                        parts = [
                            str(v) for v in item.values()
                            if isinstance(v, str) and len(v.strip()) > 25
                        ]
                        if not parts:
                            continue
                        norm = " ".join("\n".join(parts).split()).strip()
                        if len(norm) < 40:
                            continue
                        clipped = norm[:1200]
                        h = hash(clipped)
                        if h not in seen_hashes:
                            seen_hashes.add(h)
                            yielded += 1
                            yield clipped
        except Exception as err:
            print(f"[WARN] Melewati {file_path.name}: {err}")


def build_split_dataset() -> None:
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    rng = random.Random(RANDOM_STATE)

    train_path = PROCESSED_DIR / "train.csv"
    test_path = PROCESSED_DIR / "test.csv"

    print("=" * 60)
    print("NALAR INDUSTRIAL DATASET PIPELINE (100K/CLASS | 80:20 SPLIT)")
    print("=" * 60)

    train_counts = {name: 0 for name in ID2LABEL.values()}
    test_counts = {name: 0 for name in ID2LABEL.values()}

    with (
        open(train_path, "w", newline="", encoding="utf-8") as f_train,
        open(test_path, "w", newline="", encoding="utf-8") as f_test,
    ):
        train_writer = csv.writer(f_train)
        test_writer = csv.writer(f_test)
        header = ["text", "label", "domain_name"]
        train_writer.writerow(header)
        test_writer.writerow(header)

        for domain, label_id in LABEL_MAP.items():
            domain_name = ID2LABEL[label_id]
            domain_dir = RAW_DIR / domain
            print(f"[PROSES] Mengkurasi hingga {TARGET_SAMPLES_PER_CLASS:,} sampel untuk '{domain_name}'...")

            buffer: list[str] = []
            for text in _iter_clean_texts(domain_dir, domain, TARGET_SAMPLES_PER_CLASS):
                buffer.append(text)

            if not buffer:
                raise RuntimeError(f"Tidak ada data valid ditemukan di {domain_dir}!")

            # Acak urutan sebelum split tepat 80:20
            rng.shuffle(buffer)
            split_idx = int(len(buffer) * 0.80)
            train_slice = buffer[:split_idx]
            test_slice = buffer[split_idx:]

            for t in train_slice:
                train_writer.writerow([t, label_id, domain_name])
            for t in test_slice:
                test_writer.writerow([t, label_id, domain_name])

            train_counts[domain_name] = len(train_slice)
            test_counts[domain_name] = len(test_slice)
            print(
                f"[OK] '{domain_name}': Total={len(buffer):,} | "
                f"Train (80%)={len(train_slice):,} | Test (20%)={len(test_slice):,}"
            )
            buffer.clear()

    total_train = sum(train_counts.values())
    total_test = sum(test_counts.values())
    print("-" * 60)
    print(f"Total Dataset Bersih : {total_train + total_test:,} baris")
    print(f"Data Latih (80%)     : {total_train:,} baris -> {train_path.name}")
    print(f"Data Uji   (20%)     : {total_test:,} baris -> {test_path.name}")
    print("=" * 60)


if __name__ == "__main__":
    build_split_dataset()