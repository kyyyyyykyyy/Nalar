from typing import Optional
from fastapi import APIRouter
from pydantic import BaseModel, Field

from storage.sqlite_db import sqlite_storage

router = APIRouter(prefix="/feedback", tags=["Feedback"])


class FeedbackRequest(BaseModel):
    message_id: str = Field(..., min_length=1)
    session_id: str = Field(..., min_length=1)
    rating: int = Field(..., description="1 untuk suka (thumbs up), -1 untuk tidak suka (thumbs down)")
    comment: Optional[str] = Field(default=None, max_length=1000)


@router.post("")
def submit_feedback(payload: FeedbackRequest) -> dict:
    fb_id = sqlite_storage.save_feedback(
        message_id=payload.message_id,
        session_id=payload.session_id,
        rating=payload.rating,
        comment=payload.comment,
    )
    return {"status": "saved", "feedback_id": fb_id}


@router.get("/export")
def export_feedback(limit: int = 200) -> list[dict]:
    return sqlite_storage.export_feedback_dataset(limit=limit)