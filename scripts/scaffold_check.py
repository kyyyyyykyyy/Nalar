from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]

REQUIRED_PATHS = [
    "api/main.py",
    "api/routes/analyze.py",
    "api/routes/metrics.py",
    "api/routes/feedback.py",
    "api/routes/quiz.py",
    "core/config.py",
    "core/router.py",
    "core/reasoning_engine.py",
    "core/file_guard.py",
    "storage/sqlite_db.py",
    "storage/vector_db.py",
    "frontend/index.html",
    ".gitignore",
]


def check_scaffold() -> None:
    print("=== Pengecekan Struktur Proyek Nalar ===")
    missing = []
    for rel in REQUIRED_PATHS:
        target = ROOT_DIR / rel
        status = "OK" if target.exists() and target.stat().st_size > 0 else "MISSING/EMPTY"
        print(f"[{status:<13}] {rel}")
        if status != "OK":
            missing.append(rel)

    env_file = ROOT_DIR / ".env"
    print(f"[{'OK' if env_file.exists() else 'WARNING':<13}] .env")

    if missing:
        raise SystemExit(f"\nDitemukan {len(missing)} file wajib yang belum lengkap.")
    print("\nSemua komponen inti Nalar siap dijalankan!")


if __name__ == "__main__":
    check_scaffold()