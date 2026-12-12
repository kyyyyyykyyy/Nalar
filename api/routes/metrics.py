from fastapi import APIRouter

from api.schemas import MetricsResponse
from storage.sqlite_db import sqlite_storage

router = APIRouter(tags=["Telemetry & Sessions"])


@router.get("/metrics", response_model=MetricsResponse)
def get_system_metrics() -> MetricsResponse:
    summary = sqlite_storage.get_metrics_summary()
    return MetricsResponse(**summary)


@router.get("/sessions")
def get_sessions(limit: int = 30) -> list[dict]:
    return sqlite_storage.list_sessions(limit=limit)


@router.get("/sessions/{session_id}/history")
def get_session_messages(session_id: str, limit: int = 50) -> list[dict]:
    return sqlite_storage.get_session_history(session_id=session_id, limit=limit)