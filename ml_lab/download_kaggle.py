import os
import zipfile
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parents[1]
load_dotenv(ROOT_DIR / ".env")

kaggle_key = os.getenv("KAGGLE_KEY", "").strip()
kaggle_username = os.getenv("KAGGLE_USERNAME", "").strip()

if kaggle_key.startswith("KGAT_"):
    os.environ["KAGGLE_API_TOKEN"] = kaggle_key
    os.environ["KAGGLE_KEY"] = kaggle_key
    if not kaggle_username:
        os.environ["KAGGLE_USERNAME"] = "adzkyyyy"

from kaggle.api.kaggle_api_extended import KaggleApi  # noqa: E402

RAW_DATA_DIR = ROOT_DIR / "ml_lab" / "datasets" / "raw"

KAGGLE_CANDIDATES = {
    "academic_papers": [
        "spsayakpaul/arxiv-paper-abstracts",
    ],
    "math_problems": [
        "extralime/math-lectures",
    ],
    "code_snippets": [
        "thedevastator/python-code-exercises",
        "thedevastator/code-search-net-python",
        "nikhiljohnk/github-python-code-dataset",
    ],
}


def authenticate_kaggle() -> KaggleApi:
    if not kaggle_key or kaggle_key == "your_kaggle_api_key_here":
        raise RuntimeError(
            "KAGGLE_KEY belum diisi di file .env. Silakan isi token Kaggle lo terlebih dahulu."
        )
    api = KaggleApi()
    api.authenticate()
    print("[OK] Autentikasi Kaggle API berhasil.")
    return api


def _try_download_slug(api: KaggleApi, domain: str, slug: str, target_dir: Path) -> bool:
    print(f"\n[DOWNLOAD] Mencoba unduh '{domain}' dari '{slug}'...")
    try:
        api.dataset_download_files(
            dataset=slug,
            path=str(target_dir),
            unzip=True,
            quiet=False,
        )

        for zip_path in target_dir.glob("*.zip"):
            with zipfile.ZipFile(zip_path, "r") as zf:
                zf.extractall(target_dir)
            zip_path.unlink()

        files = [f.name for f in target_dir.iterdir() if f.is_file()]
        if files:
            print(f"[SELESAI] '{domain}' tersimpan -> {files}")
            return True
    except Exception as err:
        print(f"[WARN] Gagal dari '{slug}': {err}")
    return False


def download_and_extract(api: KaggleApi) -> None:
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)

    for domain, slugs in KAGGLE_CANDIDATES.items():
        target_dir = RAW_DATA_DIR / domain
        target_dir.mkdir(parents=True, exist_ok=True)

        existing_files = [f for f in target_dir.iterdir() if f.is_file()]
        if existing_files:
            print(f"\n[SKIP] '{domain}' sudah tersedia -> {[f.name for f in existing_files]}")
            continue

        downloaded = False
        for slug in slugs:
            if _try_download_slug(api, domain, slug, target_dir):
                downloaded = True
                break

        # Auto-discovery dari Kaggle Search jika semua slug statis di atas gagal
        if not downloaded and domain == "code_snippets":
            print("\n[SEARCH] Mencari dataset 'python code' publik aktif via Kaggle API...")
            results = api.dataset_list(search="python code", file_type="csv", sort_by="votes")
            for ds in results[:8]:
                # Batasi ukuran dataset maksimal 120 MB agar ramah SSD dan RAM laptop
                if getattr(ds, "totalBytes", 0) and ds.totalBytes > 120 * 1024 * 1024:
                    continue
                if _try_download_slug(api, domain, ds.ref, target_dir):
                    downloaded = True
                    break

        if not downloaded:
            print(f"[ERROR] Semua kandidat untuk '{domain}' gagal diunduh.")


if __name__ == "__main__":
    kaggle_api = authenticate_kaggle()
    download_and_extract(kaggle_api)
    print("\nStatus penarikan dataset Kaggle selesai!")