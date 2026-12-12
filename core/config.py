import os
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")


class Settings:
    PROJECT_NAME: str = os.getenv("APP_NAME", "Nalar")
    VERSION: str = "1.0.0"

    # Model 1: Local Smart Domain Router (RTX 2050)
    ROUTER_MODEL_DIR: Path = ROOT_DIR / "ml_lab" / "artifacts" / "models" / "smart_router"
    ROUTER_CONFIDENCE_THRESHOLD: float = float(os.getenv("ROUTER_CONFIDENCE_THRESHOLD", "75.0"))
    ROUTER_MAX_LENGTH: int = 256

    # Model 2: Reasoning Engine (Gemini API)
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "").strip()
    GEMINI_MODEL: str = os.getenv(
        "GEMINI_MODEL_NAME", os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")
    ).strip()

    # Security & Storage Paths
    ENABLE_PII_REDACTION: bool = os.getenv("ENABLE_PII_REDACTION", "true").lower() == "true"
    SQLITE_DB_PATH: Path = ROOT_DIR / os.getenv("SQLITE_DB_PATH", "storage/data/nalar.db")
    LANCEDB_DIR: Path = ROOT_DIR / os.getenv("LANCEDB_URI", "storage/data/nalar_vectors")


settings = Settings()