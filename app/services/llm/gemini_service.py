from google import genai

from app.core.config import settings
from app.core.logger import logger


class GeminiService:
    """
    Handles communication with the Gemini API.
    """

    request_count = 0

    def __init__(self):
        self.client = genai.Client(
            api_key=settings.GEMINI_API_KEY
        )

        self.model = settings.GEMINI_MODEL

    def generate(
        self,
        prompt: str,
        temperature: float = 0.4,
        max_tokens: int = 2048
    ) -> str:

        GeminiService.request_count += 1

        logger.info("=" * 50)
        logger.info(f"Gemini Request #{GeminiService.request_count}")
        logger.info(f"Model: {self.model}")
        logger.info(f"Prompt Length: {len(prompt)}")
        logger.info("=" * 50)

        try:

            response = self.client.models.generate_content(
                model=self.model,
                contents=prompt,
                config={
                    "temperature": temperature,
                    "max_output_tokens": max_tokens,
                },
            )

            return response.text.strip()

        except Exception as e:
            logger.exception("Gemini Error")
            raise Exception(f"Gemini failed: {e}")