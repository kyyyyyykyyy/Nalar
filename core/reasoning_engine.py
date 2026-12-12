import time
from typing import Generator, Optional
from google import genai
from google.genai import types
from google.genai.errors import ServerError

from core.config import settings
from core.router import smart_router

BASE_PERSONA = (
    "Kamu adalah Nalar, asisten AI cerdas yang dikembangkan oleh Adzky. "
    "Berikan jawaban yang natural, hangat, jelas, dan langsung membantu pengguna. "
    "Jangan pernah menyebut nama modul routing internal atau spesifikasi teknis server."
)

DOMAIN_SYSTEM_PROMPTS = {
    "code": (
        f"{BASE_PERSONA} Saat pengguna bertanya tentang pemrograman atau algoritma, "
        "berikan kode yang bersih, modular, aman, dan disertai penjelasan singkat "
        "kompleksitas waktu/ruangnya."
    ),
    "math": (
        f"{BASE_PERSONA} Saat pengguna mengajukan soal matematika atau perhitungan, "
        "selesaikan langkah demi langkah secara sistematis menggunakan notasi LaTeX "
        "yang rapi ($...$ atau $$...$$) dan verifikasi hasil akhirnya."
    ),
    "paper": (
        f"{BASE_PERSONA} Saat pengguna berdiskusi tentang riset, skripsi, atau jurnal ilmiah, "
        "gunakan struktur akademik yang objektif, tajam, dan terorganisir."
    ),
    "general": BASE_PERSONA,
}

FALLBACK_MODELS = ["gemini-3.5-flash-lite"]


class ReasoningEngine:
    def __init__(self):
        if not settings.GEMINI_API_KEY or settings.GEMINI_API_KEY == "your_gemini_api_key_here":
            raise RuntimeError("GEMINI_API_KEY belum diisi di file .env.")
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
        self.model_name = settings.GEMINI_MODEL

    def _prepare_context(
        self,
        user_prompt: str,
        context_memory: str = "",
        attachment: Optional[dict] = None,
    ) -> tuple[dict, list, str, float]:
        route_info = smart_router.route(user_prompt)
        domain = route_info["domain"]
        system_instruction = DOMAIN_SYSTEM_PROMPTS.get(domain, DOMAIN_SYSTEM_PROMPTS["general"])
        temp = 0.2 if domain in {"code", "math"} else 0.5

        final_prompt = route_info["sanitized_prompt"]
        if context_memory.strip():
            final_prompt = f"Konteks Percakapan Sebelumnya:\n{context_memory}\n\nPertanyaan Pengguna:\n{final_prompt}"

        contents: list = []
        if attachment:
            if attachment["kind"] == "binary":
                contents.append(
                    types.Part.from_bytes(
                        data=attachment["data"],
                        mime_type=attachment["mime_type"],
                    )
                )
                final_prompt = f"[Lampiran File: {attachment['filename']}]\n\n{final_prompt}"
            elif attachment["kind"] == "text":
                final_prompt = (
                    f"[Isi File: {attachment['filename']}]\n```\n{attachment['text']}\n```\n\n"
                    f"Instruksi Pengguna:\n{final_prompt}"
                )

        contents.append(final_prompt)
        return route_info, contents, system_instruction, temp

    def _call_model(self, model_name: str, contents: list, system_instruction: str, temperature: float):
        return self.client.models.generate_content(
            model=model_name,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=temperature,
            ),
        )

    def run(
        self,
        user_prompt: str,
        context_memory: str = "",
        attachment: Optional[dict] = None,
    ) -> dict:
        route_info, contents, system_instruction, temp = self._prepare_context(
            user_prompt, context_memory, attachment
        )
        llm_start = time.perf_counter()
        used_model = self.model_name

        try:
            response = self._call_model(used_model, contents, system_instruction, temp)
        except ServerError:
            response = None
            for fallback in FALLBACK_MODELS:
                if fallback == used_model:
                    continue
                try:
                    used_model = fallback
                    response = self._call_model(used_model, contents, system_instruction, temp)
                    break
                except ServerError:
                    continue
            if response is None:
                raise

        llm_latency_ms = round((time.perf_counter() - llm_start) * 1000.0, 2)

        return {
            "domain": route_info["domain"],
            "confidence": route_info["confidence"],
            "scores": route_info["scores"],
            "redacted_pii": route_info["redacted_pii"],
            "router_latency_ms": route_info["router_latency_ms"],
            "llm_latency_ms": llm_latency_ms,
            "model_used": used_model,
            "answer": response.text,
        }

    def stream(
        self,
        user_prompt: str,
        context_memory: str = "",
        attachment: Optional[dict] = None,
    ) -> Generator[dict, None, None]:
        """Menghasilkan aliran token secara real-time (mendukung teks, PDF, gambar, dan kode)."""
        route_info, contents, system_instruction, temp = self._prepare_context(
            user_prompt, context_memory, attachment
        )
        yield {"type": "meta", "route_info": route_info}

        llm_start = time.perf_counter()
        candidates = [self.model_name] + [m for m in FALLBACK_MODELS if m != self.model_name]
        full_chunks: list[str] = []
        used_model = self.model_name
        last_error = None

        for model_candidate in candidates:
            used_model = model_candidate
            try:
                stream_resp = self.client.models.generate_content_stream(
                    model=model_candidate,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        temperature=temp,
                    ),
                )
                for chunk in stream_resp:
                    if chunk.text:
                        full_chunks.append(chunk.text)
                        yield {"type": "chunk", "text": chunk.text}
                last_error = None
                break
            except ServerError as err:
                last_error = err
                if full_chunks:
                    break
                continue

        if last_error is not None and not full_chunks:
            raise last_error

        llm_latency_ms = round((time.perf_counter() - llm_start) * 1000.0, 2)
        yield {
            "type": "complete",
            "result": {
                "domain": route_info["domain"],
                "confidence": route_info["confidence"],
                "scores": route_info["scores"],
                "redacted_pii": route_info["redacted_pii"],
                "router_latency_ms": route_info["router_latency_ms"],
                "llm_latency_ms": llm_latency_ms,
                "model_used": used_model,
                "answer": "".join(full_chunks),
            },
        }


reasoning_engine = ReasoningEngine()