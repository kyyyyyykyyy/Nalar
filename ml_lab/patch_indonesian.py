import random
import time
from pathlib import Path

import pandas as pd
import torch
from torch.utils.data import DataLoader, Dataset
from transformers import AutoModelForSequenceClassification, AutoTokenizer

ROOT_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT_DIR / "ml_lab" / "artifacts" / "models" / "smart_router"
TRAIN_CSV = ROOT_DIR / "ml_lab" / "datasets" / "processed" / "train.csv"

SEED = 42
BATCH_SIZE = 16
EPOCHS = 3
LEARNING_RATE = 1.5e-5
MAX_LENGTH = 128

# Template generator untuk memperkaya variasi bahasa Indonesia & prompt pendek
CODE_TEMPLATES = [
    "buatkan kode python untuk {topic}",
    "cara memperbaiki error {err} di {lang}",
    "tolong buatkan fungsi {topic} menggunakan {lang}",
    "apa perbedaan {concept} di pemrograman {lang}",
    "optimasi query sql untuk {topic}",
    "contoh implementasi rest api dengan {lang}",
    "kenapa script {lang} saya mengalami {err}",
    "tuliskan algoritma {topic} beserta kompleksitas waktunya",
    "{cmd}",
]
CODE_VARS = {
    "topic": ["sorting array", "binary search", "koneksi database sqlite", "autentikasi jwt", "web scraping", "crud fastapi", "multithreading", "parsing json"],
    "err": ["NullPointerException", "IndexError", "CORS policy", "TypeError", "connection refused", "memory leak", "syntax error"],
    "lang": ["Python", "JavaScript", "TypeScript", "C++", "Java", "Go", "Rust", "SQL"],
    "concept": ["async dan await", "pointer dan reference", "class dan struct", "REST dan GraphQL", "Docker dan VM"],
    "cmd": ["git commit -m 'fix'", "docker compose up -d", "pip install fastapi uvicorn", "SELECT * FROM users WHERE id = 1;", "def hitung(x): return x * 2", "console.log('hello world')", "npm run build"],
}

MATH_TEMPLATES = [
    "{a} + {b} berapa",
    "hitung hasil dari {a} * {b} - {c}",
    "berapakah akar kuadrat dari {sq}",
    "hitung turunan pertama dari f(x) = {a}x^2 + {b}x + {c}",
    "tentukan integral tentu dari {a}x + {b} dari 0 sampai {c}",
    "selesaikan persamaan linear {a}x + {b} = {c}",
    "hitung determinan dan invers matriks ukuran 2x2",
    "rumus mencari luas lingkaran dan volume tabung jika jari-jari {a}",
    "berapa nilai sin 30 derajat ditambah cos 60 derajat",
    "hitung peluang munculnya angka genap pada pelemparan dadu",
    "buktikan dengan induksi matematika bahwa jumlah bilangan ganjil adalah n^2",
    "konversi {a} radian ke dalam satuan derajat",
]

PAPER_TEMPLATES = [
    "buatkan latar belakang skripsi tentang {topic}",
    "tolong buatkan abstrak jurnal ilmiah mengenai {topic}",
    "apa saja research gap pada penelitian {topic} terbaru",
    "susunkan tinjauan pustaka dan metodologi penelitian untuk {topic}",
    "jelaskan state of the art dari {topic} dalam literatur akademik",
    "buatkan rumusan masalah dan tujuan penelitian tentang {topic}",
    "ringkas kontribusi utama paper tentang {topic}",
    "metode evaluasi apa yang paling valid untuk menguji {topic}",
    "bagaimana kerangka konseptual penelitian kuantitatif pada bidang {topic}",
]
PAPER_TOPICS = [
    "klasifikasi mutu bahan pangan berbasis computer vision",
    "federated learning dengan differential privacy pada sektor perbankan",
    "deteksi dini penyakit tanaman menggunakan deep learning",
    "analisis sentimen publik terhadap kebijakan ekonomi digital",
    "efisiensi energi pada komputasi edge dan internet of things",
    "pengaruh model bahasa besar terhadap produktivitas akademik",
    "sistem pendukung keputusan berbasis multi-criteria decision making",
]


