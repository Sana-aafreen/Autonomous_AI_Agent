from typing import Optional, List

from pydantic import BaseModel

from app.schemas.task import Task


class ExecutionContext(BaseModel):
    """
    Shared context that flows through the entire agent pipeline.
    """

    request: str

    tasks: List[Task] = []

    document_type: Optional[str] = None

    outline: Optional[str] = None

    title: Optional[str] = None

    content: Optional[str] = None

    review_status: Optional[str] = None

    review_feedback: Optional[str] = None

    document_path: Optional[str] = None