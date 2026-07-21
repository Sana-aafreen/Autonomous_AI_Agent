from app.schemas.context import ExecutionContext
from app.services.llm.llm_service import LLMService


class ExecutorAgent:

    def __init__(self):
        self.llm = LLMService()

    def execute_tasks(
        self,
        context: ExecutionContext
    ) -> ExecutionContext:
        """
        Executes the complete execution plan in a single LLM call.
        """

        # Build execution plan from planner tasks
        execution_plan = "\n".join(
            f"{i + 1}. {task.task}"
            for i, task in enumerate(context.tasks)
        )

        prompt = f"""
You are an expert Business Analyst and Technical Writer.

## User Request
{context.request}

## Execution Plan
{execution_plan}

## Instructions

Using the execution plan above:

- Write ONE complete professional business document.
- Follow the execution plan in sequence.
- Use proper Markdown headings (#, ##, ###).
- Expand every section with sufficient detail.
- Do NOT repeat information.
- Ensure smooth transitions between sections.
- Produce a cohesive and well-structured document.
- Include an introduction and conclusion where appropriate.
- Return ONLY the final document in Markdown.
"""

        result = self.llm.generate(
            prompt=prompt,
            temperature=0.4 ,
            max_tokens=3000
        )

        context.title = context.request
        context.content = result

        return context