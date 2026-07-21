from app.core.logger import logger
from app.services.llm import OllamaService, PromptService


class ReviewService:
    """
    Reviews AI-generated content using the LLM.
    Implements a simple reflection/self-check mechanism.
    """

    def __init__(self):
        self.llm = OllamaService()

    def review_document(self, document: str) -> dict:
        """
        Reviews the generated document and returns
        whether it passed along with feedback.
        """

        logger.info("Reviewing generated document...")

        prompt = PromptService.reviewer_prompt(document)

        response = self.llm.generate(prompt)

        logger.info("Review completed.")

        response = response.strip()

        if response.upper().startswith("PASS"):
            return {
                "status": "PASS",
                "feedback": "Document passed quality review."
            }

        return {
            "status": "FIX",
            "feedback": response
        }