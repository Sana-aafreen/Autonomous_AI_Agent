from app.schemas.task import ExecutionPlan
from app.services.planner import PlannerService


class PlannerAgent:
    """
    Planner Agent is responsible for creating
    an execution plan from the user's request.
    """

    def __init__(self):
        self.planner_service = PlannerService()

    def run(self, user_request: str) -> ExecutionPlan:
        return self.planner_service.create_plan(user_request)