from google import genai
from google.genai import types
from core.config import settings
from plugins.providers.base import BaseLLMProvider


class GeminiProvider(BaseLLMProvider):
    def __init__(self, model_name: str = settings.GEMINI_MODEL):
        self.client = genai.Client(api_key=settings.GEMINI_API_KEY)
        self.model_name = model_name

    def generate(self, prompt: str, system_instruction: str = "", temperature: float = 0.3) -> str:
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction or None,
                temperature=temperature,
            ),
        )
        return response.text or ""