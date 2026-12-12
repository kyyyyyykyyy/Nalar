import time
import torch
import torch.nn.functional as F
from transformers import AutoModelForSequenceClassification, AutoTokenizer

from core.config import settings
from core.sanitizer import sanitize_prompt


class SmartDomainRouter:
    """Singleton service untuk inferensi cepat Model 1 di GPU RTX 2050."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return

        model_dir = settings.ROUTER_MODEL_DIR
        if not model_dir.exists():
            raise FileNotFoundError(
                f"Bobot Smart Router tidak ditemukan di {model_dir}. Pastikan training selesai."
            )

        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.use_amp = self.device.type == "cuda"

        self.tokenizer = AutoTokenizer.from_pretrained(model_dir)
        self.model = AutoModelForSequenceClassification.from_pretrained(model_dir).to(self.device)
        self.model.eval()
        self.id2label = self.model.config.id2label

        # Warmup CUDA agar inferensi pertama tidak terhambat inisialisasi kernel
        self.route("warmup query")
        self._initialized = True

    @torch.no_grad()
    def route(self, raw_prompt: str) -> dict:
        start = time.perf_counter()
        sanitized_text, redacted_items = sanitize_prompt(raw_prompt)

        enc = self.tokenizer(
            sanitized_text,
            truncation=True,
            max_length=settings.ROUTER_MAX_LENGTH,
            padding=True,
            return_tensors="pt",
        )
        input_ids = enc["input_ids"].to(self.device)
        attention_mask = enc["attention_mask"].to(self.device)

        with torch.amp.autocast("cuda", enabled=self.use_amp, dtype=torch.float16):
            logits = self.model(input_ids=input_ids, attention_mask=attention_mask).logits
            probs = F.softmax(logits, dim=-1).squeeze(0).cpu().tolist()

        pred_id = int(torch.tensor(probs).argmax().item())
        top_confidence = probs[pred_id] * 100.0
        raw_domain = self.id2label[pred_id]

        # Fallback ke 'general' jika confidence di bawah ambang batas
        active_domain = (
            raw_domain if top_confidence >= settings.ROUTER_CONFIDENCE_THRESHOLD else "general"
        )
        latency_ms = round((time.perf_counter() - start) * 1000.0, 2)

        return {
            "sanitized_prompt": sanitized_text,
            "redacted_pii": redacted_items,
            "domain": active_domain,
            "raw_domain": raw_domain,
            "confidence": round(top_confidence, 2),
            "scores": {self.id2label[i]: round(probs[i] * 100.0, 2) for i in range(len(probs))},
            "router_latency_ms": latency_ms,
        }


smart_router = SmartDomainRouter()