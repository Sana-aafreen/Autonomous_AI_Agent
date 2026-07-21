from fastapi import APIRouter, HTTPException

from app.schemas.request import AgentRequest
from app.agents.orchestrator import AgentOrchestrator

router = APIRouter(
    prefix="/agent",
    tags=["Autonomous AI Agent"]
)

orchestrator = AgentOrchestrator()


@router.post("/")
def run_agent(request: AgentRequest):

    try:

        result = orchestrator.run(request.request)

        return result

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )