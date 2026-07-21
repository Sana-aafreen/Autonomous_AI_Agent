import ollama

from app.core.config import settings
from app.core.logger import logger


class OllamaService:

    def __init__(self):
        self.model = settings.OLLAMA_MODEL

    def generate(
        self,
        prompt: str,
        temperature: float = 0.4,
        max_tokens: int = 3000
    ) -> str:

        logger.info("Using Ollama...")

        response = ollama.chat(
            model=self.model,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": temperature,
                "num_predict": max_tokens
            }
        )

        return response["message"]["content"]