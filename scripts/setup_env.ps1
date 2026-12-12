$ErrorActionPreference = "Stop"

if (-not (Test-Path ".env")) {
    Copy-Item ".env.example" ".env"
    Write-Host "[SETUP] File .env dibuat dari .env.example. Silakan isi GEMINI_API_KEY Anda." -ForegroundColor Yellow
} else {
    Write-Host "[SETUP] File .env sudah tersedia." -ForegroundColor Green
}

python scripts/scaffold_check.py