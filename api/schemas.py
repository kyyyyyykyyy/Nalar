from typing import Optional
from pydantic import BaseModel, Field


class AnalyzeRequest(BaseModel):
    prompt: str = Field(..., min_length=1, max_length=12000, description="Pertanyaan atau instruksi pengguna")
    session_id: Optional[str] = Field(default=None, description="ID sesi percakapan (opsional)")
    use_memory: bool = Field(default=True, description="Gunakan pencarian konteks semantik dari LanceDB")


class AnalyzeResponse(BaseModel):
    session_id: str
    message_id: str
    domain: str
    confidence: float
    scores: dict[str, float]
    redacted_pii: list[str]
    router_latency_ms: float
    llm_latency_ms: float
    model_used: str
    answer: str


class MetricsResponse(BaseModel):
    total_responses: int
    avg_router_latency_ms: float
    avg_llm_latency_ms: float
    avg_confidence: float
    domain_distribution: dict[str, int]