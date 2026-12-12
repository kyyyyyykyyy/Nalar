from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

from api.routes.analyze import router as analyze_router
from api.routes.feedback import router as feedback_router
from api.routes.metrics import router as metrics_router
from api.routes.quiz import router as quiz_router
from core.config import settings

ROOT_DIR = Path(__file__).resolve().parents[1]
FRONTEND_INDEX = ROOT_DIR / "frontend" / "index.html"

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Hybrid Local RTX Smart Router + Cloud Reasoning Engine API",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(analyze_router, prefix="/api/v1")
app.include_router(metrics_router, prefix="/api/v1")
app.include_router(feedback_router, prefix="/api/v1")
app.include_router(quiz_router, prefix="/api/v1")


@app.get("/", include_in_schema=False)
def serve_frontend():
    return FileResponse(FRONTEND_INDEX)


@app.get("/health", tags=["System"])
def health_check() -> dict:
    return {
        "status": "ok",
        "service": settings.PROJECT_NAME,
        "version": settings.VERSION,
        "reasoning_model": settings.GEMINI_MODEL,
    }