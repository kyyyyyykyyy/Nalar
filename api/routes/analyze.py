import json
from typing import Optional
from fastapi import APIRouter, File, Form, HTTPException, UploadFile
from fastapi.responses import StreamingResponse

from api.schemas import AnalyzeRequest, AnalyzeResponse
from core.file_guard import validate_and_read_upload
from core.reasoning_engine import reasoning_engine
from storage.sqlite_db import sqlite_storage
from storage.vector_db import vector_memory

router = APIRouter(prefix="/analyze", tags=["Reasoning"])


def _build_sse_stream(
    prompt: str,
    session_id: Optional[str],
    use_memory: bool,
    attachment: Optional[dict] = None,
) -> StreamingResponse:
    display_prompt = f"📎 {attachment['filename']}\n{prompt}" if attachment else prompt
    sid = sqlite_storage.ensure_session(session_id=session_id, first_prompt=display_prompt)

    context_memory = ""
    if use_memory:
        context_memory = vector_memory.search_relevant(query=prompt, top_k=3, session_id=sid)

    sqlite_storage.add_message(session_id=sid, role="user", content=display_prompt)

    def event_generator():
        yield f"data: {json.dumps({'type': 'session', 'session_id': sid})}\n\n"
        try:
            for event in reasoning_engine.stream(
                user_prompt=prompt,
                context_memory=context_memory,
                attachment=attachment,
            ):
                if event["type"] == "chunk":
                    yield f"data: {json.dumps({'type': 'chunk', 'text': event['text']})}\n\n"
                elif event["type"] == "complete":
                    res = event["result"]
                    msg_id = sqlite_storage.add_message(
                        session_id=sid,
                        role="assistant",
                        content=res["answer"],
                        domain=res["domain"],
                        confidence=res["confidence"],
                        scores=res["scores"],
                        router_latency_ms=res["router_latency_ms"],
                        llm_latency_ms=res["llm_latency_ms"],
                        model_used=res["model_used"],
                    )
                    vector_memory.add_memory(
                        session_id=sid,
                        domain=res["domain"],
                        prompt=display_prompt,
                        answer=res["answer"],
                    )
                    yield f"data: {json.dumps({'type': 'done', 'session_id': sid, 'message_id': msg_id})}\n\n"
        except Exception as exc:
            yield f"data: {json.dumps({'type': 'error', 'detail': str(exc)})}\n\n"

    return StreamingResponse(
        event_generator(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@router.post("", response_model=AnalyzeResponse)
def analyze_prompt(payload: AnalyzeRequest) -> AnalyzeResponse:
    try:
        session_id = sqlite_storage.ensure_session(
            session_id=payload.session_id,
            first_prompt=payload.prompt,
        )

        context_memory = ""
        if payload.use_memory:
            context_memory = vector_memory.search_relevant(
                query=payload.prompt,
                top_k=3,
                session_id=session_id,
            )

        sqlite_storage.add_message(session_id=session_id, role="user", content=payload.prompt)
        result = reasoning_engine.run(user_prompt=payload.prompt, context_memory=context_memory)

        assistant_msg_id = sqlite_storage.add_message(
            session_id=session_id,
            role="assistant",
            content=result["answer"],
            domain=result["domain"],
            confidence=result["confidence"],
            scores=result["scores"],
            router_latency_ms=result["router_latency_ms"],
            llm_latency_ms=result["llm_latency_ms"],
            model_used=result["model_used"],
        )

        vector_memory.add_memory(
            session_id=session_id,
            domain=result["domain"],
            prompt=payload.prompt,
            answer=result["answer"],
        )

        return AnalyzeResponse(
            session_id=session_id,
            message_id=assistant_msg_id,
            domain=result["domain"],
            confidence=result["confidence"],
            scores=result["scores"],
            redacted_pii=result["redacted_pii"],
            router_latency_ms=result["router_latency_ms"],
            llm_latency_ms=result["llm_latency_ms"],
            model_used=result["model_used"],
            answer=result["answer"],
        )
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Gagal memproses penalaran: {exc}") from exc


@router.post("/stream")
def analyze_prompt_stream(payload: AnalyzeRequest) -> StreamingResponse:
    return _build_sse_stream(
        prompt=payload.prompt,
        session_id=payload.session_id,
        use_memory=payload.use_memory,
    )


@router.post("/stream-upload")
async def analyze_prompt_stream_upload(
    prompt: str = Form(default="Analisis dan jelaskan isi file yang dilampirkan ini."),
    session_id: Optional[str] = Form(default=None),
    use_memory: bool = Form(default=True),
    file: Optional[UploadFile] = File(default=None),
) -> StreamingResponse:
    attachment = await validate_and_read_upload(file) if file and file.filename else None
    clean_prompt = prompt.strip() or "Analisis dan jelaskan isi file yang dilampirkan ini."
    return _build_sse_stream(
        prompt=clean_prompt,
        session_id=session_id,
        use_memory=use_memory,
        attachment=attachment,
    )