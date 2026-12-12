import gc
import json
import os
import time
from pathlib import Path

import numpy as np
import pandas as pd
import torch
from dotenv import load_dotenv
from torch.utils.data import DataLoader, Dataset
from transformers import (
    AutoModelForSequenceClassification,
    AutoTokenizer,
    get_linear_schedule_with_warmup,
)

from ml_lab.evaluator_plots import generate_training_diagnostics

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

PROCESSED_DIR = ROOT_DIR / "ml_lab" / "datasets" / "processed"
MODEL_SAVE_DIR = ROOT_DIR / "ml_lab" / "artifacts" / "models" / "smart_router"

MODEL_NAME = os.getenv("ROUTER_MODEL_NAME", "distilbert-base-uncased")
ID2LABEL = {0: "code", 1: "math", 2: "paper"}
LABEL2ID = {"code": 0, "math": 1, "paper": 2}

# Konfigurasi optimal untuk RTX 2050 (4GB VRAM) & RAM Sistem 8GB
MAX_LENGTH = 256
BATCH_SIZE = 16
GRAD_ACCUM_STEPS = 2   # Efektif batch size = 32 tanpa menambah beban VRAM
EPOCHS = 2             # 2 epoch pada 240.000 data sudah sangat konvergen
LEARNING_RATE = 2e-5
SEED = 42


def set_seed(seed: int) -> None:
    np.random.seed(seed)
    torch.manual_seed(seed)
    if torch.cuda.is_available():
        torch.cuda.manual_seed_all(seed)


class DomainRouterDataset(Dataset):
    """Dataset on-the-fly tokenization agar tidak menyedot RAM sistem."""

    def __init__(self, texts: list[str], labels: list[int], tokenizer, max_len: int):
        self.texts = texts
        self.labels = labels
        self.tokenizer = tokenizer
        self.max_len = max_len

    def __len__(self) -> int:
        return len(self.texts)

    def __getitem__(self, idx: int) -> dict:
        enc = self.tokenizer(
            self.texts[idx],
            truncation=True,
            max_length=self.max_len,
            padding="max_length",
            return_tensors="pt",
        )
        return {
            "input_ids": enc["input_ids"].squeeze(0),
            "attention_mask": enc["attention_mask"].squeeze(0),
            "labels": torch.tensor(self.labels[idx], dtype=torch.long),
        }


@torch.no_grad()
def evaluate_model(model, loader: DataLoader, device: torch.device, use_amp: bool):
    model.eval()
    total_loss = 0.0
    correct = 0
    total = 0
    all_preds: list[int] = []
    all_labels: list[int] = []

    infer_start = time.perf_counter()
    for batch in loader:
        input_ids = batch["input_ids"].to(device, non_blocking=True)
        attention_mask = batch["attention_mask"].to(device, non_blocking=True)
        labels = batch["labels"].to(device, non_blocking=True)

        with torch.amp.autocast("cuda", enabled=use_amp, dtype=torch.float16):
            outputs = model(
                input_ids=input_ids,
                attention_mask=attention_mask,
                labels=labels,
            )

        loss = outputs.loss
        preds = torch.argmax(outputs.logits, dim=-1)

        total_loss += loss.item() * labels.size(0)
        correct += (preds == labels).sum().item()
        total += labels.size(0)

        all_preds.extend(preds.cpu().tolist())
        all_labels.extend(labels.cpu().tolist())

    infer_elapsed = time.perf_counter() - infer_start
    avg_loss = total_loss / max(total, 1)
    accuracy = correct / max(total, 1)
    latency_ms = (infer_elapsed / max(total, 1)) * 1000.0
    return avg_loss, accuracy, all_labels, all_preds, latency_ms


