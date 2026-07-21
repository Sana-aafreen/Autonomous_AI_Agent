from typing import List
from pydantic import BaseModel

from app.schemas.task import Task


class AgentResponse(BaseModel):
    success: bool

    message: str

    execution_plan: List[Task]

    document_path: str

    execution_time: float