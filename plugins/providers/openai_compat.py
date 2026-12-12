import json
import urllib.request
from plugins.providers.base import BaseLLMProvider


class OpenAICompatProvider(BaseLLMProvider):
    """Adapter opsional untuk endpoint lokal kompatibel OpenAI (seperti Ollama / LM Studio)."""

    def __init__(self, base_url: str = "http://127.0.0.1:11434/v1", model_name: str = "qwen2.5-coder:3b", api_key: str = "local"):
        self.base_url = base_url.rstrip("/")
        self.model_name = model_name
        self.api_key = api_key

    def generate(self, prompt: str, system_instruction: str = "", temperature: float = 0.3) -> str:
        messages = []
        if system_instruction:
            messages.append({"role": "system", "content": system_instruction})
        messages.append({"role": "user", "content": prompt})

        payload = json.dumps({
            "model": self.model_name,
            "messages": messages,
            "temperature": temperature,
        }).encode("utf-8")

        req = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=payload,
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            return data["choices"][0]["message"]["content"]