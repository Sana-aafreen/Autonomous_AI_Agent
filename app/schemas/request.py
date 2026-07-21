from pydantic import BaseModel, Field


class AgentRequest(BaseModel):
    request: str = Field(
        ...,
        min_length=5,
        max_length=2000,
        description="Natural language request for the autonomous agent."
    )