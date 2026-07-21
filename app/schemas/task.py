from typing import List
from pydantic import BaseModel


class Task(BaseModel):
    step: int
    task: str
    status: str = "Pending"


class ExecutionPlan(BaseModel):
    tasks: List[Task]