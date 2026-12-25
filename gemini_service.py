import os

from google import genai
from google.genai import types


class GeminiService:
    def __init__(self, api_key: str = "") -> None:
        api_key = api_key.strip() or os.getenv("GEMINI_API_KEY", "").strip()
        model = os.getenv("GEMINI_MODEL", "gemini-3.6-flash").strip()

        if not api_key:
            raise ValueError(
                "No Gemini API key found. Enter one in the sidebar or add it to .env."
            )

        self.client = genai.Client(api_key=api_key)
        self.model = model

    def generate(self, prompt: str) -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,
            config=types.GenerateContentConfig(
                max_output_tokens=8192,
            ),
        )

        text = getattr(response, "text", None)
        if not text:
            raise RuntimeError("Gemini returned an empty response.")

        return text.strip()