def train_smart_router() -> None:
    set_seed(SEED)
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    use_amp = device.type == "cuda"

    print("=" * 60)
    print("NALAR MODEL 1 TRAINING: SMART DOMAIN ROUTER (CUDA FP16)")
    print("=" * 60)
    print(f"Base Model   : {MODEL_NAME}")
    print(f"Device       : {device} ({torch.cuda.get_device_name(0) if use_amp else 'CPU'})")
    print(f"Batch Size   : {BATCH_SIZE} (Accumulation: {GRAD_ACCUM_STEPS} -> Efektif {BATCH_SIZE * GRAD_ACCUM_STEPS})")
    print(f"Epochs       : {EPOCHS} | Max Token Length: {MAX_LENGTH}")
    print("-" * 60)

    train_path = PROCESSED_DIR / "train.csv"
    test_path = PROCESSED_DIR / "test.csv"
    if not train_path.exists() or not test_path.exists():
        raise FileNotFoundError("File train.csv / test.csv belum ada. Jalankan prepare_dataset.py dulu!")

    # Muat hanya kolom yang dibutuhkan agar hemat RAM
    train_df = pd.read_csv(train_path, usecols=["text", "label"])
    test_df = pd.read_csv(test_path, usecols=["text", "label"])

    train_texts = train_df["text"].astype(str).tolist()
    train_labels = train_df["label"].astype(int).tolist()
    test_texts = test_df["text"].astype(str).tolist()
    test_labels = test_df["label"].astype(int).tolist()

    del train_df, test_df
    gc.collect()

    print(f"[DATA] Train: {len(train_texts):,} baris | Test: {len(test_texts):,} baris")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME,
        num_labels=len(ID2LABEL),
        id2label=ID2LABEL,
        label2id=LABEL2ID,
    ).to(device)

    total_params = sum(p.numel() for p in model.parameters())
    print(f"[MODEL] Total Parameter: {total_params:,} (~{total_params / 1e6:.1f}M parameters)")

    train_ds = DomainRouterDataset(train_texts, train_labels, tokenizer, MAX_LENGTH)
    test_ds = DomainRouterDataset(test_texts, test_labels, tokenizer, MAX_LENGTH)

    # num_workers=0 wajib di Windows dengan RAM 8GB agar tidak duplikasi memori
    train_loader = DataLoader(
        train_ds, batch_size=BATCH_SIZE, shuffle=True, num_workers=0, pin_memory=use_amp
    )
    test_loader = DataLoader(
        test_ds, batch_size=BATCH_SIZE * 2, shuffle=False, num_workers=0, pin_memory=use_amp
    )

    optimizer = torch.optim.AdamW(model.parameters(), lr=LEARNING_RATE, weight_decay=0.01)
    total_steps = (len(train_loader) // GRAD_ACCUM_STEPS) * EPOCHS
    scheduler = get_linear_schedule_with_warmup(
        optimizer,
        num_warmup_steps=int(total_steps * 0.05),
        num_training_steps=total_steps,
    )
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp)

    history = {
        "train_loss": [],
        "val_loss": [],
        "train_acc": [],
        "val_acc": [],
        "epoch_seconds": [],
    }

    best_val_acc = 0.0
    MODEL_SAVE_DIR.mkdir(parents=True, exist_ok=True)

    for epoch in range(1, EPOCHS + 1):
        model.train()
        epoch_start = time.perf_counter()
        running_loss = 0.0
        running_correct = 0
        running_total = 0

        optimizer.zero_grad(set_to_none=True)
        total_batches = len(train_loader)

        for step, batch in enumerate(train_loader, start=1):
            input_ids = batch["input_ids"].to(device, non_blocking=True)
            attention_mask = batch["attention_mask"].to(device, non_blocking=True)
            labels = batch["labels"].to(device, non_blocking=True)

            with torch.amp.autocast("cuda", enabled=use_amp, dtype=torch.float16):
                outputs = model(
                    input_ids=input_ids,
                    attention_mask=attention_mask,
                    labels=labels,
                )
                loss = outputs.loss / GRAD_ACCUM_STEPS

            scaler.scale(loss).backward()

            if step % GRAD_ACCUM_STEPS == 0 or step == total_batches:
                scaler.unscale_(optimizer)
                torch.nn.utils.clip_grad_norm_(model.parameters(), max_norm=1.0)
                scaler.step(optimizer)
                scaler.update()
                scheduler.step()
                optimizer.zero_grad(set_to_none=True)

            preds = torch.argmax(outputs.logits, dim=-1)
            running_loss += outputs.loss.item() * labels.size(0)
            running_correct += (preds == labels).sum().item()
            running_total += labels.size(0)

            # Log progres setiap 1500 batch agar terminal tetap informatif
            if step % 1500 == 0 or step == total_batches:
                elapsed = time.perf_counter() - epoch_start
                cur_acc = (running_correct / running_total) * 100
                cur_loss = running_loss / running_total
                print(
                    f"  Epoch {epoch}/{EPOCHS} | Batch {step:,}/{total_batches:,} "
                    f"| Loss: {cur_loss:.4f} | Acc: {cur_acc:.2f}% | Waktu: {elapsed:.1f}s"
                )

        epoch_duration = time.perf_counter() - epoch_start
        train_loss = running_loss / running_total
        train_acc = running_correct / running_total

        print(f"[EVAL] Menguji model pada 60,000 data uji (20%)...")
        val_loss, val_acc, y_true, y_pred, latency_ms = evaluate_model(
            model, test_loader, device, use_amp
        )

        history["train_loss"].append(train_loss)
        history["val_loss"].append(val_loss)
        history["train_acc"].append(train_acc)
        history["val_acc"].append(val_acc)
        history["epoch_seconds"].append(epoch_duration)

        gap_pct = (train_acc - val_acc) * 100
        print("-" * 60)
        print(
            f"RINGKASAN EPOCH {epoch}/{EPOCHS} ({epoch_duration:.1f}s):\n"
            f"  Train Loss: {train_loss:.4f} | Train Acc (80%): {train_acc * 100:.2f}%\n"
            f"  Test Loss : {val_loss:.4f} | Test Acc  (20%): {val_acc * 100:.2f}%\n"
            f"  Generalization Gap (Δ_gap): {gap_pct:.2f}% | Latency: {latency_ms:.3f} ms/sample"
        )
        print("-" * 60)

        # Simpan checkpoint model terbaik ke disk
        if val_acc >= best_val_acc:
            best_val_acc = val_acc
            model.save_pretrained(MODEL_SAVE_DIR)
            tokenizer.save_pretrained(MODEL_SAVE_DIR)
            print(f"[SAVE] Bobot model terbaik tersimpan di {MODEL_SAVE_DIR}")

        if use_amp:
            torch.cuda.empty_cache()

    # Hasilkan 4 grafik evaluasi diagnostik & ringkasan JSON
    summary = generate_training_diagnostics(
        history=history,
        y_true=y_true,
        y_pred=y_pred,
        label_names=[ID2LABEL[i] for i in range(len(ID2LABEL))],
        latency_ms_per_sample=latency_ms,
        model_tag="smart_router_rtx2050",
    )

    print("\n" + "=" * 60)
    print("TRAINING MODEL 1 SELESAI!")
    print(json.dumps(summary, indent=2))
    print("=" * 60)


if __name__ == "__main__":
    train_smart_router()