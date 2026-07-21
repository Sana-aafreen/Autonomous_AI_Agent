import json

from app.core.logger import logger
from app.schemas.task import ExecutionPlan
from app.services.llm import PromptService
from app.services.llm.llm_service import LLMService


class PlannerService:
    """
    Responsible for generating an execution plan
    for the autonomous AI agent.
    """

    def __init__(self):
        # Use Gemini as primary, Groq as fallback
        self.llm = LLMService()

    def create_plan(self, user_request: str) -> ExecutionPlan:
        """
        Generates a structured execution plan from
        a natural language request.
        """

        logger.info("Generating execution plan...")

        prompt = PromptService.planner_prompt(user_request)

        response = self.llm.generate(
            prompt=prompt,
            temperature=0.2,
            max_tokens=1500
        )

        logger.info(f"Planner Raw Response:\n{response}")
        logger.info("Planner response received.")

        try:
            cleaned_response = (
                response.replace("```json", "")
                .replace("```", "")
                .strip()
            )

            plan_dict = json.loads(cleaned_response)

            execution_plan = ExecutionPlan(**plan_dict)

            logger.info("Execution plan created successfully.")

            return execution_plan

        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON returned by planner: {e}")
            raise Exception("Planner returned invalid JSON.")

        except Exception as e:
            logger.error(f"Planner Error: {e}")
            raise Exception("Failed to create execution plan.")