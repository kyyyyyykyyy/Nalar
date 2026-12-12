import json
import re
from typing import Optional
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from core.reasoning_engine import reasoning_engine
from storage.sqlite_db import sqlite_storage

router = APIRouter(prefix="/quiz", tags=["Adaptive Quiz"])


class QuizRequest(BaseModel):
    topic: str = Field(..., min_length=2, max_length=500, description="Topik materi kuis")
    num_questions: int = Field(default=5, ge=1, le=15)
    difficulty: str = Field(default="menengah", description="dasar | menengah | lanjut")
    session_id: Optional[str] = Field(default=None, description="Opsional: ambil konteks dari sesi tertentu")


@router.post("/generate")
def generate_quiz(payload: QuizRequest) -> dict:
    context_text = ""
    if payload.session_id:
        history = sqlite_storage.get_session_history(payload.session_id, limit=6)
        if history:
            context_text = "\n".join(f"{m['role']}: {m['content'][:600]}" for m in history)

    quiz_prompt = (
        f"Buatkan {payload.num_questions} soal pilihan ganda tingkat '{payload.difficulty}' "
        f"tentang topik: '{payload.topic}'.\n"
        "Kembalikan HANYA JSON murni (tanpa markdown code fence) dengan format persis:\n"
        '{"topic": "...", "questions": [{"id": 1, "question": "...", '
        '"options": {"A": "...", "B": "...", "C": "...", "D": "..."}, '
        '"correct_answer": "A", "explanation": "..."}]}'
    )

    try:
        result = reasoning_engine.run(user_prompt=quiz_prompt, context_memory=context_text)
        raw_text = result["answer"].strip()
        cleaned = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw_text, flags=re.DOTALL).strip()
        quiz_data = json.loads(cleaned)
        return {
            "domain": result["domain"],
            "quiz": quiz_data,
        }
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Gagal membuat kuis: {exc}") from exc