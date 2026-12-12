import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")  # Backend non-GUI agar hemat RAM dan bebas error thread di Windows
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
from sklearn.metrics import classification_report, confusion_matrix

ROOT_DIR = Path(__file__).resolve().parents[1]
PLOTS_DIR = ROOT_DIR / "ml_lab" / "artifacts" / "plots"


def generate_training_diagnostics(
    history: dict,
    y_true: list[int],
    y_pred: list[int],
    label_names: list[str],
    latency_ms_per_sample: float,
    model_tag: str = "router_model",
) -> dict:
    """
    Membuat 4 grafik evaluasi lengkap dan menyimpan ringkasan metrik JSON
    untuk ditampilkan di dashboard Nalar.
    """
    PLOTS_DIR.mkdir(parents=True, exist_ok=True)
    plt.style.use("seaborn-v0_8-darkgrid")

    epochs = list(range(1, len(history["train_loss"]) + 1))
    train_acc = [a * 100 for a in history["train_acc"]]
    val_acc = [a * 100 for a in history["val_acc"]]
    gaps = [tr - va for tr, va in zip(train_acc, val_acc)]

    fig, axes = plt.subplots(2, 2, figsize=(14, 10), dpi=140)
    fig.suptitle(
        f"Nalar Model Evaluation & Generalization Diagnostics ({model_tag})",
        fontsize=14,
        fontweight="bold",
        y=0.98,
    )

    # ---------------------------------------------------------
    # Plot 1: Training vs. Validation Loss Curve
    # ---------------------------------------------------------
    ax1 = axes[0, 0]
    ax1.plot(epochs, history["train_loss"], marker="o", linewidth=2, label="Train Loss (80%)")
    ax1.plot(epochs, history["val_loss"], marker="s", linewidth=2, label="Test/Val Loss (20%)")
    ax1.set_title("1. Training vs. Test Loss Curve", fontweight="bold")
    ax1.set_xlabel("Epoch")
    ax1.set_ylabel("Cross-Entropy Loss")
    ax1.set_xticks(epochs)
    ax1.legend()

    # ---------------------------------------------------------
    # Plot 2: Accuracy & Generalization Gap (Delta Gap)
    # ---------------------------------------------------------
    ax2 = axes[0, 1]
    ax2.plot(epochs, train_acc, marker="o", color="#2563eb", linewidth=2, label="Train Acc (80%)")
    ax2.plot(epochs, val_acc, marker="s", color="#16a34a", linewidth=2, label="Test Acc (20%)")
    ax2.fill_between(
        epochs,
        val_acc,
        train_acc,
        color="#f59e0b",
        alpha=0.25,
        label=f"Final Gap: {gaps[-1]:.2f}%",
    )
    ax2.set_title("2. Accuracy & Generalization Gap (Δ_gap)", fontweight="bold")
    ax2.set_xlabel("Epoch")
    ax2.set_ylabel("Accuracy (%)")
    ax2.set_ylim(0, 105)
    ax2.set_xticks(epochs)
    ax2.legend(loc="lower right")

    # ---------------------------------------------------------
    # Plot 3: Epoch Training Duration (Detik di RTX 2050)
    # ---------------------------------------------------------
    ax3 = axes[1, 0]
    epoch_times = history["epoch_seconds"]
    bars = ax3.bar(epochs, epoch_times, color="#7c3aed", width=0.5)
    ax3.set_title(
        f"3. Training Duration / Epoch (Inference: {latency_ms_per_sample:.2f} ms/sample)",
        fontweight="bold",
    )
    ax3.set_xlabel("Epoch")
    ax3.set_ylabel("Duration (Seconds)")
    ax3.set_xticks(epochs)
    for bar, sec in zip(bars, epoch_times):
        ax3.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.3,
            f"{sec:.1f}s",
            ha="center",
            va="bottom",
            fontsize=9,
        )

    # ---------------------------------------------------------
    # Plot 4: Normalized Confusion Matrix (20% Unseen Test Set)
    # ---------------------------------------------------------
    ax4 = axes[1, 1]
    cm = confusion_matrix(y_true, y_pred, normalize="true") * 100
    sns.heatmap(
        cm,
        annot=True,
        fmt=".1f",
        cmap="Blues",
        xticklabels=label_names,
        yticklabels=label_names,
        cbar=False,
        ax=ax4,
    )
    ax4.set_title("4. Test Set Confusion Matrix (%)", fontweight="bold")
    ax4.set_xlabel("Predicted Domain")
    ax4.set_ylabel("Actual Domain")

    plt.tight_layout(rect=[0, 0, 1, 0.95])
    dashboard_path = PLOTS_DIR / f"{model_tag}_diagnostics.png"
    plt.savefig(dashboard_path)
    plt.close(fig)

    # Simpan juga metrik numerik ke JSON untuk ditampilkan di Frontend
    report = classification_report(
        y_true, y_pred, target_names=label_names, output_dict=True, zero_division=0
    )
    final_gap = round(float(gaps[-1]), 2)
    overfit_warning = final_gap > 5.0

    summary = {
        "model_tag": model_tag,
        "final_train_acc_pct": round(float(train_acc[-1]), 2),
        "final_test_acc_pct": round(float(val_acc[-1]), 2),
        "generalization_gap_pct": final_gap,
        "overfitting_detected": overfit_warning,
        "total_training_seconds": round(float(sum(epoch_times)), 2),
        "avg_epoch_seconds": round(float(np.mean(epoch_times)), 2),
        "inference_latency_ms": round(float(latency_ms_per_sample), 3),
        "per_class_f1": {
            name: round(float(report[name]["f1-score"]) * 100, 2) for name in label_names
        },
        "plot_file": str(dashboard_path.relative_to(ROOT_DIR)),
    }

    metrics_json_path = PLOTS_DIR / f"{model_tag}_metrics.json"
    with open(metrics_json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    print(f"[PLOT] Grafik diagnostik tersimpan di : {dashboard_path}")
    print(f"[JSON] Ringkasan metrik tersimpan di : {metrics_json_path}")
    return summary