from app.core.logger import logger
from app.services.llm.gemini_service import GeminiService
from app.services.llm.ollama_service import OllamaService


class LLMService:

    def __init__(self):
        self.gemini = GeminiService()
        self.ollama = OllamaService()

    def generate(
        self,
        prompt: str,
        temperature: float = 0.4,
        max_tokens: int = 3000
    ) -> str:

        try:
            logger.info("Using Gemini...")

            return self.gemini.generate(
                prompt=prompt,
                temperature=temperature,
                max_tokens=max_tokens
            )

        except Exception as gemini_error:

            logger.warning(f"Gemini failed: {gemini_error}")
            logger.info("Switching to Ollama...")

            try:

                return self.ollama.generate(
                    prompt=prompt,
                    temperature=temperature,
                    max_tokens=max_tokens
                )

            except Exception as ollama_error:

                raise Exception(
                    "Both LLMs failed.\n\n"
                    f"Gemini Error:\n{gemini_error}\n\n"
                    f"Ollama Error:\n{ollama_error}"
                )