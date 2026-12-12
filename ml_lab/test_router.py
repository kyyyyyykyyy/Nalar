import time
from pathlib import Path

import torch
import torch.nn.functional as F
from transformers import AutoModelForSequenceClassification, AutoTokenizer

ROOT_DIR = Path(__file__).resolve().parents[1]
MODEL_DIR = ROOT_DIR / "ml_lab" / "artifacts" / "models" / "smart_router"

# Daftar kasus uji: campuran bahasa Inggris, Indonesia, pendek, & lintas-domain
STRESS_TEST_CASES = [
    ("code", "def binary_search(arr, target):\n    left, right = 0, len(arr) - 1"),
    ("code", "Fix this FastAPI async SQLite lock error when handling concurrent POST requests."),
    ("math", "Prove that the sum of the first n odd positive integers is equal to n^2 by induction."),
    ("math", "Hitung integral tentu dari f(x) = 3x^2 + 2x - 5 pada batas x = 1 sampai x = 4."),
    ("paper", "In this study, we propose a federated learning framework with differential privacy to mitigate gradient leakage across non-IID banking silos."),
    ("paper", "Buatkan tinjauan pustaka dan gap analisis mengenai deteksi dini kerusakan pangan berbasis computer vision."),
    # Kasus Abu-Abu / Lintas Domain (Edge Cases)
    ("code/math", "Write a Python script using NumPy and SciPy to solve a system of linear differential equations."),
    ("paper/code", "Explain the attention mechanism formula Softmax(QK^T / sqrt(d_k))V from Vaswani et al. (2017) and implement it in PyTorch."),
    ("short-code", "git rebase -i HEAD~3"),
    ("short-math", "eigenvalues of [[4, 1], [2, 3]]"),
]


class SmartRouterTester:
    def __init__(self, model_path: Path):
        if not model_path.exists():
            raise FileNotFoundError(
                f"Folder model tidak ditemukan di {model_path}. Pastikan training sudah selesai."
            )

        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.use_amp = self.device.type == "cuda"

        print(f"[LOAD] Memuat Smart Router ke {self.device}...")
        self.tokenizer = AutoTokenizer.from_pretrained(model_path)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_path).to(self.device)
        self.model.eval()
        self.id2label = self.model.config.id2label

        # Warmup 1x agar pengukuran latensi pertama tidak tercampur inisialisasi CUDA
        self.predict("warmup query")

    @torch.no_grad()
    def predict(self, text: str) -> dict:
        start = time.perf_counter()
        enc = self.tokenizer(
            text,
            truncation=True,
            max_length=256,
            padding=True,
            return_tensors="pt",
        )
        input_ids = enc["input_ids"].to(self.device)
        attention_mask = enc["attention_mask"].to(self.device)

        with torch.amp.autocast("cuda", enabled=self.use_amp, dtype=torch.float16):
            logits = self.model(input_ids=input_ids, attention_mask=attention_mask).logits
            probs = F.softmax(logits, dim=-1).squeeze(0).cpu().tolist()

        latency_ms = (time.perf_counter() - start) * 1000.0
        pred_id = int(torch.tensor(probs).argmax().item())

        return {
            "domain": self.id2label[pred_id],
            "confidence": probs[pred_id] * 100.0,
            "scores": {self.id2label[i]: round(probs[i] * 100.0, 2) for i in range(len(probs))},
            "latency_ms": round(latency_ms, 2),
        }


def main() -> None:
    tester = SmartRouterTester(MODEL_DIR)

    print("\n" + "=" * 75)
    print("NALAR MODEL 1 STRESS-TEST (REAL-WORLD & OUT-OF-DISTRIBUTION PROMPTS)")
    print("=" * 75)

    for expected, prompt in STRESS_TEST_CASES:
        res = tester.predict(prompt)
        preview = prompt.replace("\n", " ")[:62]
        print(
            f"Target: {expected:<10} | Pred: {res['domain'].upper():<5} "
            f"({res['confidence']:5.1f}%) | {res['latency_ms']:5.2f} ms | \"{preview}...\""
        )
        print(f"   Distribusi Skor -> {res['scores']}")

    print("=" * 75)
    print("\n[MODE INTERAKTIF] Ketik prompt apa saja untuk mengetes router (ketik 'exit' untuk keluar):")
    while True:
        try:
            user_input = input("\nPrompt > ").strip()
            if not user_input:
                continue
            if user_input.lower() in {"exit", "quit", "q"}:
                print("Pengujian selesai.")
                break

            res = tester.predict(user_input)
            print(
                f"  -> Domain Terpilih : {res['domain'].upper()} "
                f"(Confidence: {res['confidence']:.2f}% | Latency: {res['latency_ms']:.2f} ms)"
            )
            print(f"  -> Detail Probabilitas: {res['scores']}")
        except KeyboardInterrupt:
            print("\nPengujian dihentikan.")
            break


if __name__ == "__main__":
    main()