def generate_indonesian_samples(per_class: int = 1500) -> list[tuple[str, int]]:
    rng = random.Random(SEED)
    samples: list[tuple[str, int]] = []

    # 1. Domain CODE (label 0)
    for _ in range(per_class):
        tpl = rng.choice(CODE_TEMPLATES)
        text = tpl.format(
            topic=rng.choice(CODE_VARS["topic"]),
            err=rng.choice(CODE_VARS["err"]),
            lang=rng.choice(CODE_VARS["lang"]),
            concept=rng.choice(CODE_VARS["concept"]),
            cmd=rng.choice(CODE_VARS["cmd"]),
        )
        samples.append((text, 0))

    # 2. Domain MATH (label 1)
    for _ in range(per_class):
        tpl = rng.choice(MATH_TEMPLATES)
        text = tpl.format(
            a=rng.randint(1, 99),
            b=rng.randint(1, 99),
            c=rng.randint(1, 50),
            sq=rng.choice([4, 9, 16, 25, 36, 49, 64, 81, 100, 144, 225, 625]),
        )
        samples.append((text, 1))

    # 3. Domain PAPER (label 2)
    for _ in range(per_class):
        tpl = rng.choice(PAPER_TEMPLATES)
        text = tpl.format(topic=rng.choice(PAPER_TOPICS))
        samples.append((text, 2))

    return samples


class PatchDataset(Dataset):
    def __init__(self, items: list[tuple[str, int]], tokenizer, max_len: int):
        self.items = items
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self) -> int:
        return len(self.items)

    def __getitem__(self, idx: int) -> dict:
        text, label = self.items[idx]
        enc = self.tokenizer(
            text,
            truncation=True,
            max_length=self.max_len,
            padding="max_length",
            return_tensors="pt",
        )
        return {
            "input_ids": enc["input_ids"].squeeze(0),
            "attention_mask": enc["attention_mask"].squeeze(0),
            "labels": torch.tensor(label, dtype=torch.long),
        }


def run_patch() -> None:
    if not MODEL_DIR.exists():
        raise FileNotFoundError(f"Model dasar belum ditemukan di {MODEL_DIR}")

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    use_amp = device.type == "cuda"

    print("=" * 60)
    print("NALAR MODEL 1 PATCH: INDONESIAN & SHORT-PROMPT ADAPTATION")
    print("=" * 60)

    # 1. Buat 4.500 sampel baru Bahasa Indonesia & kalimat pendek
    id_samples = generate_indonesian_samples(per_class=1500)

    # 2. Ambil 3.000 sampel Replay Buffer dari dataset Inggris agar ingatan lama terjaga
    replay_samples: list[tuple[str, int]] = []
    if TRAIN_CSV.exists():
        df = pd.read_csv(TRAIN_CSV, usecols=["text", "label"]).sample(n=3000, random_state=SEED)
        replay_samples = list(zip(df["text"].astype(str).tolist(), df["label"].astype(int).tolist()))

    combined = id_samples + replay_samples
    random.Random(SEED).shuffle(combined)
    print(f"[DATA] Total data patch: {len(combined):,} baris ({len(id_samples):,} ID/Short + {len(replay_samples):,} Replay)")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
    model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR).to(device)

    loader = DataLoader(PatchDataset(combined, tokenizer, MAX_LENGTH), batch_size=BATCH_SIZE, shuffle=True, num_workers=0)
    optimizer = torch.optim.AdamW(model.parameters(), lr=LEARNING_RATE, weight_decay=0.01)
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp)

    start_time = time.perf_counter()
    for epoch in range(1, EPOCHS + 1):
        model.train()
        total_loss = 0.0
        correct = 0
        total = 0

        for batch in loader:
            optimizer.zero_grad(set_to_none=True)
            input_ids = batch["input_ids"].to(device)
            attention_mask = batch["attention_mask"].to(device)
            labels = batch["labels"].to(device)

            with torch.amp.autocast("cuda", enabled=use_amp, dtype=torch.float16):
                outputs = model(input_ids=input_ids, attention_mask=attention_mask, labels=labels)
                loss = outputs.loss

            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()

            preds = torch.argmax(outputs.logits, dim=-1)
            total_loss += loss.item() * labels.size(0)
            correct += (preds == labels).sum().item()
            total += labels.size(0)

        print(f"  Patch Epoch {epoch}/{EPOCHS} | Loss: {total_loss / total:.4f} | Acc: {(correct / total) * 100:.2f}%")

    model.save_pretrained(MODEL_DIR)
    tokenizer.save_pretrained(MODEL_DIR)
    elapsed = time.perf_counter() - start_time
    print("-" * 60)
    print(f"[SELESAI] Bobot Smart Router diperbarui dalam {elapsed:.1f} detik!")
    print("=" * 60)


if __name__ == "__main__":
    run_patch()